"""Read-only, conservative Markdown screening for MathCI. Never execute document text."""

import argparse
import ast
import hashlib
import math
import re
import sys
from collections import Counter
from pathlib import Path

from math_rules import probes
from mathci import Library, ancestors, dump, write
from mathlib_v1 import engine
from property_scan import detect

ROOT = Path(__file__).resolve().parent
UNITS = {
    "m": 1,
    "cm": 0.01,
    "mm": 0.001,
    "km": 1000,
    "s": 1,
    "ms": 0.001,
    "us": 1e-6,
    "min": 60,
    "h": 3600,
    "Hz": 1,
    "rad": 1,
    "deg": math.pi / 180,
    "pct": 0.01,
    "px": 1,
}
FUN = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "atan": math.atan,
    "asin": math.asin,
    "acos": math.acos,
    "sqrt": math.sqrt,
    "abs": abs,
    "ln": math.log,
    "exp": math.exp,
}
GREEK = "alpha beta gamma delta theta phi psi rho sigma tau omega kappa mu epsilon lambda eta nu xi chi".split()
NAME = r"[A-Za-z][A-Za-z0-9_]*"
NUM = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
TOKEN = re.compile(NUM + "|" + NAME + r"|\*\*|[()*/+^%-]")
REL = re.compile(r"(?:<=|>=|==|!=|[=≈<>])")
MARKUP = re.compile(
    r"(?s)\$\$(.{1,6000}?)\$\$|\\\[(.{1,6000}?)\\\]|"
    r"\\\((.{1,1800}?)\\\)|(?<!\\)\$([^$\n]{1,1800})\$|"
    + chr(96)
    + r"([^"
    + chr(96)
    + r"\n]{1,1200})"
    + chr(96)
)
PLAIN = re.compile(
    r"(?<![\w.])[-+]?\d[\d. ()°%*/×÷+^−-]{0,100}"
    r"(?:=|≈|≤|≥|<|>) *[+-]?\d[\d.]*(?:°|%)?(?![\w.])"
)
CAUSE = re.compile(
    r"必然|唯一|必定|严格单调|一定会|充分必要|完全由|仅由|只能由|始终|绝不会|充要条件|当且仅当"
)


def normalize(s):
    if len(s) > 4500:
        raise ValueError("表达式过长")
    s = s.replace("−", "-").replace("×", "*").replace("÷", "/").replace("·", "*")
    s = s.replace("≤", "<=").replace("≥", ">=").replace("≠", "!=").replace("π", " pi ")
    s = s.replace("²", "^2").replace("³", "^3").replace(r"\%", "%").replace("%", " pct ")
    s = s.replace("μs", "us")
    s = re.sub(r"\\(?:,|!|;|:| |quad\b|qquad\b|left\b|right\b|big[glr]*\b)", " ", s)
    for _ in range(4):
        s = re.sub(
            r"\\(?:text|mathrm|mathbf|mathit|operatorname|rm|textbf|boldsymbol|boxed)\s*\{([^{}]*)\}",
            r" \1 ",
            s,
        )
    s = s.translate(
        str.maketrans({a: " " + b for a, b in zip("αβγδθφψρστ ωκμεληνξχ".replace(" ", ""), GREEK)})
    )
    s = re.sub(r"\\(min|max|eff)\b", r"\1", s)
    s = re.sub(r"\\dot\s*\{?\s*\\?([a-zA-Z]+)\}?", r" dot_\1", s)
    s = re.sub(r"(?<![\w.])(\d{1,3}(?:,\d{3})+)(?!\d)", lambda m: m[1].replace(",", ""), s)
    s = re.sub(r"\^\s*\{?\s*\\circ\s*\}?|°", " deg ", s)
    s = re.sub(r"\\(?:times|cdot)\b", "*", s)
    s = re.sub(r"\\(?:approx|simeq|sim|cong)\b", "≈", s)
    s = re.sub(r"\\(?:equiv|triangleq)\b|:=", "=", s)
    for k, v in [("leq?", "<="), ("geq?", ">="), ("lt", "<"), ("gt", ">"), ("neq?", "!=")]:
        s = re.sub(r"\\" + k + r"\b", v, s)
    s = re.sub(r"\\Delta\s*([a-zA-Z])", r" Delta_\1", s)
    s = re.sub(r"\\(var)?(" + "|".join(GREEK + ["pi"]) + r")(?![a-zA-Z])", r" \2", s, flags=re.I)
    s = re.sub(
        r"\\(?:arcsin|arccos|arctan|sin|cos|tan|ln|exp|abs)\b",
        lambda m: " " + m[0][1:].replace("arc", "a") + " ",
        s,
    )
    s = re.sub(
        r"_\s*\{\s*([A-Za-z0-9_ ,]+)\s*\}",
        lambda m: "_" + re.sub("[ ,]+", "_", m[1].strip()) + " ",
        s,
    )
    s = re.sub(r"_\s+([A-Za-z0-9])", r"_\1", s)
    s = s.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac")
    for _ in range(12):
        prev = s
        s = re.sub(r"\\frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}", r"((\1)/(\2))", s)
        s = re.sub(r"\\sqrt\s*\{([^{}]+)\}", r" sqrt(\1)", s)
        s = re.sub(r"\^\s*\{([+-]?\d+)\}", r"^\1", s)
        if prev == s:
            break
    s = re.sub(r"\|([^|]+)\|", r" abs(\1)", s)
    s = s.replace("&", "").replace("~", " ").replace("μs", "us")
    s = s.strip().rstrip("。；,，;")
    if s.startswith("(") and s.endswith(")") and re.fullmatch(r"\([^()]*\)", s):
        s = s[1:-1]
    return s


def parse(s):
    tokens = TOKEN.findall(s)
    if not tokens or len(tokens) > 170 or "".join(tokens) != re.sub(r"\s+", "", s):
        raise ValueError("不支持的记号")
    out = []
    prev = None
    for i, t in enumerate(tokens):
        if t == "%":
            t = "pct"
        if t == "^":
            t = "**"
        atom = bool(re.fullmatch(NAME + "|" + NUM, t))
        if prev and (prev == ")" or re.fullmatch(NAME + "|" + NUM, prev)) and (atom or t == "("):
            if prev in FUN and t == "(":
                pass
            elif prev in FUN or (re.fullmatch(NAME, prev) and t == "("):
                raise ValueError("函数或乘法含义不明")
            elif re.fullmatch(NUM, prev) and re.fullmatch(NUM, t):
                raise ValueError("相邻数字")
            else:
                out.append("*")
        out.append(t)
        prev = t
    expr = "".join(out)
    tree = ast.parse(expr, mode="eval").body
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    return expr, tree, names


def numeric(tree, env):
    if isinstance(tree, ast.Constant) and type(tree.value) in (int, float):
        return float(tree.value)
    if isinstance(tree, ast.Name):
        if tree.id == "pi":
            return math.pi
        if tree.id in env:
            return env[tree.id]
        if tree.id in UNITS:
            return UNITS[tree.id]
        raise KeyError(tree.id)
    if (
        isinstance(tree, ast.Call)
        and isinstance(tree.func, ast.Name)
        and tree.func.id in FUN
        and len(tree.args) == 1
    ):
        return FUN[tree.func.id](numeric(tree.args[0], env))
    if isinstance(tree, ast.UnaryOp) and isinstance(tree.op, (ast.USub, ast.UAdd)):
        return numeric(tree.operand, env) * (-1 if isinstance(tree.op, ast.USub) else 1)
    if isinstance(tree, ast.BinOp):
        a, b = numeric(tree.left, env), numeric(tree.right, env)
        if isinstance(tree.op, ast.Add):
            return a + b
        if isinstance(tree.op, ast.Sub):
            return a - b
        if isinstance(tree.op, ast.Mult):
            return a * b
        if isinstance(tree.op, ast.Div):
            return a / b
        if isinstance(tree.op, ast.Pow) and abs(b) <= 32:
            return math.pow(a, b)
    raise ValueError("运算不支持")


def regions(text):
    # Keep line numbers, exclude fenced program listings.
    lines = text.splitlines(keepends=True)
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith((chr(96) * 3, "~~~")):
            fenced = not fenced
            lines[i] = "\n"
        elif fenced:
            lines[i] = "\n"
    text = "".join(lines)
    masked = list(text)
    hits = []
    for m in MARKUP.finditer(text):
        raw = next(x for x in m.groups() if x is not None)
        hits.append((m.start(), raw, "code" if m.group(5) else "math"))
        masked[m.start() : m.end()] = ["\n" if x == "\n" else "|" for x in m[0]]
    for m in PLAIN.finditer("".join(masked)):
        hits.append((m.start(), m[0], "plain"))
    for pos, raw, kind in sorted(hits):
        line = text.count("\n", 0, pos) + 1
        if kind == "code" and (
            re.search(r"(^-[a-zA-Z-]|^(?:using|double|float|int)\s|:=|::|^\w+/(?:\w+/)+)", raw)
            or re.search(r"=\s*[\d.]+\s+\w+\s*=", raw)
        ):
            continue
        if kind == "code" and (
            re.search(r"\b(?:MiB|KiB|GiB|MB|GB|KB)\b", raw)
            or re.search(r"\d\s*(?:ms|s|h)\s*=.*?/\s*\d+\s*(?:ms|s|h)\s*=", raw)
        ):
            yield line, "metadata", raw
            continue
        raw = re.sub(r"\\[,;! ]", " ", raw)
        raw = re.sub(
            r"_\{(?:\\(?:text|mathrm)\{[^{}]*\}|[^{}]*)\}", lambda m: m[0].replace(",", "_"), raw
        )
        for piece in re.split(
            r"\\\\|\\(?:Rightarrow|implies|Longrightarrow|quad|qquad)\b|[，；;。]|,(?!\d{3}\b)", raw
        ):
            piece = piece.strip()
            if piece:
                yield line, kind, piece
    for i, line in enumerate(lines, 1):
        if CAUSE.search(line):
            yield i, "language", line.strip()[:500]


def precision(s):
    m = re.fullmatch(r"[-+]?(\d+(?:\.\d+)?)(?:\*(deg|pct|m|s|ms|mm|cm|rad|Hz))?", s)
    if not m:
        return 0
    return 0.5 * 10 ** (-len(m[1].partition(".")[2])) * UNITS.get(m[2], 1)


def relation(op, a, b, tol):
    if op in ("=", "==", "≈"):
        return abs(a - b) <= tol
    return {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b, "!=": a != b}[op]


def algebra(lhs, op, rhs, names, assume=(), parents=()):
    claim = lhs + ("==" if op == "=" else op) + rhs
    doc = dict(vars=sorted(names), assume=list(assume), claims=[claim])
    result = engine.verify(doc, list(parents))
    return {k: result[k] for k in ("status", "reason", "message", "witness") if k in result}


class Catalog:
    """Only compare an explicit output with the same input names as a published law."""

    def __init__(self):
        lib = Library(ROOT / "library")
        rows, graph = lib.plan()
        self.rules = {}
        self.chains = {}
        for k, row in rows.items():
            if row["status"] != "VERIFIED" or lib.active.get(k) != row["version"]:
                continue
            deps = ancestors(graph, [k])
            chain = [r.get("bindings", r["doc"]) for key, r in rows.items() if key in deps]
            if any("format" in d for d in chain):
                continue
            self.chains[k] = chain
            for output, formula in row.get("bindings", row["doc"]).get("let", {}).items():
                if "diff(" in formula:
                    continue
                inputs = set(re.findall(NAME, formula))
                if len(inputs) >= 2:
                    self.rules.setdefault((output, frozenset(inputs)), []).append(
                        (k, row["version"], chain)
                    )

    def compare(self, lhs, rhs, names):
        choices = self.rules.get((lhs, frozenset(names)), [])
        if len(choices) == 1:
            key, version, chain = choices[0]
            return dict(rule=key, version=version, **algebra(lhs, "=", rhs, [], parents=chain))


def inspect(parts, op, env, catalog):
    # Split adjacent one-letter factors only when both also occur separately.
    singles = set(re.findall(r"\b[a-zA-Z]\b", " ".join(parts)))
    parts = [
        re.sub(
            r"(?<![a-zA-Z_])([a-zA-Z]{2})\b",
            lambda m: (
                "*".join(m[1])
                if set(m[1]) <= singles and m[1] not in UNITS and m[1] not in FUN and m[1] != "pi"
                else m[1]
            ),
            s,
        )
        for s in parts
    ]
    (lhs, lt, ln), (rhs, rt, rn) = map(parse, parts)
    names = ln | rn
    simple = bool(re.fullmatch(NAME, lhs))
    details = dict(expr=[lhs, op, rhs])
    if simple and op in ("=", "==") and rn:
        compared = catalog.compare(lhs, rhs, rn)
        if compared:
            details["library"] = compared
            if compared["status"] == "FAILED":
                return "LIBRARY_REVIEW", details
            if compared["status"] == "VERIFIED":
                return "LIBRARY_MATCH", details
    units = (names & set(UNITS)) - set(env)
    if units and not any(
        re.search(r"[\d)]\s*(?:" + re.escape(k) + r")\b", s) for k in units for s in parts
    ):
        if not simple:
            return "UNRESOLVED", dict(details, error="单位与符号含义不明")
        if units & rn:
            return "DEFINITION", details
    symbolic = names - set(FUN) - units - {"pi"}
    variables = symbolic - set(env)
    if symbolic & env.keys():
        details["context"] = {k: env[k] for k in sorted(symbolic & env.keys())}
    lhs_assignment = simple and op in ("=", "==", "≈") and lhs not in rn
    if lhs_assignment:
        if "/" in rhs and not rn & (set(FUN) | {"pi"} | units):
            check = algebra(rhs, "=", rhs, rn)
            if check.get("reason") == "domain":
                details["domain"] = check
        if not (rn - set(FUN) - set(UNITS) - {"pi"} - set(env)):
            value = numeric(rt, env)
            if not math.isfinite(value):
                raise ValueError("非有限数值")
            details["binding"] = {lhs: value}
        return ("DOMAIN_REVIEW" if "domain" in details else "DEFINITION"), details
    if not variables and not (simple and lhs in UNITS and lhs not in env):
        if (simple or lhs.startswith("abs(")) and op not in ("=", "==", "≈"):
            return "CONSTRAINT", details
        a, b = numeric(lt, env), numeric(rt, env)
        if not all(map(math.isfinite, (a, b))):
            raise ValueError("非有限数值")
        # Lists often display the unit only after the result. Preserve the
        # alternative interpretation, without certifying it as an identity.
        suffix = re.fullmatch(r"([-+]?\d+(?:\.\d+)?)\*(mm|ms|cm|km)", rhs)
        if suffix and not ln and op in ("=", "==", "≈") and not ln & units:
            scalar = float(suffix[1])
            if abs(a - scalar) <= precision(suffix[1]) + 1e-12:
                return "UNIT_REVIEW", dict(
                    details, values=[a, scalar], note="若等号左边也使用右侧单位则符合显示精度。"
                )
        eps = 1e-12 * max(1e-12, abs(a), abs(b))
        tol = max(eps, precision(rhs), abs(b) * 0.01 if op == "≈" else 0)
        details.update(values=[a, b], tolerance=tol)
        if relation(op, a, b, eps):
            return "NUMERIC_MATCH", details
        if relation(op, a, b, tol + eps if op in ("=", "==", "≈") else tol):
            return "ROUNDING", details
        return "NUMERIC_REVIEW", details
    if op == "≈" or names & (set(FUN) | {"pi"}):
        return "UNRESOLVED", details
    if (
        op in ("=", "==")
        and not rn
        and (re.fullmatch(NAME + r"\*\*2", lhs) or re.fullmatch(r"(" + NAME + r")\*\1", lhs))
    ):
        return "CONSTRAINT", dict(details, note="单个量的平方给出数值，可能是统计量或观测。")
    # A symbolic relation may itself be an assumption. Never call it a document
    # error until the variable scope and quantifier have been independently checked.
    if simple and not ln & rn or (not ln or not rn) and op not in ("=", "=="):
        return "CONSTRAINT", details
    if "context" in details:
        return "UNRESOLVED", dict(details, error="仅部分变量可代入，不猜测其他条件")
    if "deg" in units:
        return "UNRESOLVED", dict(details, error="含 π 的符号式")
    if units:

        def substitute(s):
            return re.sub(
                NAME, lambda m: "(" + str(UNITS[m[0]]) + ")" if m[0] in units else m[0], s
            )

        lhs, rhs = substitute(lhs), substitute(rhs)
        names = names - units
        if not ln or not (rn - units):
            return "CONSTRAINT", details
    check = algebra(lhs, op, rhs, names)
    details["proof"] = check
    if check["status"] == "VERIFIED":
        return "IDENTITY", details
    if check.get("reason") == "domain":
        return "DOMAIN_REVIEW", details
    if check["status"] == "FAILED":
        return "SYMBOLIC_REVIEW", details
    return "UNRESOLVED", details


def scan(text):
    cat = Catalog()
    rows = []
    scope = {}
    lines = text.splitlines()
    prev = 0
    for line, kind, raw in regions(text):

        def record(status, **data):
            rows.append(dict(line=line, fragment=raw, kind=kind, status=status, **data))

        if kind == "language":
            record("LANGUAGE_REVIEW")
            continue
        if kind == "metadata":
            record("UNRESOLVED", error="存储容量或分组记录，跳过标量计算")
            continue
        if any(l.startswith("#") for l in lines[prev:line]):
            scope.clear()
        prev = line
        scope = {k: v for k, v in scope.items() if line - v[0] <= 5}
        try:
            s = normalize(raw)
            if not REL.search(s):
                if kind == "math":
                    record("NO_RELATION")
                continue
            terms = REL.split(s)
            ops = REL.findall(s)
            inferred = {}
            for i, op in enumerate(ops):
                try:
                    env = {k: v[1] for k, v in scope.items()}
                    status, info = inspect(terms[i : i + 2], op, env, cat)
                    if "context" in info:
                        info["context_lines"] = {k: scope[k][0] for k in info["context"]}
                    if "binding" in info:
                        inferred.update(info["binding"])
                    record(status, **info)
                except ZeroDivisionError:
                    record("DOMAIN_REVIEW", error="数值代入时分母为零", pair=terms[i : i + 2])
                except (SyntaxError, ValueError, KeyError, ArithmeticError, RecursionError) as err:
                    record("UNRESOLVED", error=str(err), pair=terms[i : i + 2])
            if re.fullmatch(NAME, terms[0].strip()) and ops[0] in ("=", "==", "≈"):
                scope.pop(terms[0].strip(), None)
            scope.update({k: (line, v) for k, v in inferred.items()})
        except (ValueError, RecursionError) as err:
            record("UNRESOLVED", error=str(err))
    from document_checks import detect_auto
    from piecewise import scan_cases

    rows.extend(scan_cases(text, normalize, parse))
    rows.extend(detect_auto(text, MARKUP, regions, normalize, parse))
    rows.extend(probes(text, cat))
    rows.extend(detect(text, cat, normalize, parse))
    return rows


LABELS = {
    "AUTO_REVIEW": "推导自动配对反例候选",
    "AUTO_MATCH": "推导自动配对子项通过",
    "CONDITION_REVIEW": "必要条件待核对",
    "AUTO_DIAGNOSTIC": "附加性质不成立，未必是原文错误",
    "PROPERTY_REVIEW": "性质反例候选",
    "PROPERTY_MATCH": "性质子项通过",
    "MODEL_REVIEW": "模型反例候选",
    "NUMERIC_REVIEW": "数值复核",
    "SYMBOLIC_REVIEW": "符号复核",
    "DOMAIN_REVIEW": "分母条件",
    "UNIT_REVIEW": "省略单位的可能写法",
    "LIBRARY_REVIEW": "与库有差异",
    "LANGUAGE_REVIEW": "文字线索",
    "LIBRARY_MATCH": "同名公式符合库内模型",
    "NUMERIC_MATCH": "数值相符",
    "ROUNDING": "容差内",
    "IDENTITY": "恒等式通过",
    "CONSTRAINT": "条件或边界",
    "DEFINITION": "定义或赋值",
    "UNRESOLVED": "未判定",
    "NO_RELATION": "未提取关系",
}
REVIEWS = [k for k in LABELS if k.endswith("_REVIEW")]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest():
    files = [
        "mathscan.py",
        "document_checks.py",
        "piecewise.py",
        "math_rules.py",
        "mathprops.py",
        "property_scan.py",
        "autocheck.py",
        "inference.py",
        "mathci.py",
        "mathlib_v1/engine.py",
        "library/library.json",
    ]
    files += sorted(
        p.relative_to(ROOT).as_posix() for p in (ROOT / "library/drafts").glob("*.json")
    )
    return {f: sha(ROOT / f) for f in files}


def run(path, out, span=None):
    if out.exists():
        raise ValueError("输出目录已存在，请指定新目录")
    path = path.resolve()
    content = path.read_bytes()
    text = content.decode("utf-8-sig")
    if span:
        start, end = span
        if not 1 <= start <= end <= len(text.splitlines()):
            raise ValueError("检查行范围无效")
        text = "\n" * (start - 1) + "\n".join(text.splitlines()[start - 1 : end])
    rows = scan(text)
    counts = Counter(r["status"] for r in rows)
    report = dict(
        file=path.as_posix(),
        sha256=hashlib.sha256(content).hexdigest(),
        inputs=manifest(),
        python=sys.version,
        solver=engine.z.get_version_string(),
        span=span,
        counts=counts,
        records=rows,
    )
    out.mkdir(parents=True)
    dump(out / "scan.json", report)
    lines = [
        "# " + path.name + " 自动初筛",
        "",
        "[完整提取记录](scan.json)",
        "",
        "行号指向公式块起点。计数按关系片段，同一行可能有多项。未提取关系只统计数学标记片段。",
        "数值按常见单位换算，未验证量纲。近似数容差取显示末位半单位与 1% 中的较大值。跨行赋值只回看本节五行。符号按自由实数试探，反例可能违反上下文约束。文字仅作线索。",
        "",
    ]
    for k, v in LABELS.items():
        lines.append(f"- {v} {counts[k]}")
    for key in LABELS:
        if not counts[key] or key == "NO_RELATION":
            continue
        lines += ["", "## " + LABELS[key], ""]
        for row in rows:
            if row["status"] != key:
                continue
            i = row["line"]
            lines += [
                f"### [L{i}](<{path.as_posix()}#L{i}>)",
                "",
                "~~~text",
                row["fragment"],
                "~~~",
                "",
            ]
            for what in (
                "title",
                "note",
                "expr",
                "values",
                "binding",
                "context",
                "context_lines",
                "library",
                "domain",
                "model",
                "proof",
                "error",
            ):
                if what in row:
                    lines.append("- " + what + " " + str(row[what]))
            lines.append("")
    write(out / "report.md", "\n".join(lines) + "\n")
    print(path.name, dict(counts))
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--lines", nargs=2, type=int)
    opts = cli.parse_args()
    run(opts.file, opts.output, opts.lines)
