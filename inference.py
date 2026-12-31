"""Cross-object obligations. Input is the parsed derivation, never a list of checks."""

import ast
import re


def discover(d):
    from autocheck import closed_interval, expr, role, shape

    a = d.defined
    title = d.doc["title"]
    names = d.symbols | d.arrays.keys()
    scalar = names - d.arrays.keys()
    vectors = {k: v for k, v in d.arrays.items() if len(shape(v)) == 1}
    matrices = {k: v for k, v in d.arrays.items() if len(shape(v)) == 2}
    assumptions = [p for doc in [*d.parents, d.base] for p in doc.get("assume", [])]

    def pick(options, pool=scalar):
        return next((n for n in options.split() if n in pool), None)

    def group(*options):
        args = [pick(o) for o in options]
        return args if all(args) else None

    def context(*keys):
        d.active = "；".join(d.origin.get(k, k) for k in keys)

    def ask(kind, why, **kw):
        d.ask(kind, why, **kw)

    for key, v in a.items():
        context(key)
        if key in matrices:
            if len(v) == len(v[0]):
                # Unless the object promises a property, a negative answer is informational.
                d.ask(
                    "symmetric",
                    "方阵与转置是否一致",
                    key in ("symmetric", "sym") or "对称矩阵" in title and "反对称" not in title,
                    A=v,
                )
                d.ask(
                    "orthogonal",
                    "方阵列向量是否构成标准正交组",
                    key in ("orthogonal", "Q_orth")
                    or "正交矩阵" in title
                    or role(key) == "R"
                    and any(k == "rotation" and s == d.active for s, k, *_ in d.guesses),
                    A=v,
                )
            direction = pick(
                "null_" + key + " null_vector nullspace gauge_direction kernel_vector", vectors
            )
            if not direction and ("零空间" in title or "不可观方向" in title):
                direction = pick("z n direction", vectors)
            if direction and (
                direction == "null_" + key
                or key in ("A", "J", "H", "W", "Omega")
                or len(matrices) == 1
            ):
                context(key, direction)
                ask("null", "检查候选不可观方向非零且被矩阵映为零", A=v, z=vectors[direction])
            if key in ("S", "H_red", "H_reduced", "reduced", "Schur", "schur"):
                inv = pick("D_inv Dinv", matrices)
                if inv and {"B", "D", "H"} <= matrices.keys():
                    ask(
                        "schur",
                        "分块系统消元结果及被消元块求逆",
                        A=v,
                        B=matrices["B"],
                        D=matrices["D"],
                        Dinv=matrices[inv],
                        H=matrices["H"],
                    )
            if key in ("J", "J_total", "J_composed", "Jac", "J_ac", "J_acomp", "C"):
                for outside, inside in [
                    ("J_outer", "J_inner"),
                    ("J_ab", "J_bc"),
                    ("outer", "inner"),
                    ("J2", "J1"),
                ]:
                    if {outside, inside} <= matrices.keys():
                        ask(
                            "chain",
                            "复合映射应按外层乘内层的顺序传播雅可比",
                            A=v,
                            outer=matrices[outside],
                            inner=matrices[inside],
                        )
                        break
        if key in vectors:
            pair = next(
                (
                    (l, r)
                    for l, r in [("a", "b"), ("u", "v"), ("p", "q"), ("left", "right")]
                    if {l, r} <= vectors.keys() - {key}
                ),
                None,
            )
            if pair and (
                key in ("cross", "cross_product", "axb", "uxv")
                or "叉积" in title
                or "叉乘" in title
            ):
                ask(
                    "cross",
                    "三维向量右手叉积各分量应一致",
                    args=vectors[pair[0]] + vectors[pair[1]] + v,
                )
            src = pick("p_in x_in before original v_in", vectors)
            if key in ("p_out", "x_out", "after", "rotated", "v_out", "p_rot"):
                src = (
                    pick(key.split("_")[0] + " p_in x_in v_in before original p x v", vectors)
                    if not src
                    else src
                )
                if src and src != key:
                    d.ask(
                        "norm",
                        "比较变换前后的欧氏模长",
                        key in ("rotated", "p_rot") or bool(re.search("旋转|等距|保长", title)),
                        z=vectors[src],
                        f=v,
                    )
            else:
                # Read the operands of a matrix-vector product even if the
                # reported result adds an erroneous scale or translation.
                rhs = d.origin[key].split("=", 1)[-1].strip()
                try:
                    nodes = list(ast.walk(expr(rhs)))
                except (SyntaxError, ValueError):
                    nodes = []
                for node in nodes:
                    if (
                        isinstance(node, ast.BinOp)
                        and isinstance(node.op, (ast.Mult, ast.MatMult))
                        and isinstance(node.left, ast.Name)
                        and node.left.id in matrices
                        and isinstance(node.right, ast.Name)
                        and node.right.id in vectors
                    ):
                        rot = any(
                            k == "rotation" and s == d.origin.get(node.left.id)
                            for s, k, *_ in d.guesses
                        )
                        d.ask(
                            "norm",
                            "检查矩阵作用是否保持向量模长",
                            rot,
                            f=v,
                            z=vectors[node.right.id],
                        )
            if key in ("parts", "counts", "buckets", "components", "subcounts"):
                total = pick("total count_total N_total n_total total_count N")
                if total:
                    ask("balance", "分项计数非负且合计等于总数", args=[total] + v)
            if key in ("times", "timeline", "timestamps", "event_times", "t_events"):
                ask("ordered", "事件序列的时间戳应非递减", args=v)
        if key in scalar:
            lo, hi = key + "_min", key + "_max"
            if lo in scalar and hi in scalar:
                ask("range", "由同名上下界检查输出范围", f=[key], lo=lo, hi=hi)
            if key.lower() in ("mse", "mean_square_error", "mean_squared_error"):
                r = pick("residuals errors r residual e", vectors)
                if r:
                    ask("mse", "残差平方和除以分量数", f=vectors[r], value=key)
            if key in ("distance", "dist", "length", "d", "norm_delta", "range_m"):
                delta = pick("delta displacement offset diff", vectors)
                if delta or {"dx", "dy"} <= scalar:
                    coords = (
                        vectors[delta] if delta else [s for s in ["dx", "dy", "dz"] if s in scalar]
                    )
                    ask("distance", "欧氏距离非负且平方为分量平方和", f=coords, value=key)
            if key.endswith("_next") and key[:-5] in scalar:
                state = key[:-5]
                bounds = closed_interval(state, assumptions)
                if bounds:
                    d.ask(
                        "invariant",
                        "根据输入区间检查递推后是否越界",
                        bool(re.search("不变|始终|保持在", title)),
                        state=[state],
                        f=[key],
                        lo=bounds[0],
                        hi=bounds[1],
                    )
                if key in ("V_next", "energy_next", "lyapunov_next"):
                    radius = pick("radius2 norm2 error2 r2 radius")
                    if not radius:
                        x = pick("x e error state")
                        if x:
                            radius = x + "**2"
                    if radius:
                        ask(
                            "lyapunov",
                            "候选能量在原点为零，在其余状态严格下降并保持非负",
                            args=[radius, state, key],
                        )
    r = pick("r_star residual_star residual_opt r_opt residuals r", vectors)
    if r and "J" in matrices and (r in a or "J" in a):
        context("J", r)
        d.ask(
            "stationary",
            "无约束最小二乘驻点需满足 Jᵀr=0，普通残差不要求驻点",
            r.endswith(("_star", "_opt")) or bool(re.search("驻点|无约束最优解", title)),
            J=matrices["J"],
            r=vectors[r],
        )
    parts = [
        k
        for k in a
        if k.startswith(("count_", "n_")) and k in scalar and k not in ("count_total", "n_total")
    ]
    total = pick("total count_total N_total n_total total_count N")
    if total and len(parts) >= 2:
        context(total, *parts)
        ask("balance", "多项计数的非负性及总和", args=[total] + parts)
    for kind, why, options in [
        (
            "dwell",
            "停留时间需达到最小驻留时长",
            [
                "t_enter t_start start",
                "t_exit t_end end",
                "min_dwell T_min dwell_min T_hold hold_min",
            ],
        ),
        (
            "freshness",
            "数据时间戳不得来自未来或超出容限",
            [
                "stamp t_stamp t_sensor t_data",
                "now t_now",
                "max_age freshness_limit age_limit T_fresh ttl",
            ],
        ),
        (
            "periodic",
            "响应上界需计入一整个轮询周期、处理耗时和抖动",
            [
                "period T_poll T_scan poll_interval",
                "work processing compute T_work",
                "jitter T_jitter",
                "deadline max_response T_max response_bound",
            ],
        ),
    ]:
        args = group(*options)
        if args and (d.derived or set(args) & a.keys()):
            context(*args)
            ask(kind, why, args=args)
    ordered = [
        pick(opt)
        for opt in (
            "t_start t_enter",
            "t_request t_send",
            "t_receive t_ack",
            "t_finish t_exit t_end",
        )
    ]
    ordered = [k for k in ordered if k]
    if len(ordered) >= 2 and any(k in a for k in ordered):
        context(*ordered)
        ask("ordered", "开始、请求、确认、结束的先后顺序", args=ordered)
    handled = set()
    for key, guard in d.guards.items():
        if key in (
            "timeout",
            "expired",
            "timed_out",
            "is_timeout",
            "guard_timeout",
            "timeout_trigger",
        ):
            limit = pick("T_timeout timeout_limit limit timeout_sec timeout T_max T")
            elapsed = pick("elapsed t_elapsed elapsed_sec waited duration")
            if limit and elapsed:
                d.active = key + " = " + guard
                d.ask(
                    "timeout",
                    "非正限值停用，正限值在达到时触发",
                    True,
                    args=[limit, elapsed],
                    trigger=guard,
                )
                handled.add(key)
        for prefix in ("requires_", "precondition_", "allow_"):
            if not key.startswith(prefix):
                continue
            suffix = key[len(prefix) :]
            transition = pick(
                "guard_" + suffix + " enter_" + suffix + " trigger_" + suffix + " " + suffix,
                d.guards,
            )
            if transition:
                d.active = transition + " = " + d.guards[transition] + "；" + key + " = " + guard
                ask(
                    "implication",
                    "检查转移条件能否保证进入该状态所需前提",
                    when=d.guards[transition],
                    must=guard,
                )
                handled.update([key, transition])
    branches = [k for k in d.guards if k not in handled or k.startswith("guard_")]
    if len(branches) >= 2:
        d.active = "、".join(branches)
        guards = [d.guards[k] for k in branches]
        required = bool(re.search("分区|互斥且完备|二分法|完整划分", title)) or all(
            k.startswith("guard_") for k in branches
        )
        d.ask("coverage", "同一输入是否至少触发一个分支", required, guards=guards)
        d.ask("exclusion", "同一输入是否可能触发多个分支", required, guards=guards)
        d.ask("partition", "分支整体是否形成互斥且完备的划分", required, guards=guards)
    elif set(branches) - handled:
        d.active = branches[0]
        d.gap("布尔定义缺少其他分支或可配对的转移前提")
