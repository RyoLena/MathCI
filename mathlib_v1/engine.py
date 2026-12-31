"""Exact arithmetic for a deliberately small, non-executable expression language."""

import ast
import operator
import re
from fractions import Fraction

import z3 as z

IDENT = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")


class Unsupported(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise Unsupported(reason)


def number(expr):
    require(z.is_arith(expr), "需要实数表达式")
    return expr


def boolean(expr):
    require(z.is_bool(expr), "需要比较式")
    return expr


def derivative(expr, var):
    """Differentiate the rational fragment only. Guard conditions are checked separately."""
    cache = {}

    def visit(e):
        if e.get_id() in cache:
            return cache[e.get_id()]
        args = e.children()
        kind = e.decl().kind()
        if z.is_const(e):
            result = z.RealVal(int(e.eq(var)))
        elif kind == z.Z3_OP_UMINUS:
            result = -visit(args[0])
        elif kind == z.Z3_OP_ADD:
            result = sum(map(visit, args))
        elif kind == z.Z3_OP_SUB:
            result = visit(args[0]) - visit(args[1])
        elif kind == z.Z3_OP_MUL:
            value, result = z.RealVal(1), z.RealVal(0)
            for a in args:
                result, value = result * a + value * visit(a), value * a
        elif kind == z.Z3_OP_DIV:
            a, b = args
            result = (visit(a) * b - a * visit(b)) / (b * b)
        else:
            raise Unsupported("diff 只接受有理函数，分段点需要另行分析")
        cache[e.get_id()] = result
        return result

    return visit(expr)


class Context:
    def __init__(self):
        self.env = {}
        self.variables = {}
        self.premises = []
        self.guards = []
        self.smooth = True

    def put(self, key, expr=None):
        require(
            isinstance(key, str) and IDENT.fullmatch(key) and key not in self.env,
            f"变量未命名或重名 {key}",
        )
        if expr is None:
            expr = self.variables[key] = z.Real(key)
        self.env[key] = number(expr)

    def parse(self, text):
        require(isinstance(text, str) and len(text) <= 12000, "表达式必须为短字符串")
        tree = ast.parse(text, mode="eval")
        require(sum(1 for _ in ast.walk(tree)) <= 3000, "表达式过长")
        return self.visit(tree.body, text)

    def visit(self, n, text):
        def rec(a):
            return self.visit(a, text)

        if isinstance(n, ast.Name):
            require(n.id in self.env, f"未声明变量 {n.id}")
            return self.env[n.id]
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            token = ast.get_source_segment(text, n)
            require(re.fullmatch(r"\d*\.?\d+|\d+\.", token), "请用十进制或分数")
            q = Fraction(token)
            return z.RealVal(f"{q.numerator}/{q.denominator}")
        if isinstance(n, ast.UnaryOp):
            arg = rec(n.operand)
            if isinstance(n.op, ast.Not):
                return z.Not(boolean(arg))
            if isinstance(n.op, ast.USub):
                return -number(arg)
            if isinstance(n.op, ast.UAdd):
                return number(arg)
        if isinstance(n, ast.BinOp):
            a, b = number(rec(n.left)), number(rec(n.right))
            if isinstance(n.op, ast.Div):
                self.guards.append((ast.get_source_segment(text, n.right), b != 0))
                return a / b
            if isinstance(n.op, ast.Pow):
                require(
                    isinstance(n.right, ast.Constant)
                    and type(n.right.value) is int
                    and 1 <= n.right.value <= 16,
                    "只支持 1 到 16 的整数幂",
                )
                result = a
                for _ in range(n.right.value - 1):
                    result = result * a
                return result
            for kind, op in [
                (ast.Add, operator.add),
                (ast.Sub, operator.sub),
                (ast.Mult, operator.mul),
            ]:
                if isinstance(n.op, kind):
                    return op(a, b)
        if isinstance(n, ast.Compare):
            ops = {
                ast.Eq: operator.eq,
                ast.NotEq: operator.ne,
                ast.Lt: operator.lt,
                ast.LtE: operator.le,
                ast.Gt: operator.gt,
                ast.GtE: operator.ge,
            }
            a = number(rec(n.left))
            terms = []
            for op, right in zip(n.ops, n.comparators):
                require(type(op) in ops, "不支持的比较符")
                b = number(rec(right))
                terms.append(ops[type(op)](a, b))
                a = b
            return z.And(*terms)
        if isinstance(n, ast.BoolOp):
            op = z.And if isinstance(n.op, ast.And) else z.Or
            return op(*[boolean(rec(v)) for v in n.values])
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
            fn = n.func.id
            args = [number(rec(a)) for a in n.args]
            if fn == "diff" and len(args) == 2:
                require(
                    isinstance(n.args[1], ast.Name) and n.args[1].id in self.variables,
                    "diff 第二项应是独立变量",
                )
                return derivative(*args)
            self.smooth = False
            if fn == "abs" and len(args) == 1:
                return z.If(args[0] >= 0, args[0], -args[0])
            if fn in ("min", "max") and len(args) == 2:
                a, b = args
                return z.If(a < b if fn == "min" else a > b, a, b)
            if fn == "clip" and len(args) == 3:
                a, lo, hi = args
                self.guards.append(("clip 下界不得大于上界", lo <= hi))
                return z.If(a < lo, lo, z.If(a > hi, hi, a))
        raise Unsupported("暂不支持 " + ast.get_source_segment(text, n)[:90])

    def load(self, doc):
        for v in doc.get("vars", []):
            self.put(v)
        for k, v in doc.get("let", {}).items():
            self.put(k, self.parse(v))
        for expr in doc.get("assume", []):
            start = len(self.guards)
            self.premises.append(boolean(self.parse(expr)))
            require(len(self.guards) == start, "假设中请直接声明分母条件，避免未定义的除法")

    def query(self, *conditions):
        solver = z.SolverFor("QF_NRA")
        solver.set(timeout=3500)
        solver.add(*self.premises, *conditions)
        status = solver.check()
        if status == z.unknown:
            raise Unsupported("求解器未判定 " + solver.reason_unknown())
        return solver.model() if status == z.sat else None

    def values(self, model):
        return {k: str(model.eval(v, model_completion=True)) for k, v in self.env.items()}

    def domain_error(self):
        for expr, guard in self.guards:
            test = z.simplify(guard)
            if z.is_true(test):
                continue
            witness = self.query(z.Not(guard))
            if witness is not None:
                return result(
                    "FAILED",
                    "定义域不完整或限幅区间无效：" + expr,
                    witness=self.values(witness),
                    reason="domain",
                )
        return None


def result(status, message, **details):
    return dict(status=status, message=message, **details)


def check_logic(doc, parents):
    ctx = Context()
    for p in parents + [doc]:
        ctx.load(p)
    if ctx.query() is None:
        return result("FAILED", "前提相互矛盾，无可行输入，拒绝空真", reason="inconsistent")
    bad = ctx.domain_error()
    if bad:
        return bad
    steps = []
    for expr in doc.get("claims", []):
        claim = boolean(ctx.parse(expr))
        bad = ctx.domain_error()
        if bad:
            return dict(bad, claim=expr, proved=steps)
        simple = z.simplify(claim)
        if not z.is_true(simple) and any(claim.eq(p) for p in ctx.premises):
            return result("UNKNOWN", "结论直接重复前提，未得到独立推导", claim=expr)
        model = ctx.query(z.Not(claim))
        if model is not None:
            return result(
                "FAILED",
                "存在满足前提且使结论为假的输入",
                claim=expr,
                witness=ctx.values(model),
                proved=steps,
                reason="counterexample",
            )
        steps.append(expr)
    if "no_flow" in doc:
        return check_flow(ctx, doc["no_flow"], steps)
    require(steps, "缺少待证明的结论")
    return result(
        "VERIFIED",
        f"{len(steps)} 条结论的否定均不可满足",
        proved=steps,
        assumptions=[s for p in parents + [doc] for s in p.get("assume", [])],
    )


def check_flow(ctx, spec, steps):
    """Disprove nonexistence for autonomous scalar rational ODEs via an invariant interval."""
    require(set(spec) == {"state", "rhs", "initial", "allowed"}, "no_flow 字段不正确")
    require(
        list(ctx.variables) == [spec["state"]] and not ctx.premises,
        "仅支持无额外前提的单变量常微分方程",
    )
    x = ctx.variables[spec["state"]]
    rhs = number(ctx.parse(spec["rhs"]))
    require(ctx.smooth, "向量场必须是有理函数")
    initial = z.RealVal(str(Fraction(str(spec["initial"]))))
    allowed = boolean(ctx.parse(spec["allowed"]))
    guards = [g for _, g in ctx.guards]
    # Coarse doubling can jump past a narrow allowed interval. Subdivide each
    # octave, trying inward-pointing endpoints without relaxing the domain.
    for i in range(-8, 6):
        for j in (*range(8, 16), *range(-8, -16, -1)):
            sign = 1 if j > 0 else -1
            end = z.simplify(initial + z.RealVal(j * 2 ** max(i, 0)) / (8 * 2 ** max(-i, 0)))
            lo, hi = (initial, end) if sign > 0 else (end, initial)
            invalid = z.Or(
                z.Not(z.And(allowed, *guards)), z.And(x == lo, rhs < 0), z.And(x == hi, rhs > 0)
            )
            if ctx.query(x >= lo, x <= hi, invalid) is None:
                slopes = [str(z.simplify(z.substitute(rhs, (x, b)))) for b in (lo, hi)]
                return result(
                    "FAILED",
                    "找到了闭合不变区间。向量场光滑且边界向内，存在连续前向解",
                    proved=steps,
                    reason="invariant_interval",
                    witness={
                        "interval": [str(lo), str(hi)],
                        "endpoint_rates": slopes,
                        "initial": str(initial),
                        "field": spec["rhs"],
                    },
                )
    return result("UNKNOWN", "有限搜索未找到不变区间，不能证明无解")


def distribution(spec):
    """Two-level probes in units lambda*ln(2), using exact rational weights."""
    require(
        set(spec) == {"size", "property"} and spec["property"] in ("nonincreasing", "depends_only"),
        "不支持的分布性质",
    )
    n = spec["size"]
    require(type(n) is int and 2 <= n <= 5000, "样本数应为 2 到 5000")
    points = []
    for gap in range(1, 9):
        q = Fraction(1, 2**gap)
        for m in range(1, n):
            var = Fraction(m * (n - m) * gap**2, n * n)
            ess = (m + (n - m) * q) ** 2 / (m + (n - m) * q * q)
            points.append((var, ess, m, gap))

    def dump(p):
        var, ess, m, gap = p
        return dict(
            low=m,
            high=n - m,
            high_in_lambda_ln2=gap,
            variance_in_unit_squared=str(var),
            ess=str(ess),
            approx=round(float(ess), 7),
        )

    # Compare each variance class against its own or all earlier minima.
    from itertools import groupby

    minimum = None
    best = None
    for _, g in groupby(sorted(points), key=lambda p: p[0]):
        values = list(g)
        lower = values[0] if spec["property"] == "depends_only" else minimum
        upper = values[-1]
        if lower and upper[1] > lower[1]:
            candidate = (upper[1] - lower[1], lower, upper)
            if best is None or candidate > best:
                best = candidate
        if minimum is None or values[0][1] < minimum[1]:
            minimum = values[0]
    if best:
        return result(
            "FAILED",
            "整数代价档位以 λ ln(2) 为单位，精确分数反例",
            reason="counterexample",
            witness=[dump(x) for x in best[1:]],
            probes=len(points),
        )
    return result("UNKNOWN", "探测范围内未找到反例，不能据此证明", probes=len(points))


def verify(doc, parents):
    try:
        if "unsupported" in doc:
            return result("UNKNOWN", doc["unsupported"])
        if "ess_vs_variance" in doc:
            require(not parents, "分布探测需独立提交")
            return distribution(doc["ess_vs_variance"])
        return check_logic(doc, parents)
    except (ValueError, TypeError, KeyError, RecursionError, SyntaxError, z.Z3Exception) as e:
        return result("UNKNOWN", str(e))
