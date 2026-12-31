"""Extract guards from LaTeX cases without imposing an if/else priority."""

import ast
import re

from autocheck import SAFE
from mathlib_v1 import engine
from mathprops import TITLES, evaluate


def normalized(s, normalize):
    s = s.replace(r"\_", "_")
    # Superscript labels are part of a state name, not an exponent.
    s = re.sub(r"\^\{\\(?:text|mathrm)\{(\w+)\}\}", r"_\1", s)
    s = re.sub(r"\\(?:text|mathrm)\{(\w+)\}", r"\1", s)
    s = re.sub(r"\\([a-zA-Z]+)(?=_)", r"\1", s)
    s = re.sub(r"\\(?:land|wedge)\b", " and ", s)
    s = re.sub(r"\\(?:lor|vee)\b", " or ", s)
    s = re.sub(
        r"10\^\{-(\d{1,2})\}", lambda m: "0." + "0" * (int(m[1]) - 1) + "1" if int(m[1]) else "1", s
    )
    s = re.sub(r"\\(?:operatorname)\{clamp\}", "clip", s)
    s = normalize(s)
    s = re.sub(r"(?<=\w)\s+_", "_", s)
    return s.strip()


def guard_expr(raw, normalize, parse):
    s = normalized(raw, normalize)
    out = []
    for p in re.split(r"(\band\b|\bor\b|<=|>=|==|!=|<|>|=)", s):
        if p.strip() in ("and", "or", "<=", ">=", "==", "!=", "<", ">", "="):
            out.append("==" if p == "=" else p)
        else:
            out.append(parse(p)[0])
    return " ".join(out)


def names(*texts):
    return sorted(
        {
            n.id
            for s in texts
            for n in ast.walk(ast.parse(s, mode="eval"))
            if isinstance(n, ast.Name) and n.id not in ("abs", "min", "max", "clip")
        }
    )


def ambiguity(guards, outputs):
    """Find a witness where two defined active expressions give different values."""
    z = engine.z
    for i, g in enumerate(guards):
        for j, h in enumerate(guards[:i]):
            try:
                ctx = engine.Context()
                ctx.load(dict(vars=names(g, h, outputs[i], outputs[j])))
                x, y = ctx.parse(outputs[i]), ctx.parse(outputs[j])
                both = z.And(ctx.parse(g), ctx.parse(h))
                constraints = [both, x != y, *(cond for _, cond in ctx.guards)]
                # Prefer a readable witness with positive, unit coefficients.
                # Relax this preference completely before reporting no example.
                unit = [v == 1 for k, v in ctx.variables.items() if k not in names(g, h)]
                m = ctx.query(*constraints, *unit)
                if m is None and unit:
                    m = ctx.query(*constraints)
                if m is not None:
                    return dict(
                        branches=[j + 1, i + 1],
                        inputs=ctx.values(m),
                        outputs=[str(m.eval(val, model_completion=True)) for val in [y, x]],
                    )
            except SAFE:
                continue


def scan_cases(text, normalize, parse):
    masked = []
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith((chr(96) * 3, "~~~")):
            fenced = not fenced
            masked.append("")
        else:
            masked.append("" if fenced else line)
    body = "\n".join(masked)
    for block in re.finditer(r"\\begin\{cases\}(.{1,4500}?)\\end\{cases\}", body, flags=re.S):
        at = body.count("\n", 0, block.start()) + 1

        def row(status, **info):
            return dict(line=at, fragment=block[0], kind="piecewise", status=status, **info)

        guards = []
        outputs = []
        try:
            parts = [p for p in block[1].split("\\\\") if p.strip()]
            if not 2 <= len(parts) <= 12:
                raise ValueError("分支数超出限制")
            for i, part in enumerate(parts):
                value, cond = part.split("&", 1)
                cond = cond.strip()
                if re.fullmatch(r"(?:\\text\{)?(?:其他|其它|否则|otherwise|else)\}?", cond):
                    if i != len(parts) - 1:
                        raise ValueError("默认分支需位于最后")
                    guard = "not (" + " or ".join("(" + g + ")" for g in guards) + ")"
                else:
                    guard = guard_expr(cond, normalize, parse)
                guards.append(guard)
                outputs.append(normalized(value.strip().rstrip(",，"), normalize))
            for k in ("coverage", "exclusion", "partition"):
                proof = evaluate(dict(kind=k, guards=guards, vars=names(*guards)), {})["proof"]
                if k == "exclusion" and proof["status"] == "FAILED":
                    different = ambiguity(guards, outputs)
                    if different:
                        proof["different_outputs"] = different
                yield row(
                    {"VERIFIED": "AUTO_MATCH", "FAILED": "AUTO_REVIEW", "UNKNOWN": "UNRESOLVED"}[
                        proof["status"]
                    ],
                    title=TITLES[k],
                    guards=guards,
                    outputs=outputs,
                    proof=proof,
                    note="各分支按并列数学条件解释。如果实现采用顺序优先，需核实优先级。",
                )
            for i, (g, val) in enumerate(zip(guards, outputs), 1):
                try:
                    tree = ast.parse(val, mode="eval")
                    for n in ast.walk(tree):
                        if not isinstance(n, ast.BinOp) or not isinstance(n.op, ast.Div):
                            continue
                        den = ast.get_source_segment(val, n.right)
                        if not names(den):
                            continue
                        claim = f"({den})!=0"
                        proof = evaluate(
                            dict(kind="implication", when=g, must=claim, vars=names(g, den)), {}
                        )["proof"]
                        yield row(
                            {
                                "VERIFIED": "AUTO_MATCH",
                                "FAILED": "CONDITION_REVIEW",
                                "UNKNOWN": "UNRESOLVED",
                            }[proof["status"]],
                            title=f"第 {i} 支除法要求 " + claim,
                            proof=proof,
                            condition=claim,
                            guards=[g],
                            note="仅在本分支条件成立时检查分母。还要核对章节外的参数定义。",
                        )
                except SAFE:
                    continue
        except SAFE as exc:
            yield row("UNRESOLVED", error="分段条件识别失败 " + str(exc))
