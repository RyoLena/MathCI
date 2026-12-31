"""A local, versioned library of mathematical derivations."""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
from pathlib import Path

import z3

import proof
from mathlib_v1 import engine


def digest(data):
    return sha256(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def engine_fingerprints():
    """Hash shared sources once, preserving the source order for each verifier."""
    root = Path(__file__).parent
    common = [
        z3.get_version_string(),
        Path(engine.__file__).read_text(encoding="utf8"),
        Path(__file__).read_text(encoding="utf8"),
    ]
    legacy = [root / name for name in ("autocheck.py", "inference.py", "mathprops.py")]
    strict = [Path(proof.__file__), Path(proof.curve_proof.__file__)]

    def fingerprint(paths):
        return digest(common + [path.read_text(encoding="utf8") for path in paths])

    return fingerprint(legacy), fingerprint(strict)


def read(path):
    def unique(items):
        data = {}
        for k, v in items:
            if k in data:
                raise ValueError(f"重复字段 {k}")
            data[k] = v
        return data

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def write(path, text):
    path.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile("w", delete=False, dir=path.parent, encoding="utf8") as tmp:
        tmp.write(text)
    os.replace(tmp.name, path)


def dump(path, data):
    write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def valid(doc):
    if not isinstance(doc, dict):
        raise ValueError("每份文件需包含一个 JSON 对象")
    if "format" in doc or "steps" in doc:
        proof.validate(doc)
    extra = set(doc) - set(
        "id title uses vars assume let claims source note no_flow unsupported ess_vs_variance derivation format steps integers curves".split()
    )
    if {"integers", "curves"} & set(doc) and "format" not in doc:
        raise ValueError("整数或曲线声明需要 mathci/2")
    if extra:
        raise ValueError("不接受字段 " + str(extra))
    if not isinstance(doc.get("title"), str) or not doc["title"].strip():
        raise ValueError("缺少 title")
    for k in ["uses", "vars", "assume", "claims", "derivation"]:
        if not isinstance(doc.get(k, []), list) or not all(
            isinstance(v, str) for v in doc.get(k, [])
        ):
            raise ValueError(f"{k} 需要字符串列表")
    for key in [doc.get("id"), *doc.get("uses", [])]:
        if not isinstance(key, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.-]{0,79}", key):
            raise ValueError("无效编号 " + str(key))
    for k in ("let", "no_flow", "source", "ess_vs_variance"):
        if k in doc and not isinstance(doc[k], dict):
            raise ValueError(k + " 需要对象")
    if "source" in doc:
        s = doc["source"]
        if not (
            set(s) == {"file", "lines", "quote"}
            and isinstance(s["file"], str)
            and isinstance(s["lines"], list)
            and s["lines"]
            and all(type(i) is int and i > 0 for i in s["lines"])
            and isinstance(s["quote"], str)
        ):
            raise ValueError("来源需要 file、lines 和 quote")
    if "derivation" in doc and set(doc) & {"ess_vs_variance", "unsupported", "no_flow"}:
        raise ValueError("普通推导不可与专用检查混用")
    if ("ess_vs_variance" in doc or "unsupported" in doc) and (
        set(doc) & {"claims", "let", "vars", "assume", "no_flow"}
        or {"ess_vs_variance", "unsupported"} <= set(doc)
    ):
        raise ValueError("专用检查不可与普通命题混用")
    if "unsupported" in doc and not isinstance(doc["unsupported"], str):
        raise ValueError("unsupported 需要原因文本")
    return doc["id"]


def source_check(doc, root):
    if "source" not in doc:
        return "local"
    s = doc["source"]
    path = Path(s["file"])
    if not path.is_absolute():
        path = root / path
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        quote = "\n".join(lines[i - 1] for i in s["lines"])
    except (OSError, IndexError, UnicodeError):
        return "missing"
    return "ok" if s["quote"] == quote else "changed:" + digest(quote)


def ancestors(graph, keys):
    seen = set()
    todo = list(keys)
    while todo:
        k = todo.pop()
        if k not in seen:
            seen.add(k)
            todo.extend(graph.get(k, []))
    return seen


class Library:
    def __init__(self, root):
        self.root = Path(root)
        self.docs = self.root / "drafts"
        self.path = self.root / "library.json"
        self.state = read(self.path) if self.path.exists() else {"history": {}, "active": {}}
        self.history = self.state["history"]
        self.active = self.state["active"]

    def get(self, k, v=None):
        return self.history[k][(v - 1) if v else -1]

    def plan(self, extra=None, force=False):
        docs = {}
        for f in sorted(self.docs.glob("*.json")):
            doc = read(f)
            k = valid(doc)
            if f.stem != k:
                raise ValueError(f"{f.name} 文件名应为 {k}.json")
            docs[k] = doc
        if extra:
            docs[valid(extra)] = extra
        missing = set(self.history) - docs.keys()
        if missing:
            raise ValueError("草稿丢失，请先 restore 或补回文件 " + str(sorted(missing)))
        if not docs:
            raise ValueError("库内无草稿，请先 submit 一份 JSON 推导")
        if len({k.casefold() for k in docs}) != len(docs):
            raise ValueError("编号不能只靠大小写区分")
        graph = {k: d.get("uses", []) for k, d in docs.items()}
        order = list(TopologicalSorter(graph).static_order())
        stamp, strict_stamp = engine_fingerprints()
        rows = {}
        for k in order:
            if k not in docs:
                continue
            d = docs[k]
            dependencies = {p: rows[p]["version"] if p in rows else None for p in graph[k]}
            src = source_check(d, self.root)
            version_stamp = strict_stamp if d.get("format") == proof.FORMAT else stamp
            fingerprint = digest([version_stamp, d, dependencies, src])
            last = self.get(k) if self.history.get(k) else None
            if not force and last and last["fingerprint"] == fingerprint:
                rows[k] = last
            else:
                rows[k] = dict(
                    version=len(self.history.get(k, [])) + 1,
                    doc=d,
                    fingerprint=fingerprint,
                    engine=version_stamp,
                    solver=z3.get_version_string(),
                    parents=dependencies,
                    source_state=src,
                    status="STALE",
                )
        return rows, graph

    def run(self, extra=None, force=False, save=True):
        import autocheck

        rows, graph = self.plan(extra, force)
        if extra and save:
            dump(self.docs / (extra["id"] + ".json"), extra)
        updated = []
        for k, row in rows.items():
            if row["status"] != "STALE":
                continue
            bad = [p for p in graph[k] if p not in rows or rows[p]["status"] != "VERIFIED"]
            if bad:
                result = engine.result("BLOCKED", "上游缺失或未通过 " + "、".join(bad))
            elif row["source_state"] not in ("local", "ok"):
                result = engine.result(
                    "UNKNOWN", "来源未找到或已修改，需重新对照原文并更新形式化命题"
                )
            else:
                deps = ancestors(graph, graph[k])
                parents = [r.get("bindings", r["doc"]) for p, r in rows.items() if p in deps]
                if row["doc"].get("format") == proof.FORMAT:
                    result = proof.verify(row["doc"], parents)
                elif any(d.get("format") == proof.FORMAT for d in parents):
                    result = engine.result("UNKNOWN", "引用新版上游时请将下游迁移到 mathci/2")
                else:
                    result = autocheck.verify(row["doc"], parents)
            row.update(result)
            row["time"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            if save:
                self.history.setdefault(k, []).append(row)
            updated.append(k)
        if not save:
            return rows, updated
        # An already published consumer must survive the update. Unpublished
        # failed experiments do not prevent reuse of unrelated valid ancestors.
        previous = {k: list(self.get(k, v)["parents"]) for k, v in self.active.items()}
        frozen = {k for k in previous if k not in rows or rows[k]["status"] != "VERIFIED"}
        while True:
            held = ancestors(previous, frozen) | ancestors(graph, frozen)
            changed = {k for k in held if k in rows and self.active.get(k) != rows[k]["version"]}
            more = {k for k in rows if set(graph[k]) & changed}
            more |= {k for k in previous if set(previous[k]) & changed}
            if (held | more) <= frozen:
                break
            frozen |= held | more
        for k, row in rows.items():
            if row["status"] == "VERIFIED" and k not in frozen:
                self.active[k] = row["version"]
        dump(self.path, self.state)
        write(self.root / "report.md", report(rows, self.active))
        return rows, updated


def report(rows, active):
    from collections import Counter

    import autocheck

    counts = Counter(r["status"] for r in rows.values())
    lines = [
        "# 数学推导验证报告",
        "",
        " · ".join(f"{k} {v}" for k, v in sorted(counts.items())),
        "",
        "结果针对提交的形式化命题。通过项受上游假设约束。发布列保留最后一套有效版本。",
        "",
        "| 编号 | 推导 | 本次版本 | 状态 | 发布 | 直接引用 |",
        "|---|---|---:|---|---|---|",
    ]
    for k, r in rows.items():
        parents = ", ".join(f"{p}@{v}" for p, v in r["parents"].items())
        title = r["doc"]["title"].replace("|", "/").replace("\n", " ")
        lines.append(
            f"| {k} | {title} | {r['version']} | {r['status']} | {active.get(k, '—')} | {parents} |"
        )
    for k, r in rows.items():
        d = r["doc"]
        lines += ["", f"## {k}　{d['title']}", "", f"**{r['status']}**　{r['message']}", ""]
        if d.get("note"):
            lines += [d["note"], ""]
        if "source" in d:
            s = d["source"]
            numbers = "、".join(str(v) for v in s["lines"])
            lines += [
                f"原文 [{Path(s['file']).name} 第 {numbers} 行](<{Path(s['file']).as_posix()}#L{s['lines'][0]}>)",
                "",
                "<details><summary>原文摘录</summary>",
                "",
                "~~~text",
                s["quote"],
                "~~~",
                "",
                "</details>",
                "",
            ]
        if "witness" in r:
            lines += [
                "**反例或证据**",
                "",
                "~~~json",
                json.dumps(r["witness"], ensure_ascii=False, indent=2),
                "~~~",
                "",
            ]
        lines += (proof if d.get("format") == proof.FORMAT else autocheck).explain(r)
        lines += [
            "<details><summary>形式化输入及验证记录</summary>",
            "",
            "~~~json",
            json.dumps(
                {
                    **{a: b for a, b in d.items() if a != "source"},
                    **{
                        a: r[a]
                        for a in ("claim", "proved", "assumptions", "probes", "checks")
                        if a in r
                    },
                },
                ensure_ascii=False,
                indent=2,
            ),
            "~~~",
            "",
            "</details>",
            "",
        ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="MathCI 本地数学推导库")
    parser.add_argument("--lib", type=Path, default=Path("library"))
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--strict", action="store_true", help="review 和 submit 仅接受 mathci/2 JSON 推导"
    )
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("submit").add_argument("file", type=Path)
    sub.add_parser("review").add_argument("file", type=Path)
    sub.add_parser("check").add_argument("--force", action="store_true")
    sub.add_parser("status")
    sub.add_parser("graph")
    sub.add_parser("list").add_argument("term", nargs="?", default="")
    sub.add_parser("history").add_argument("id")
    for action in ("show", "restore"):
        p = sub.add_parser(action)
        p.add_argument("id")
        p.add_argument("--version", type=int, required=action == "restore")
    args = parser.parse_args()
    lib = Library(args.lib)
    action = args.action
    if action in ("review", "submit"):
        import autocheck

        if args.strict and args.file.suffix.lower() != ".json":
            raise ValueError("严格入口只接受 mathci/2 JSON 文件")
        doc = (
            autocheck.markdown(args.file)
            if args.file.suffix.lower() in (".md", ".markdown")
            else read(args.file)
        )
        if args.strict and (not isinstance(doc, dict) or doc.get("format") != proof.FORMAT):
            raise ValueError("严格入口需要 format 为 mathci/2")
        if action == "review":
            rows, _ = lib.run(doc, save=False)
            row = rows[doc["id"]]
            if args.json:
                print(json.dumps(row, ensure_ascii=False))
            else:
                print(doc["id"], row["status"], row["message"])
                print(
                    "\n".join(
                        (proof if doc.get("format") == proof.FORMAT else autocheck).explain(row)
                    )
                )
            return int(row["status"] != "VERIFIED")
    if action in ("history", "show", "restore"):
        key = args.id
        if action == "history":
            print(json.dumps(lib.history[key], ensure_ascii=False, indent=2))
            return 0
        v = args.version if args.version is not None else lib.active.get(key)
        if not v or v < 1:
            raise ValueError("没有可引用版本，请看 history")
        saved = lib.get(key, v)
        if action == "show":
            print(json.dumps(saved, ensure_ascii=False, indent=2))
            return 0
        path = lib.docs / (valid(saved["doc"]) + ".json")
        if not path.exists():
            dump(path, saved["doc"])
    if action == "list":
        data = {
            k: dict(version=v, title=lib.get(k, v)["doc"]["title"])
            for k, v in lib.active.items()
            if args.term.lower() in (k + " " + lib.get(k, v)["doc"]["title"]).lower()
        }
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    if action in ("status", "graph"):
        rows, graph = lib.plan()
        if action == "graph":
            print(json.dumps(graph, ensure_ascii=False, indent=2))
            return 0
        updated = []
    else:
        doc = doc if action == "submit" else saved["doc"] if action == "restore" else None
        rows, updated = lib.run(doc, getattr(args, "force", False))
    if args.json:
        print(json.dumps(dict(updated=updated, rows=rows, active=lib.active), ensure_ascii=False))
    else:
        for k, r in rows.items():
            print(
                f"{'*' if k in updated else ' '} {k}@{r['version']} {r['status']:9} 发布 {lib.active.get(k, '—')}  {r['doc']['title']}"
            )
        if action != "status":
            print(f"本次处理 {len(updated)} 项，报告 {lib.root / 'report.md'}")
        if action == "submit":
            print(
                "\n".join(
                    (proof if doc.get("format") == proof.FORMAT else autocheck).explain(
                        rows[doc["id"]]
                    )
                )
            )
    return int(
        any(r["status"] != "VERIFIED" or lib.active.get(k) != r["version"] for k, r in rows.items())
    )


if __name__ == "__main__":
    if sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, IndexError, TypeError, CycleError) as e:
        print("输入或库错误", e, file=sys.stderr)
        sys.exit(2)
