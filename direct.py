"""Direct proof input. No role matching, property dispatch, or free variable inference."""

import ast
import re

from autocheck import FUNCS, NAME, SAFE, Derivation, clean, expr, flatten, require, shape
from mathlib_v1 import engine


def prepare(doc):
    """Make the input contract explicit in saved drafts, without migrating old versions."""
    if set(doc).intersection(("unsupported", "ess_vs_variance", "no_flow")):
        raise ValueError("专用旧格式请加 --legacy，逐式模式只接受推导")
    return dict(doc, mode="direct")


class Direct(Derivation):
    def __init__(self, doc, parents):
        super().__init__(doc, parents)
        self.infer_names = False
        self.derived = True

    def infer(self):
        # The assertions below are the whole proof obligation.
        return

    def value(self, node, text):
        for n in ast.walk(node):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
                require(
                    n.func.id not in ("sin", "cos"),
                    "逐式模式不近似三角函数。可显式声明 c、s 及其适用前提",
                )
        return super().value(node, text)

    def definition(self, lhs, rhs):
        m = re.fullmatch(r"(" + NAME + r")(?:\(([^()]+)\))?", lhs)
        require(m, "定义左侧需要新名称或函数签名")
        args = [self.name(x.strip()) for x in m[2].split(",")] if m[2] else []
        require(len(set(args)) == len(args), "函数自变量重复")
        require(
            all(
                x in [key for d in [*self.parents, self.base] for key in d.get("vars", [])]
                for x in args
            ),
            "函数参数必须是已声明的独立变量",
        )
        self.define(m[1], self.parse(rhs), args)

    def compare(self, raw, premise=False):
        # Split at top-level comparisons only. Boolean expressions stay intact.
        s = re.sub(r"(?<![=<>!])=(?!=)", "==", raw)
        n = expr(s)
        if not isinstance(n, ast.Compare):
            require(isinstance(n, (ast.BoolOp, ast.UnaryOp)), "每行需要关系式，定义使用 :=")
            self.relation(s, premise)
            return
        nodes = [n.left, *n.comparators]
        symbols = {
            ast.Eq: "=",
            ast.NotEq: "!=",
            ast.Lt: "<",
            ast.LtE: "<=",
            ast.Gt: ">",
            ast.GtE: ">=",
        }
        for i, op in enumerate(n.ops):
            left, right = nodes[i : i + 2]
            symbol = symbols.get(type(op))
            require(symbol, "不支持的比较运算")
            statement = (
                f"{ast.get_source_segment(s, left)} {symbol} {ast.get_source_segment(s, right)}"
            )
            self.active = statement
            try:
                a, b = self.value(left, s), self.value(right, s)
                require(shape(a) == shape(b), f"两边维度不一致 {shape(a)} 与 {shape(b)}")
                require(not shape(a) or symbol == "=", "向量和矩阵只支持等式")
                token = "==" if symbol == "=" else symbol
                claims = [f"({x}){token}({y})" for x, y in zip(flatten(a), flatten(b))]
                if premise:
                    self.base["assume"].extend(claims)
                else:
                    self.assertions.append((statement, claims))
            except SAFE as exc:
                if premise:
                    raise
                self.gap(exc)

    def load(self):
        declared = self.base["vars"]
        require(
            all(re.fullmatch(NAME, x) and x not in FUNCS for x in declared),
            "变量名非法或与函数名冲突",
        )
        require(len(set(declared)) == len(declared), "重复声明变量")
        require(not set(declared) & self.arrays.keys(), "变量与上游数组重名")
        for k, v in self.doc.get("let", {}).items():
            self.active = k + " := " + str(v)

            def array_text(item):
                if isinstance(item, list):
                    return "[" + ",".join(map(array_text, item)) + "]"
                require(type(item) in (str, int, float), "非法定义")
                return str(item)

            self.definition(k, clean(array_text(v)))
        for raw in self.doc.get("assume", []):
            self.active = raw
            self.compare(clean(raw), True)
        for raw in self.doc.get("derivation", []):
            self.active = raw
            try:
                s = clean(raw)
                if ":=" in s:
                    left, right = s.split(":=", 1)
                    self.definition(left.strip(), right.strip())
                else:
                    self.compare(s)
            except SAFE as exc:
                self.gap(exc)
        for raw in self.doc.get("claims", []):
            self.active = raw
            try:
                self.compare(clean(raw))
            except SAFE as exc:
                self.gap(exc)


def verify(doc, parents):
    audit = Direct(doc, parents)
    try:
        row = audit.run()
    except SAFE as exc:
        return engine.result(
            "UNKNOWN",
            "输入未能完整核验",
            checks=audit.checks,
            unresolved=[*audit.gaps, dict(statement=audit.active, reason=str(exc))],
        )
    if row["status"] == "VERIFIED":
        row["message"] = f"前提与定义域有效，{len(audit.assertions)} 条关系逐条成立"
    elif row["status"] == "UNKNOWN" and not audit.assertions and not audit.gaps:
        row["message"] = "没有待证关系。:= 仅定义符号，等式请使用 ="
    return row


def explain(row):
    lines = []
    for i, c in enumerate(row.get("checks", [])):
        label = "前提与定义域" if not i else str(i) + ". " + c["statement"]
        lines += ["- " + c["status"] + "　" + chr(96) + label + chr(96)]
        if c["status"] != "VERIFIED":
            lines += ["  - " + c.get("detail", c["message"])]
            if c.get("witness"):
                lines += ["  - 反例　" + ", ".join(f"{k}={v}" for k, v in c["witness"].items())]
            if len(c["claims"]) > 1 and c.get("claim"):
                lines += ["  - 分量　" + chr(96) + c["claim"] + chr(96)]
    for gap in row.get("unresolved", []):
        lines += ["- UNKNOWN　" + chr(96) + gap["statement"] + chr(96) + "　" + gap["reason"]]
    return lines + [""] if lines else []
