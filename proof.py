"""MathCI/2. The only dispatch keys are syntactic operators, never the names of variables."""

import ast
import operator
import re
from fractions import Fraction as F

import curve_proof
from mathlib_v1 import engine
from mathlib_v1.engine import Unsupported, boolean, number, require, z

FORMAT = "mathci/2"
ERRORS = (
    ValueError,
    TypeError,
    IndexError,
    KeyError,
    OverflowError,
    RecursionError,
    SyntaxError,
    z.Z3Exception,
)


def validate(doc):
    mandatory = {"format", "id", "title", "vars", "assume", "let", "steps"}
    allowed = mandatory | {"integers", "uses", "source", "note", "curves"}
    curve_proof.validate(doc.get("curves", {}))
    require(doc.get("format") == FORMAT, "需要 format = mathci/2")
    require(mandatory <= doc.keys(), "缺少字段 " + str(sorted(mandatory - doc.keys())))
    require(
        not (doc.keys() - allowed), "不接受检查项或多余字段 " + str(sorted(doc.keys() - allowed))
    )
    for k in ("steps", "vars", "assume", "integers", "uses"):
        a = doc.get(k, [])
        require(
            type(a) is list and all(type(x) is str and x.strip() for x in a), k + " 需要字符串列表"
        )
    require(doc["steps"], "必须写明待证关系")
    require(
        type(doc["let"]) is dict and all(type(x) is str and x.strip() for x in doc["let"].values()),
        "定义值应为表达式字符串",
    )
    require(isinstance(doc.get("note", ""), str), "note 需要文本")
    require(set(doc.get("integers", [])) <= set(doc["vars"]), "整数必须先列入 vars")
    names = doc["vars"] + list(doc["let"])
    require(
        len(names) == len(set(names)) and all(engine.IDENT.fullmatch(k) for k in names),
        "变量名非法或重复",
    )


def minor(a, i, j):
    return [row[:j] + row[j + 1 :] for n, row in enumerate(a) if i != n]


def det(a):
    if not a:
        return z.RealVal(1)
    return sum((-1) ** j * x * det(minor(a, 0, j)) for j, x in enumerate(a[0]))


def mat(a):
    require(
        isinstance(a, list)
        and 1 <= len(a) <= 12
        and all(
            isinstance(r, list)
            and 1 <= len(r) <= 12
            and len(r) == len(a[0])
            and all(z.is_arith(x) for x in r)
            for r in a
        ),
        "需要各行等长的实矩阵，最多 12×12",
    )
    return a


def transpose(a):
    return list(map(list, zip(*mat(a))))


def rat(x):
    return z.RealVal(str(x))


def frac(x):
    v = z.simplify(x)
    require(z.is_rational_value(v), "区间计算需要有理数端点")
    return F(v.numerator_as_long(), v.denominator_as_long())


# atan(1) = pi/4. Bound pi with decimal rationals and atan with alternating sums.
PI = F("3.141592653589793238462643383279")
PI_HI = PI + F(1, 10**30)


def atan_bounds(x):
    if x < 0:
        lo, hi = atan_bounds(-x)
        return -hi, -lo
    if x > 1:
        lo, hi = atan_bounds(1 / x)
        return PI / 2 - hi, PI_HI / 2 - lo
    if x > F(1, 2):
        lo, hi = atan_bounds((1 - x) / (1 + x))
        return PI / 4 - hi, PI_HI / 4 - lo
    s = sum((-1) ** i * x ** (2 * i + 1) / (2 * i + 1) for i in range(20))
    return s, s + x**41 / 41


def syntax(s):
    return re.sub(
        r"(?<![<>=!])=(?!=)",
        "==",
        s.replace("^", "**").replace("≤", "<=").replace("≥", ">=").replace("≠", "!="),
    )


class Context(engine.Context):
    def __init__(self):
        super().__init__()
        self.path = z.BoolVal(True)
        self.obligations = []
        self.arcs = []
        self.pi = None
        self.int_names = set()
        self.facts = []
        self.in_assumption = False
        self.serial = 0
        self.comparisons = {}
        self.partial = {}

    def fresh(self):
        self.serial += 1
        return z.Real("@aux" + str(self.serial))

    def query(self, *extra):
        if not self.int_names:
            return super().query(*extra)
        s = z.Solver()
        s.set(timeout=3500)
        s.add(*self.premises, *extra)
        status = s.check()
        if status == z.unknown:
            raise Unsupported("整数求解未判定 " + s.reason_unknown())
        return s.model() if status == z.sat else None

    def guard(self, kind, text, predicate, extra=None):
        want = z.simplify(z.Implies(self.path, predicate))
        if z.is_true(want) and kind == "domain":
            return
        self.obligations.append((kind, text, want, extra))

    def under(self, path, node, text):
        old = self.path
        try:
            self.path = z.And(old, path)
            return self.visit(node, text)
        finally:
            self.path = old

    def visit(self, n, text):
        def rec(x):
            return self.visit(x, text)

        def code(x):
            return ast.get_source_segment(text, x)

        if isinstance(n, ast.List):
            return [rec(x) for x in n.elts]
        if isinstance(n, ast.Attribute) and n.attr == "T":
            return transpose(rec(n.value))
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.MatMult):
            a, b = mat(rec(n.left)), transpose(rec(n.right))
            require(len(a[0]) == len(b[0]), "矩阵乘积内维不同")
            return [[sum(u * v for u, v in zip(r, c)) for c in b] for r in a]
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult)):
            a, b = rec(n.left), rec(n.right)
            if isinstance(n.op, ast.Mult):
                if isinstance(a, list):
                    return [[x * number(b) for x in row] for row in mat(a)]
                if isinstance(b, list):
                    return [[number(a) * x for x in row] for row in mat(b)]
                return number(a) * number(b)
            fn = operator.add if isinstance(n.op, ast.Add) else operator.sub
            if isinstance(a, list) or isinstance(b, list):
                a, b = mat(a), mat(b)
                require(len(a) == len(b) and len(a[0]) == len(b[0]), "矩阵加减法形状不同")
                return [[fn(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)]
            return fn(number(a), number(b))
        if isinstance(n, ast.Compare):
            # Walk each operand once, including chained relations.
            a = rec(n.left)
            tests = []
            for op, right in zip(n.ops, n.comparators):
                b = rec(right)
                if isinstance(a, list) or isinstance(b, list):
                    u, v = mat(a), mat(b)
                    require(len(u) == len(v) and len(u[0]) == len(v[0]), "矩阵等式形状不同")
                    require(isinstance(op, (ast.Eq, ast.NotEq)), "矩阵仅支持等于或不等于")
                    same = z.And(*[x == y for r, s in zip(u, v) for x, y in zip(r, s)])
                    tests.append(same if isinstance(op, ast.Eq) else z.Not(same))
                else:
                    number(a)
                    number(b)
                    if len(n.ops) == 1:
                        self.comparisons[id(n)] = (a, b)
                    ops = {
                        ast.Eq: operator.eq,
                        ast.NotEq: operator.ne,
                        ast.Gt: operator.gt,
                        ast.Lt: operator.lt,
                        ast.GtE: operator.ge,
                        ast.LtE: operator.le,
                    }
                    require(type(op) in ops, "不支持的比较")
                    tests.append(ops[type(op)](a, b))
                a = b
            return z.And(*tests)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
            fn = n.func.id
            args = n.args
            if fn == "unresolved":
                raise Unsupported("待形式化 " + code(n))
            if fn == "implies" and len(args) == 2:
                g = boolean(rec(args[0]))
                return z.Implies(g, boolean(self.under(g, args[1], text)))
            if fn == "cases":
                self.smooth = False
                require(4 <= len(args) <= 24 and len(args) % 2 == 0, "cases 需要至少两对条件和值")
                gs = [boolean(rec(g)) for g in args[::2]]
                vals = [number(self.under(g, v, text)) for g, v in zip(gs, args[1::2])]
                self.guard("coverage", "至少一条分支生效", z.Or(*gs))
                for i, g in enumerate(gs):
                    for j, h in enumerate(gs[:i]):
                        self.guard(
                            "exclusion",
                            f"第 {j + 1} 与第 {i + 1} 支互斥",
                            z.Not(z.And(g, h)),
                            (vals[j], vals[i]),
                        )
                out = vals[-1]
                for g, v in reversed(list(zip(gs, vals))[:-1]):
                    out = z.If(g, v, out)
                return out
            if fn == "approx" and len(args) == 3:
                x, y, t = [number(rec(v)) for v in args]
                self.guard("domain", code(args[2]) + " >= 0", t >= 0)
                return z.And(x - y <= t, y - x <= t)
            if fn == "inv" and len(args) == 1:
                a = mat(rec(args[0]))
                require(len(a) == len(a[0]) <= 5, "求逆只支持 1 至 5 阶方阵")
                d = det(a)
                self.guard("domain", "det(" + code(args[0]) + ") != 0", d != 0)
                return [
                    [(-1) ** (i + j) * det(minor(a, j, i)) / d for j in range(len(a))]
                    for i in range(len(a))
                ]
            if fn == "det" and len(args) == 1:
                a = mat(rec(args[0]))
                require(len(a) == len(a[0]) <= 5, "行列式只支持 1 至 5 阶方阵")
                return det(a)
            if fn == "sqrt" and len(args) == 1:
                a = number(rec(args[0]))
                self.guard("domain", code(args[0]) + " >= 0", a >= 0)
                root = self.fresh()
                self.premises.append(z.Implies(a >= 0, z.And(root >= 0, root * root == a)))
                return root
            if fn in ("atan", "pi"):
                require(not self.in_assumption, "区间函数不能作为前提")
                if fn == "pi" and not args:
                    if self.pi is None:
                        self.pi = self.fresh()
                        self.premises.extend([self.pi >= rat(PI), self.pi <= rat(PI_HI)])
                    return self.pi
                require(fn == "atan" and len(args) == 1, "atan 需要一项，pi 无参数")
                a = number(rec(args[0]))
                y = self.fresh()
                self.arcs.append((a, y))
                self.premises.extend([y >= -rat(PI_HI / 2), y <= rat(PI_HI / 2)])
                return y
            if fn == "diff":
                require(
                    len(args) == 2
                    and isinstance(args[1], ast.Name)
                    and args[1].id in self.variables
                    and args[1].id not in self.int_names,
                    "偏导需指定独立实变量",
                )
                a = number(rec(args[0]))
                todo = [a]
                seen = set()
                while todo:
                    term = todo.pop()
                    if term.get_id() in seen:
                        continue
                    seen.add(term.get_id())
                    require(
                        not (z.is_const(term) and str(term).startswith("@aux")),
                        "仅支持有理函数偏导",
                    )
                    todo.extend(term.children())
                return engine.derivative(a, self.variables[args[1].id])
        # Capture ordinary rational guards at the current conditional scope.
        out = super().visit(n, text)
        while self.guards:
            desc, pred = self.guards.pop()
            label = desc if desc.startswith("clip ") else "(" + desc + ") != 0"
            self.guard("domain", label, pred)
        return out

    def load_model(self, doc):
        for k in doc.get("vars", []):
            if k in doc.get("integers", []):
                self.int_names.add(k)
                self.put(k, z.ToReal(z.Int(k)))
                self.variables[k] = self.env[k]
            else:
                self.put(k)
        for k, s in doc.get("let", {}).items():
            before = len(self.obligations)
            v = self.parse(syntax(s))
            deps = set(range(before, len(self.obligations)))
            for token in re.findall(r"\b[A-Za-z]\w*", s):
                deps.update(self.partial.get(token, ()))
            if deps:
                self.partial[k] = deps
            require(k not in self.env and engine.IDENT.fullmatch(k), "定义重名或非法 " + k)
            if isinstance(v, list):
                self.env[k] = mat(v)
            else:
                self.put(k, v)
        self.in_assumption = True
        for s in doc.get("assume", []):
            size = len(self.obligations)
            for token in re.findall(r"\b[A-Za-z]\w*", s):
                for index in self.partial.get(token, ()):
                    require(
                        self.query(z.Not(self.obligations[index][2])) is None,
                        "前提引用了可能未定义的计算，请先明确其适用域",
                    )
            fact = boolean(self.parse(syntax(s)))
            require(len(self.obligations) == size, "前提含未保障的运算，请改成定义域明确的数学关系")
            todo = [fact]
            seen = set()
            while todo:
                v = todo.pop()
                if v.get_id() in seen:
                    continue
                seen.add(v.get_id())
                require(
                    not (z.is_const(v) and str(v).startswith("@aux")),
                    "前提不能间接引用区间函数或根号",
                )
                todo.extend(v.children())
            self.facts.append(fact)
            self.premises.append(fact)
        self.in_assumption = False

    def refine(self, model):
        # Enclose each atan at the candidate input by monotonicity. The
        # implications are valid globally, including for other input values.
        for x, y in self.arcs:
            center = frac(model.eval(x, model_completion=True))
            require(abs(center) < 10**8, "反正切区间过大")
            u = 10**12
            mid = F(int(center * u), u)
            lo, hi = mid - F(2, u), mid + F(2, u)
            self.premises.extend(
                [
                    z.Implies(x >= rat(lo), y >= rat(atan_bounds(lo)[0])),
                    z.Implies(x <= rat(hi), y <= rat(atan_bounds(hi)[1])),
                ]
            )

    def disprove(self, p):
        m = self.query(z.Not(p))
        if m is None or (not self.arcs and self.pi is None):
            return m
        # A spurious model of an enclosure cannot refute an exact statement.
        candidates = [[]]
        # Probe axes as well as general points. A model is only a search
        # seed. A counterexample must survive a new query over all enclosures.
        for k, x in list(self.variables.items())[:6]:
            rest = [y == 0 for j, y in self.variables.items() if j != k]
            candidates.extend([rest + [x > 0], rest + [x < 0]])
        for extra in candidates + [[]]:
            m = self.query(z.Not(p), *extra)
            if m is None:
                if not extra:
                    return None
                continue
            self.refine(m)
            fixed = [v == m.eval(v, model_completion=True) for v in self.variables.values()]
            inside = self.query(*fixed)
            if inside is not None and self.query(*fixed, p) is None:
                return inside
        raise Unsupported("有理包围区间无法判别，未得到可靠反例")

    def witness(self, m):
        return {k: str(m.eval(v, model_completion=True)) for k, v in self.variables.items()}

    def values_at(self, m, sides):
        fixed = [x == m.eval(x, model_completion=True) for x in self.variables.values()]
        result = []
        for v in sides:
            q = m.eval(v, model_completion=True)
            if not self.arcs and self.pi is None:
                result.append(str(q))
                continue
            v0 = frac(q)
            precision = 10**9
            center = F(int(v0 * precision), precision)
            lo, hi = center - F(2, precision), center + F(2, precision)
            if self.query(*fixed, z.Or(v < rat(lo), v > rat(hi))) is not None:
                return []
            result.append(f"[{float(lo):.9f}, {float(hi):.9f}]")
        return result


LABELS = {
    "endpoint": "曲线边界",
    "peak": "全区间峰值",
    "comparison": "差异诊断",
    "domain": "定义域",
    "coverage": "分支覆盖",
    "exclusion": "分支互斥",
    "relation": "数学关系",
    "assume": "前提可满足性",
    "flow": "解的存在性",
    "input": "输入",
}


def verify(doc, parents):
    checks = []
    ctx = Context()
    active = "变量及前提"

    def record(kind, why, status, message, required=True, **kwargs):
        checks.append(
            dict(
                level="L1" if kind in ("domain", "assume", "input") else "L2",
                kind=kind,
                title=LABELS[kind],
                why=why,
                required=required,
                statement=active,
                status=status,
                message=message,
                **kwargs,
            )
        )

    def check(kind, why, p, extra=None):
        if kind == "relation" and any(p.eq(fact) for fact in ctx.facts):
            record(kind, why, "UNKNOWN", "该步重述前提")
            return
        witness = ctx.disprove(p)
        if witness is None:
            record(kind, why, "VERIFIED", "不存在违反该条件的输入")
            return
        info = dict(witness=ctx.witness(witness), reason="counterexample")
        msg = "关系不成立"
        if kind == "domain":
            msg = "运算未定义，需要 " + why
            info.update(condition=why, reason="domain")
        if kind == "coverage":
            msg = "存在未被任何分支覆盖的输入"
        if kind == "exclusion":
            msg = "分支条件重叠"
            if (
                not ctx.arcs
                and ctx.pi is None
                and all(c["status"] == "VERIFIED" for c in checks if c["kind"] == "domain")
            ):
                a, b = extra
                diff = ctx.query(z.Not(p), a != b)
                if diff is not None:
                    witness = diff
                    info.update(
                        witness=ctx.witness(diff),
                        outputs=[str(diff.eval(x, model_completion=True)) for x in (a, b)],
                    )
                    msg += "，两支输出分别为 " + " 和 ".join(info["outputs"])
        if kind == "relation" and extra:
            try:
                values = ctx.values_at(witness, extra)
            except ERRORS:
                values = []
            if values:
                info["sides"] = values
                msg += "，左边 " + values[0] + "，右边 " + values[1]
        if kind == "relation" and not ctx.arcs and ctx.pi is None:
            # A zero-valued factor in a counterexample is only a hint.
            # Re-prove the entire relation and non-emptiness before suggesting it.
            if len(ctx.variables) <= 12:
                for k, x in ctx.variables.items():
                    if info["witness"][k] != "0":
                        continue
                    try:
                        if ctx.query(x != 0) is not None and ctx.query(x != 0, z.Not(p)) is None:
                            info["sufficient"] = k + " != 0"
                            msg += "。另证充分条件 " + info["sufficient"] + "，未加入前提"
                            break
                    except Unsupported:
                        pass
        record(kind, why, "FAILED", msg, **info)

    def guards():
        pending = ctx.obligations[:]
        ctx.obligations.clear()
        for kind, why, p, extra in pending:
            check(kind, why, p, extra)
        return all(c["status"] == "VERIFIED" for c in checks[-len(pending) :]) if pending else True

    try:
        validate(doc)
        for d in [*parents, doc]:
            ctx.load_model(d)
        if ctx.query() is None:
            record(
                "assume", "前提存在可行输入", "FAILED", "前提矛盾，拒绝空真", reason="inconsistent"
            )
        else:
            record("assume", "前提存在可行输入", "VERIFIED", "可行")
            active = "定义"
            if guards():
                active = "曲线边界"
                graphs = curve_proof.setup(ctx, [*parents, doc], record)
                unused = set(doc.get("curves", {}))
                for i, step in enumerate(doc["steps"], 1):
                    active = step
                    why = "第 " + str(i) + " 步"
                    try:
                        text = syntax(step)
                        n = ast.parse(text, mode="eval").body
                        if curve_proof.handles(n):
                            curve_proof.assess(ctx, text, n, graphs, record, why)
                            unused.difference_update(
                                t.args[0].id
                                for t in ast.walk(n)
                                if (
                                    curve_proof.call(t, "curvature", 1)
                                    or curve_proof.call(t, "derivative", 2)
                                )
                                and isinstance(t.args[0], ast.Name)
                            )
                        elif (
                            isinstance(n, ast.UnaryOp)
                            and isinstance(n.op, ast.Not)
                            and isinstance(n.operand, ast.Call)
                            and isinstance(n.operand.func, ast.Name)
                            and n.operand.func.id == "exists_flow"
                        ):
                            call = n.operand
                            require(
                                not call.keywords
                                and len(call.args) == 4
                                and not ctx.int_names
                                and not ctx.obligations
                                and not ctx.arcs
                                and ctx.pi is None,
                                "仅支持一元有理自治方程",
                            )
                            state, rhs, initial, allowed = [
                                ast.get_source_segment(text, x) for x in call.args
                            ]
                            old = ctx.smooth
                            ctx.parse(rhs)
                            require(ctx.smooth, "向量场必须是有理函数")
                            ctx.parse(allowed)
                            ctx.smooth = old
                            require(
                                not ctx.obligations, "请先将有理场定义在 let 中并保证全域有定义"
                            )
                            result = engine.check_flow(
                                ctx,
                                dict(state=state, rhs=rhs, initial=initial, allowed=allowed),
                                [],
                            )
                            record("flow", why, **result)
                        else:
                            require(
                                sum(1 for _ in ast.walk(n)) <= 3000 and len(text) <= 12000,
                                "步骤过长",
                            )
                            ctx.comparisons.clear()
                            predicate = boolean(ctx.visit(n, text))
                            if guards():
                                check("relation", why, predicate, ctx.comparisons.get(id(n)))
                    except ERRORS as error:
                        ctx.obligations.clear()
                        record("input", why, "UNKNOWN", str(error))
                if unused:
                    active = "曲线定义"
                    record(
                        "input",
                        "曲线未用于待证关系",
                        "UNKNOWN",
                        "未核验曲线 " + ", ".join(sorted(unused)) + " 的目标量，不能只提交数值代入",
                    )
    except ERRORS as error:
        record("input", "加载数学表达式", "UNKNOWN", str(error))
    issue = next((c for c in checks if c["status"] == "FAILED"), None)
    issue = issue or next((c for c in checks if c["status"] == "UNKNOWN"), None)
    result = dict(
        checks=checks,
        assumptions=[s for p in [*parents, doc] for s in p.get("assume", [])],
        proved=[
            c["statement"]
            for c in checks
            if c["status"] == "VERIFIED" and c["kind"] in ("relation", "peak")
        ],
    )
    if issue:
        result.update(
            {
                k: issue[k]
                for k in ("status", "reason", "message", "witness", "condition", "sufficient")
                if k in issue
            }
        )
    else:
        result.update(status="VERIFIED", message=f"{len(doc['steps'])} 步及相关运算条件全部通过")
    return result


def explain(row):
    lines = []
    for c in row.get("checks", []):
        lines.extend(["**" + c["title"] + " · " + c["status"] + "**　" + c["why"], ""])
        if c["kind"] in ("relation", "peak") or c["status"] not in ("VERIFIED", "INFO"):
            lines.extend(["~~~text", c["statement"], "~~~", ""])
        if c["status"] != "VERIFIED" or c["kind"] == "peak":
            lines.extend([c["message"], ""])
            for alt in c.get("alternatives", []):
                if alt["matches"] is None:
                    lines.extend(["- " + alt["variant"], ""])
                    continue
                lines.extend(
                    [
                        "- "
                        + alt["variant"]
                        + "　"
                        + " 至 ".join(alt["interval"])
                        + ("　符合容差" if alt["matches"] else "　超出容差"),
                        "",
                    ]
                )
            if "witness" in c:
                lines += ["反例　" + str(c["witness"]), ""]
    return lines
