"""Univariate polynomial graphs with prescribed endpoint derivatives, in mathci/2."""

import ast
from fractions import Fraction as F
from math import factorial

from mathlib_v1.engine import IDENT, Unsupported, derivative, number, require, z


def display(x):
    return f"{float(x):.10g}" if x.denominator > 1 and abs(x) < 10**20 else str(x)


def validate(curves):
    require(isinstance(curves, dict) and len(curves) <= 12, "curves 应为曲线名到定义的映射")
    for k, d in curves.items():
        require(IDENT.fullmatch(k) and isinstance(d, dict), "曲线编号或对象无效")
        keys = {"arg", "interval", "degree", "start", "end"}
        require(
            keys <= d.keys() <= keys | {"expression"},
            "曲线需要 arg、interval、degree、start、end，可附 expression",
        )
        require(type(d["degree"]) is int and 1 <= d["degree"] <= 7, "次数上限须为 1 至 7")
        require(isinstance(d["arg"], str) and IDENT.fullmatch(d["arg"]), "请声明局部自变量")
        for name in ("start", "end", "interval"):
            a = d[name]
            require(
                isinstance(a, list)
                and 1 <= len(a) <= 8
                and all(isinstance(s, str) and s.strip() for s in a),
                name + " 需要表达式列表",
            )
        require(len(d["interval"]) == 2, "需要闭区间两端")
        if "expression" in d:
            require(isinstance(d["expression"], str) and d["expression"].strip(), "曲线表达式为空")


def rational(ctx, s):
    from proof import frac, syntax

    before = len(ctx.obligations)
    val = number(ctx.parse(syntax(s)))
    require(before == len(ctx.obligations), "曲线参数存在未保证的运算条件")
    return frac(val)


def interpolation(xs, ends, n):
    """Solve all endpoint constraints over the rationals, in powers of the actual argument."""
    rows = []
    for x, values in zip(xs, ends):
        for j, v in enumerate(values):
            rows.append(
                [
                    F(factorial(k), factorial(k - j)) * x ** (k - j) if k >= j else F(0)
                    for k in range(n + 1)
                ]
                + [v]
            )
    require(
        len(rows) == n + 1, f"次数上限 {n} 需要 {n + 1} 个独立边界值，目前有 {len(rows)} 个，未补零"
    )
    for j in range(n + 1):
        pivot = next((i for i in range(j, n + 1) if rows[i][j]), None)
        require(pivot is not None, "边界条件无法唯一确定曲线")
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i, row in enumerate(rows):
            if i != j and row[j]:
                rows[i] = [v - row[j] * a for v, a in zip(row, rows[j])]
    return tuple(row[-1] for row in rows)


def derive(c):
    return tuple(i * a for i, a in enumerate(c) if i) or (F(0),)


def value(c, x):
    y = 0
    for a in reversed(c):
        y = y * x + a
    return y


def expr_coeffs(ctx, arg, expr, n):
    """Compile the given expression independently of the endpoint specification."""
    from proof import frac, syntax

    text = syntax(expr)
    tree = ast.parse(text, mode="eval")
    require(len(text) <= 2400 and sum(1 for _ in ast.walk(tree)) <= 180, "多项式表达式过长")
    for node in ast.walk(tree):
        require(
            not isinstance(node, (ast.Call, ast.List, ast.Attribute)),
            "显式多项式只支持标量四则与正整数次幂",
        )
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            require(
                not any(isinstance(t, ast.Name) and t.id == arg for t in ast.walk(node.right)),
                "多项式的分母不能含局部自变量",
            )
    x = z.Real("@curve")
    ctx.env[arg] = x
    try:
        before = len(ctx.obligations)
        y = number(ctx.parse(text))
        require(before == len(ctx.obligations), "多项式分母不确定")
        coeff = []
        for j in range(n + 1):
            coeff.append(frac(z.substitute(y, (x, z.RealVal(0)))) / factorial(j))
            y = z.simplify(derivative(y, x), som=True)
        require(z.is_true(z.simplify(y == 0)), "提交多项式超过所声明的次数")
        return tuple(coeff)
    finally:
        del ctx.env[arg]


def setup(ctx, docs, record):
    graphs = {}
    for d in docs:
        for name, spec in d.get("curves", {}).items():
            arg = spec["arg"]
            require(
                name not in graphs and name not in ctx.env and arg not in ctx.env and arg != name,
                "曲线或局部自变量与现有名字冲突",
            )
            xs, start, end = [
                tuple(rational(ctx, s) for s in spec[key]) for key in ("interval", "start", "end")
            ]
            require(xs[0] < xs[1], "区间右端须大于左端")
            ends = (start, end)
            n = spec["degree"]
            if "expression" in spec:
                coeff = expr_coeffs(ctx, arg, spec["expression"], n)
            else:
                coeff = interpolation(xs, ends, n)
            graphs[name] = (xs, ends, n, coeff)
            for side, (x, values) in enumerate(zip(xs, ends)):
                ds = coeff
                for j, target in enumerate(values):
                    actual = value(ds, x)
                    label = ("起点", "终点")[side] + (
                        ("函数值", "斜率", "二阶导")[j] if j < 3 else str(j) + " 阶导"
                    )
                    match = actual == target
                    info = (
                        {}
                        if match
                        else dict(
                            witness={arg: str(x), "actual": str(actual), "expected": str(target)}
                        )
                    )
                    record(
                        "endpoint",
                        name + " " + label,
                        "VERIFIED" if match else "FAILED",
                        f"{label}实际为 {display(actual)}，边界要求 {display(target)}",
                        **info,
                    )
                    ds = derive(ds)
    return graphs


def call(n, name, count):
    return (
        isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == name
        and not n.keywords
        and len(n.args) == count
    )


def handles(node):
    return any(call(n, "peak_abs", 1) for n in ast.walk(node))


def parse_target(node, graphs):
    require(call(node, "peak_abs", 1), "期望 peak_abs")
    op = node.args[0]
    if call(op, "curvature", 1):
        order = None
    elif call(op, "derivative", 2):
        idx = op.args[1]
        require(
            isinstance(idx, ast.Constant) and type(idx.value) is int and 0 <= idx.value <= 7,
            "导数阶数限 0 至 7",
        )
        order = idx.value
    else:
        raise Unsupported("请明确峰值对应的数学量，使用 curvature(曲线) 或 derivative(曲线,阶数)")
    k = op.args[0]
    require(isinstance(k, ast.Name) and k.id in graphs, "缺少曲线及边界定义")
    return graphs[k.id], order


def bound(xs, c, order):
    """Return two exact decision procedures for the maximum of the absolute value."""
    from proof import rat

    t = z.Real("@axis")

    def poly(a):
        p = z.RealVal(0)
        for v in reversed(a):
            p = p * t + rat(v)
        return p

    if order is None:
        # The graph (t, y(t)) is regular. Its speed squared is at least one.
        first = poly(derive(c))
        bottom = 1 + first * first
        denominator = bottom * bottom * bottom
        top = poly(derive(derive(c)))
    else:
        for _ in range(order):
            c = derive(c)
        top, denominator = poly(c), z.RealVal(1)

    def reaches(limit, strict):
        if limit < 0:
            return True
        s = z.SolverFor("QF_NRA")
        s.set(timeout=1800)
        d = top * top - rat(limit * limit) * denominator
        s.add(t >= rat(xs[0]), t <= rat(xs[1]), d > 0 if strict else d >= 0)
        status = s.check()
        require(status != z.unknown, "全区间比较未判定")
        return status == z.sat

    return reaches


def bracket(reaches):
    unit = 100000
    lo, hi = 0, unit
    while reaches(F(hi, unit), True):
        lo, hi = hi, hi * 2
        require(hi < 10**15, "峰值过大")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if reaches(F(mid, unit), True):
            lo = mid
        else:
            hi = mid
    return [f"{a // unit}.{a % unit:05d}" for a in (lo, hi)]


def assess(ctx, text, node, graphs, record, why):
    def constant(n):
        return rational(ctx, ast.get_source_segment(text, n))

    if call(node, "approx", 3):
        a, b, tol = node.args
        eps = constant(tol)
        require(eps >= 0, "近似精度须非负")
    else:
        require(
            isinstance(node, ast.Compare)
            and len(node.ops) == 1
            and isinstance(node.ops[0], ast.Eq),
            "峰值命题支持等式和 approx",
        )
        a, b, eps = node.left, node.comparators[0], F(0)
    if not call(a, "peak_abs", 1):
        a, b = b, a
    (xs, ends, n, c), order = parse_target(a, graphs)
    if call(b, "peak_abs", 1):
        (xs2, _, _, c2), order2 = parse_target(b, graphs)
        left = bracket(bound(xs, c, order))
        right = bracket(bound(xs2, c2, order2))
        l0, l1 = map(F, left)
        r0, r1 = map(F, right)
        if max(l0 - r1, r0 - l1) > eps:
            status = "FAILED"
        elif max(l1 - r0, r1 - l0) <= eps or (xs, c, order) == (xs2, c2, order2):
            status = "VERIFIED"
        else:
            status = "UNKNOWN"
        record(
            "peak",
            why,
            status,
            "左侧峰值区间 "
            + str(left)
            + "，右侧峰值区间 "
            + str(right)
            + "，允许绝对误差 "
            + display(eps),
            sides=[left, right],
        )
        return
    rhs = constant(b)

    def compare(coeff, what):
        reaches = bound(xs, coeff, what)
        high = reaches(rhs + eps, True)
        low = not reaches(rhs - eps, False)
        return dict(matches=not (high or low), interval=bracket(reaches))

    main = compare(c, order)
    report = dict(
        peak=main["interval"], rhs=str(rhs), tolerance=str(eps), coefficients=list(map(str, c))
    )
    label = "几何曲率" if order is None else str(order) + " 阶导数"
    message = (
        label
        + "绝对峰值在 "
        + " 至 ".join(main["interval"])
        + " 之间，提交值 "
        + display(rhs)
        + "，允许绝对误差 "
        + display(eps)
    )
    if main["matches"]:
        record("peak", why, "VERIFIED", message, **report)
        return
    record("peak", why, "FAILED", message, reason="counterexample", **report)
    if order is not None:
        return
    # Compare alternatives only after refutation. They never change the main verdict.
    trials = []

    def trial(label, coeff, what):
        res = compare(coeff, what)
        trials.append(dict(variant=label, **res))

    try:
        trial("原曲线的二阶导", c, 2)
        if sum(map(len, ends)) == n + 1:
            for i, values in enumerate(ends):
                for j in range(1, len(values)):
                    if values[j] == 0:
                        continue
                    other = [list(part) for part in ends]
                    other[i][j] = F(0)
                    alt = interpolation(xs, other, n)
                    prefix = (
                        "仅将"
                        + ("起点", "终点")[i]
                        + ("斜率" if j == 1 else str(j) + " 阶导")
                        + "置零后的"
                    )
                    trial(prefix + "几何曲率", alt, None)
                    trial(prefix + "二阶导", alt, 2)
    except (Unsupported, z.Z3Exception):
        trials.append(dict(variant="其余对照未判定", interval=[], matches=None))
    hits = [r["variant"] for r in trials if r["matches"]]
    note = "符合容差的对照为" + "、".join(hits) if hits else "已求解的对照中没有符合容差的结果"
    record(
        "comparison",
        "对照结果仅提示可能的推导来源",
        "INFO",
        note,
        alternatives=trials,
        required=False,
    )
