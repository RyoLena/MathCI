"""Conservative bridge from unfenced Markdown math to the derivation verifier."""

import ast
import re

from autocheck import NAME, SAFE, clean, verify
from mathlib_v1 import engine


def conditions(text, regions, normalize, parse):
    """Show the necessary input condition, even for a partial formula containing functions."""
    seen = set()
    for line, kind, raw in regions(text):
        if kind not in ("math", "code"):
            continue
        if kind == "code" and not re.search(r"[=<>]|sqrt|acos|asin|ln\(", raw):
            continue
        # Exclude unit suffixes before parsing divisions. A standalone
        # algebraic denominator called s is still a legitimate variable.
        raw_math = re.sub(
            r"\\(?:text|mathrm)\{\s*(?:m|mm|cm|rad|deg|km)\s*/\s*(?:s|h)(?:²|\^2)?\s*\}", "", raw
        )
        raw_math = re.sub(
            r"(?<=\d)\s*(?:m|mm|cm|rad|deg|km)\s*/\s*(?:s|h)(?:²|\^2)?(?!\w)", "", raw_math
        )
        s = normalize(raw_math)
        for term in re.split(r"<=|>=|==|!=|[=≈<>]", s):
            if not re.search(r"/|sqrt|asin|acos|ln", term):
                continue
            try:
                source, n, _ = parse(term)
                for node in ast.walk(n):
                    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
                        part = node.right
                        op = "denominator"
                    elif (
                        isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Name)
                        and node.func.id in ("sqrt", "acos", "asin", "ln")
                        and len(node.args) == 1
                    ):
                        part = node.args[0]
                        op = node.func.id
                    else:
                        continue
                    variables = {v.id for v in ast.walk(part) if isinstance(v, ast.Name)}
                    if not variables or variables & {"pi", "deg", "pct", "cm", "mm", "Hz", "ms"}:
                        continue
                    if any(isinstance(v, ast.Call) for v in ast.walk(part)):
                        continue
                    arg = ast.get_source_segment(source, part)
                    claim = dict(
                        denominator=f"({arg})!=0", sqrt=f"({arg})>=0", ln=f"({arg})>0"
                    ).get(op, f"-1<=({arg})<=1")
                    if (line, claim) in seen:
                        continue
                    seen.add((line, claim))
                    proof = engine.verify(dict(vars=sorted(variables), claims=[claim]), [])
                    if proof["status"] != "FAILED":
                        continue
                    yield dict(
                        line=line,
                        fragment=raw,
                        kind="precondition",
                        status="CONDITION_REVIEW",
                        title="必要定义域条件 " + claim,
                        note="自由实数域试探。需核对上下文是否已排除该输入。",
                        condition=claim,
                        proof=proof,
                    )
            except SAFE:
                continue


def intervals(text):
    """Check displayed widths. A negative signed margin may denote an empty interval."""
    number = r"([+-]?\d+(?:\.\d+)?)"
    pattern = re.compile(
        r"\[\s*"
        + number
        + r"\s*[,，]\s*"
        + number
        + r"\s*\]\s*(mm|cm|m)?\s*[（(]\s*(?:宽度?|余量)?\s*"
        + number
        + r"\s*(mm|cm|m)\b"
    )
    scale = {"mm": 0.001, "cm": 0.01, "m": 1}
    fence = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith((chr(96) * 3, "~~~")):
            fence = not fence
            continue
        if fence:
            continue
        for match in pattern.finditer(line.replace(chr(96), "").replace("*", "")):
            lo, hi, unit, value, target = match.groups()
            expected = (float(hi) - float(lo)) * scale[unit or "m"] / scale[target]
            half = 0.5 * 10 ** (-len(value.partition(".")[2]))
            yield dict(
                line=i,
                kind="interval",
                fragment=match[0],
                values=[expected, float(value)],
                status="NUMERIC_MATCH"
                if abs(expected - float(value)) <= half + 1e-10
                else "NUMERIC_REVIEW",
                title="区间端点差与标注宽度",
                note="按有符号宽度复算。" + ("未标端点单位时暂以米计。" if not unit else ""),
            )


def groups(text, markup, normalize, parse):
    """Do not infer premises from prose or carry assignments across paragraphs."""
    lines = text.splitlines(keepends=True)
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith((chr(96) * 3, "~~~")):
            fenced = not fenced
            lines[i] = "\n"
        elif fenced:
            lines[i] = "\n"
    body = "".join(lines)
    candidates = []
    covered = set()
    for m in markup.finditer(body):
        num = body.count("\n", 0, m.start()) + 1
        raw = next(t for t in m.groups() if t is not None)
        covered.update(range(num, num + m[0].count("\n") + 1))
        if m.group(5) and not re.match(r"^\s*[A-Za-z]\w*\s*=", raw):
            continue
        for part in re.split(
            r"\\(?:qquad|quad)\b|[；;。]|(?<!\\)\\\\(?![^\n]*\\end\{[pb]matrix\})", raw
        ):
            candidates.append((num, part.strip()))
    for i, line in enumerate(lines, 1):
        if i not in covered and re.match(
            r"^\s*(?:(?:假设|前提|已知|assume)[:： ]|[A-Za-z]\w*(?:\([^)]*\))?\s*=)", line
        ):
            candidates.append((i, line.strip()))
    section = ""
    block = []
    prev = 0
    for num, raw in sorted(candidates, key=lambda x: x[0]):
        headers = [line.strip("# \n\r") for line in lines[prev:num] if line.startswith("#")]
        if headers:
            section = headers[-1]
        if block and (num > prev + 1 or headers or len(block) >= 14):
            yield block
            block = []
        prev = num
        if not raw or len(raw) > 1500 or "≈" in raw:
            continue
        s = clean(raw)
        if re.search(r"\\|[\d)]\s*[A-Za-z]|[A-Za-z]\s+[A-Za-z]", s) and not re.match(
            r"(假设|前提|已知|assume)", s
        ):
            norm = normalize(raw)
            bits = re.split(r"(<=|>=|==|!=|[=<>])", norm)
            try:
                s = "".join(parse(v)[0] if i % 2 == 0 else v for i, v in enumerate(bits))
            except SAFE:
                pass
        if re.fullmatch(r"(?:假设|前提|已知|assume)[:： ].+", s) or re.match(
            r"^" + NAME + r"(?:\([\w,\s]+\))?\s*=(?!=)", s
        ):
            if re.search(r"\\|[{}]|(?:\d|\*)\s*\b(?:mm|cm|ms|Hz|rad|deg|pct)\b", s):
                continue
            key = s.split("=")[0].strip()
            if any(key == entry[2].split("=")[0].strip() for entry in block):
                yield block
                block = []
            block.append((num, raw, s, section))
    if block:
        yield block


def detect_auto(text, markup, regions, normalize, parse):
    yield from conditions(text, regions, normalize, parse)
    yield from intervals(text)
    for block in groups(text, markup, normalize, parse):
        doc = dict(
            id="Excerpt", title=block[0][3] or "公式片段", derivation=[entry[2] for entry in block]
        )
        row = verify(doc, [])
        for c in row.get("checks", []):
            if c["level"] != "L2":
                continue
            line = next((i for i, _, s, _ in block if s == c["statement"]), block[0][0])
            yield dict(
                line=line,
                kind="automatic",
                fragment="\n".join(raw for _, raw, _, _ in block),
                title=c["title"],
                note=c["why"] + "。按同一段内的公式尝试配对，须核对变量含义与上下文。",
                status={
                    "VERIFIED": "AUTO_MATCH",
                    "FAILED": "AUTO_REVIEW" if c["required"] else "AUTO_DIAGNOSTIC",
                    "UNKNOWN": "UNRESOLVED",
                }[c["status"]],
                proof=c,
                extracted=doc,
                unresolved=row.get("unresolved", []),
            )
