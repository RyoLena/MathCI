"""Compile reusable mathematical properties into ordinary MathCI claims."""

import argparse
import re
from pathlib import Path

from mathci import Library, ancestors, dump, read, valid, write
from mathlib_v1 import engine

ROOT = Path(__file__).resolve().parent
TITLES = {
    "symmetric": "对称矩阵",
    "skew": "反对称矩阵",
    "pd": "严格正定",
    "psd": "半正定",
    "orthogonal": "正交矩阵",
    "rotation": "旋转矩阵 SO(2)/SO(3)",
    "rigid": "齐次刚体变换 SE(2)/SE(3)",
    "inverse": "矩阵互逆",
    "full_rank": "满列秩与线性可辨识性",
    "null": "给定零空间方向",
    "covariance": "线性协方差传播 FPFᵀ+Q",
    "joseph": "Joseph 协方差更新",
    "normal": "高斯牛顿矩阵 JᵀJ",
    "jacobian": "雅可比与梯度",
    "hessian": "海森矩阵",
    "convex": "海森矩阵半正定",
    "taylor": "指定点的余项阶数",
    "monotone": "非负一阶导数",
    "domain": "实数定义域",
    "range": "值域上下界",
    "nonnegative": "非负性",
    "bounded_rate": "离散变化率界",
    "invariant": "一步后仍在区间内",
    "contraction": "相对原点严格收缩",
    "injective": "参数反演唯一性",
    "unit": "单位向量或单位四元数",
    "norm": "模长守恒",
    "simplex": "归一化非负权重",
    "ess": "有效样本量公式与界",
    "twist": "平面刚体偏移速度",
    "diff_drive": "差速底盘轮速一致性",
    "ackermann": "单轨无侧滑约束",
    "curvature": "最小转弯半径约束",
    "euler": "平面刚体步首欧拉积分",
    "projection": "针孔重投影",
    "plane": "点到平面残差",
    "scale": "投影正尺度不变性",
    "gain": "标量卡尔曼增益",
    "schur": "分块消元",
    "stationary": "正规方程 Jᵀr=0",
    "brake": "匀减速与纯延迟停车距离",
    "distance": "欧氏距离平方",
    "equality": "表达式一致性",
    "lyapunov": "离散李雅普诺夫函数严格下降",
    "chain": "矩阵链式法则",
    "mse": "均方误差",
    "cross": "三维向量叉积",
    "partition": "守卫互斥且完备",
    "coverage": "守卫完备性",
    "exclusion": "守卫互斥性",
    "implication": "转移前置条件蕴含",
    "dwell": "持续时间下界",
    "freshness": "观测新鲜度",
    "periodic": "周期轮询最坏相位响应上界",
    "balance": "非负计数守恒",
    "timeout": "非正超时停用与正超时边界",
    "ordered": "事件时间有序",
}


def require(condition, why):
    if not condition:
        raise ValueError(why)


def vec(v):
    require(
        isinstance(v, list) and 1 <= len(v) <= 12 and all(type(x) in (int, str) for x in v),
        "需 1 至 12 项向量，非整数用表达式字符串",
    )
    return list(map(str, v))


def mat(a):
    require(isinstance(a, list) and 1 <= len(a) <= 12, "需要一至十二行矩阵")
    a = [vec(row) for row in a]
    require(len({len(r) for r in a}) == 1, "矩阵各行长度不同")
    return a


def trans(a):
    return list(map(list, zip(*a)))


def dot(x, y):
    require(len(x) == len(y), "向量长度不符")
    return "+".join(f"({i})*({j})" for i, j in zip(x, y))


def mul(a, b):
    return [[dot(row, col) for col in trans(b)] for row in a]


def same(a, b):
    require((len(a), len(a[0])) == (len(b), len(b[0])), "矩阵维度不符")


def add(a, b, sign="+"):
    same(a, b)
    return [[f"({i}){sign}({j})" for i, j in zip(x, y)] for x, y in zip(a, b)]


def eq(a, b):
    same(a, b)
    return [f"({i})==({j})" for x, y in zip(a, b) for i, j in zip(x, y)]


def eye(n):
    return [[str(int(i == j)) for j in range(n)] for i in range(n)]


def det(a):
    if len(a) == 1:
        return a[0][0]
    return "+".join(
        f"({(-1) ** j})*({x})*({det([r[:j] + r[j + 1 :] for r in a[1:]])})"
        for j, x in enumerate(a[0])
    )


def compile_property(spec):
    kind = spec["kind"]
    doc = dict(
        id=spec.get("id", "Check." + kind),
        title=TITLES[kind],
        vars=list(spec.get("vars", [])),
        let=dict(spec.get("let", {})),
        assume=list(spec.get("assume", [])),
        uses=list(spec.get("uses", [])),
    )
    used = {"kind", "id", "vars", "let", "assume", "uses"}

    def get(k):
        used.add(k)
        return spec[k]

    def matrix(k):
        return mat(get(k))

    def vector(k):
        return vec(get(k))

    def declare(names):
        require(all(x.startswith("propAux") for x in names), "内部名称错误")
        doc["vars"].extend(names)

    def quadratic(a, mode):
        n = len(a)
        same(a, trans(a))
        z = ["propAux" + str(i) for i in range(n)]
        declare(z)
        value = dot(z, [dot(row, z) for row in a])
        positive = f"({value})>=0"
        if mode == "pd":
            positive = f"({dot(z, z)})==0 or ({value})>0"
        return eq(a, trans(a)) + [positive]

    claims = []
    if kind in ("coverage", "exclusion", "partition"):
        guards = vector("guards")
        require(len(guards) > 1, "至少两个守卫")
        if kind != "exclusion":
            claims.append(" or ".join("(" + g + ")" for g in guards))
        if kind != "coverage":
            claims += [f"not (({x}) and ({y}))" for j, x in enumerate(guards) for y in guards[:j]]
    elif kind == "implication":
        claims = [f"not ({get('when')}) or ({get('must')})"]
    elif kind == "timeout":
        limit, elapsed = vector("args")
        trigger = get("trigger")
        truth = f"(({limit})>0 and ({elapsed})>=({limit}))"
        claims = [f"not ({trigger}) or {truth}", f"not {truth} or ({trigger})"]
    elif kind in (
        "symmetric",
        "skew",
        "pd",
        "psd",
        "orthogonal",
        "rotation",
        "rigid",
        "inverse",
        "full_rank",
        "null",
    ):
        a = matrix("A")
        n = len(a)
        if kind in ("pd", "psd"):
            claims = quadratic(a, kind)
        elif kind == "symmetric":
            claims = eq(a, trans(a))
        elif kind == "skew":
            claims = eq(a, [[f"-({x})" for x in row] for row in trans(a)])
        elif kind in ("rotation", "rigid", "orthogonal"):
            same(a, trans(a))
            if kind == "rigid":
                n -= 1
                claims = eq([a[-1]], [eye(n + 1)[-1]])
                a = [r[:-1] for r in a[:-1]]
            claims += eq(mul(trans(a), a), eye(n))
            if kind != "orthogonal":
                require(n in (2, 3), "只支持二维或三维旋转")
                claims.append(det(a) + "==1")
        elif kind == "inverse":
            b = matrix("B")
            same(a, trans(a))
            claims = eq(mul(a, b), eye(n)) + eq(mul(b, a), eye(n))
        elif kind == "full_rank":
            z = ["propAux" + str(i) for i in range(len(a[0]))]
            declare(z)
            claims = [" or ".join([f"({dot(r, z)})!=0" for r in a] + [f"({dot(z, z)})==0"])]
        else:
            z = vector("z")
            claims = [f"({dot(z, z)})>0"] + [dot(r, z) + "==0" for r in a]
    elif kind in ("normal", "stationary", "chain", "covariance", "joseph", "schur"):
        if kind == "normal":
            j = matrix("J")
            claims = eq(matrix("A"), mul(trans(j), j))
        elif kind == "chain":
            claims = eq(matrix("A"), mul(matrix("outer"), matrix("inner")))
        elif kind == "stationary":
            r = vector("r")
            claims = [dot(col, r) + "==0" for col in trans(matrix("J"))]
        elif kind == "schur":
            b, d, inv = matrix("B"), matrix("D"), matrix("Dinv")
            same(d, trans(d))
            claims = eq(mul(d, inv), eye(len(d))) + eq(
                matrix("A"), add(matrix("H"), mul(mul(b, inv), trans(b)), "-")
            )
        else:
            p = matrix("P")
            same(p, trans(p))
            if kind == "covariance":
                f, q = matrix("F"), matrix("Q")
            else:
                k, h, r = matrix("K"), matrix("H"), matrix("R")
                f = add(eye(len(p)), mul(k, h), "-")
                q = mul(mul(k, r), trans(k))
            claims = eq(matrix("A"), add(mul(mul(f, p), trans(f)), q))
    elif kind in ("jacobian", "hessian", "convex", "monotone", "taylor"):
        x = vector("wrt")
        f = vector("f")
        j = [[f"diff(({y}),{v})" for v in x] for y in f]
        if kind == "jacobian":
            claims = eq(matrix("A"), j)
        elif kind == "monotone":
            claims = [u + ">=0" for row in j for u in row]
        elif kind == "taylor":
            order = get("order")
            require(
                len(x) == len(f) == 1 and type(order) is int and 1 <= order <= 6,
                "只检查一元 1 至 6 阶有理余项",
            )
            doc["assume"].append(f"{x[0]}==({get('at')})")
            residual = f[0]
            for _ in range(order):
                claims.append(f"({residual})==0")
                residual = f"diff(({residual}),{x[0]})"
        else:
            require(len(f) == 1, "需要标量目标")
            h = [[f"diff({u},{v})" for v in x] for u in j[0]]
            claims = eq(matrix("A"), h) if kind == "hessian" else quadratic(h, "psd")
    elif kind == "injective":
        # Duplicate independent unknowns and all their constraints. Shared
        # parameters remain fixed. No guessed perturbation direction is needed.
        params = vector("params")
        observations = vector("f")
        require(
            not doc["uses"] and not doc["let"] and set(params) <= set(doc["vars"]),
            "唯一性检查要求在 f 中直接给出观测，params 必须为独立变量",
        )
        ren = {p: "propAux" + str(i) for i, p in enumerate(params)}
        declare(list(ren.values()))

        def other(s):
            return re.sub(r"\b[A-Za-z][A-Za-z0-9_]*\b", lambda m: ren.get(m[0], m[0]), s)

        doc["assume"] += list(map(other, doc["assume"]))
        claims = [
            " or ".join(
                [f"({f})!=({other(f)})" for f in observations]
                + ["(" + " and ".join(f"{k}=={v}" for k, v in ren.items()) + ")"]
            )
        ]
    elif kind == "scale":
        params = vector("params")
        require(
            not doc["let"] and not doc["uses"] and set(params) <= set(doc["vars"]),
            "尺度检查需直接给出表达式",
        )
        declare(["propAuxScale"])
        doc["assume"].append("propAuxScale>0")
        for f in vector("f"):
            expanded = re.sub(
                r"\b[A-Za-z][A-Za-z0-9_]*\b",
                lambda m: "(propAuxScale*" + m[0] + ")" if m[0] in params else m[0],
                f,
            )
            claims.append(f"({expanded})==({f})")
    elif kind in (
        "domain",
        "nonnegative",
        "range",
        "invariant",
        "simplex",
        "ess",
        "unit",
        "norm",
        "distance",
        "mse",
        "equality",
    ):
        f = vector("f")
        if kind == "domain":
            claims = [f"({x})==({x})" for x in f]
        elif kind == "nonnegative":
            claims = [f"({x})>=0" for x in f]
        elif kind in ("range", "invariant"):
            lo, hi = get("lo"), get("hi")
            if kind == "invariant":
                state = vector("state")
                require(len(f) == len(state), "状态维数不符")
                doc["assume"] += [f"({lo})<=({x})<=({hi})" for x in state]
            claims = [f"({lo})<=({x})<=({hi})" for x in f]
        elif kind in ("simplex", "ess"):
            claims = [f"({x})>=0" for x in f] + ["+".join("(" + x + ")" for x in f) + "==1"]
            if kind == "ess":
                ess = get("value")
                claims += [f"({ess})*({dot(f, f)})==1", f"1<=({ess})<={len(f)}"]
        elif kind == "unit":
            claims = [dot(f, f) + "==1"]
        elif kind == "norm":
            z = vector("z")
            claims = [dot(f, f) + "==" + dot(z, z)]
        elif kind == "equality":
            claims = eq([f], [vector("z")])
        else:
            val = get("value")
            if kind == "distance":
                claims = [f"({val})>=0", f"({val})**2==" + dot(f, f)]
            else:
                claims = [f"({val})*{len(f)}==" + dot(f, f)]
    else:
        # Fixed interfaces are deliberately explicit about frames and sign.
        args = ["(" + s + ")" for s in vector("args")]
        if kind == "dwell":
            start, end, duration = args
            claims = [duration + ">=0", f"{end}-{start}>={duration}"]
        elif kind == "freshness":
            stamp, now, budget = args
            claims = [budget + ">=0", f"0<={now}-{stamp}<={budget}"]
        elif kind == "periodic":
            period, work, jitter, deadline = args
            claims = [
                period + ">0",
                work + ">=0",
                jitter + ">=0",
                f"{period}+{work}+{jitter}<={deadline}",
            ]
        elif kind == "balance":
            total, *parts = args
            require(parts, "至少一个分项")
            claims = [a + ">=0" for a in args] + [total + "==" + "+".join(parts)]
        elif kind == "ordered":
            require(len(args) >= 2, "至少两个时刻")
            claims = [a + "<=" + b for a, b in zip(args, args[1:])]
        elif kind == "bounded_rate":
            before, after, rate, dt = args
            claims = [dt + ">0", rate + ">=0", f"abs({after}-{before})<={rate}*{dt}"]
        elif kind == "contraction":
            before, after = args
            claims = [f"{before}!=0 or {after}==0", f"{before}==0 or abs({after})<abs({before})"]
        elif kind == "lyapunov":
            radius, before, after = args
            claims = [
                radius + ">=0",
                f"{radius}!=0 or ({before}==0 and {after}==0)",
                f"{radius}==0 or (0<={after} and {after}<{before})",
            ]
        elif kind == "twist":
            vx, vy, a, b, w, x, y = args
            claims = [f"{x}=={vx}-{b}*{w}", f"{y}=={vy}+{a}*{w}"]
        elif kind == "diff_drive":
            l, r, b, v, w = args
            claims = [b + ">0", f"2*{v}=={l}+{r}", f"{b}*{w}=={r}-{l}"]
        elif kind == "ackermann":
            v, w, L, t = args
            claims = [L + ">0", f"{L}*{w}=={v}*{t}"]
        elif kind == "curvature":
            v, w, R = args
            claims = [R + ">0", f"{R}*abs({w})<=abs({v})"]
        elif kind == "euler":
            v, w, a, c, s, dt, x, y, ang = args
            claims = [
                dt + ">0",
                f"{c}**2+{s}**2==1",
                f"{x}==({v}*{c}-{a}*{w}*{s})*{dt}",
                f"{y}==({v}*{s}+{a}*{w}*{c})*{dt}",
                f"{ang}=={w}*{dt}",
            ]
        elif kind == "projection":
            x, y, z, fx, fy, cx, cy, u, v = args
            claims = [
                z + ">0",
                fx + ">0",
                fy + ">0",
                f"({u}-{cx})*{z}=={fx}*{x}",
                f"({v}-{cy})*{z}=={fy}*{y}",
            ]
        elif kind == "plane":
            x, y, z, nx, ny, nz, r = args
            claims = [f"{nx}**2+{ny}**2+{nz}**2==1", f"{r}=={x}*{nx}+{y}*{ny}+{z}*{nz}"]
        elif kind == "gain":
            p, h, r, k = args
            claims = [p + ">=0", r + ">0", f"{k}*({h}*{h}*{p}+{r})=={p}*{h}"]
        elif kind == "brake":
            v, t, a, d = args
            claims = [v + ">=0", t + ">=0", a + ">0", f"2*{a}*({d}-{v}*{t})>={v}**2"]
        elif kind == "cross":
            require(len(args) == 9, "叉积需三个三维向量")
            a, b, c = args[:3], args[3:6], args[6:]
            claims = [
                f"{c[i]}=={a[j]}*{b[k]}-{a[k]}*{b[j]}"
                for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1))
            ]
        else:
            raise ValueError("未知类型")
    require(not (set(spec) - used), "未知字段 " + str(sorted(set(spec) - used)))
    require(all("propAux" not in str(v) for v in spec.values()), "propAux 是保留前缀")
    doc["claims"] = claims
    valid(doc)
    return doc


def evaluate(spec, chains):
    try:
        doc = compile_property(spec)
        parents = {}
        for key in doc["uses"]:
            require(key in chains, "未发布或过期 " + key)
            for parent in chains[key]:
                require("format" not in parent, "新版上游请使用 mathci/2 验证")
                parents[parent["id"]] = parent
        # A supplied premise is a prerequisite, not an independent result.
        # Record exact duplicates separately so they cannot mask a later failure.
        prereqs = []
        ctx = engine.Context()
        for p in [*parents.values(), doc]:
            ctx.load(p)
        for claim in doc["claims"]:
            parsed = ctx.parse(claim)
            if any(parsed.eq(p) for p in ctx.premises):
                prereqs.append(claim)
        test = dict(doc, claims=[c for c in doc["claims"] if c not in prereqs])
        result = engine.verify(test, list(parents.values()))
        if prereqs:
            result["given"] = prereqs
            if not test["claims"] and result["status"] == "UNKNOWN":
                result["message"] = "待验证内容全部来自前提"
        return dict(model=doc, proof=result)
    except (
        KeyError,
        ValueError,
        TypeError,
        IndexError,
        SyntaxError,
        RecursionError,
        engine.z.Z3Exception,
    ) as exc:
        return dict(proof=dict(status="UNKNOWN", message="无法生成命题 " + str(exc)))


def published():
    lib = Library(ROOT / "library")
    rows, graph = lib.plan()
    active = {
        k
        for k, r in rows.items()
        if r["status"] == "VERIFIED" and lib.active.get(k) == r["version"]
    }
    chains = {}
    for k in active:
        deps = ancestors(graph, [k])
        if deps <= active:
            chains[k] = [
                row.get("bindings", row["doc"]) for key, row in rows.items() if key in deps
            ]
    return chains, {
        k: dict(version=rows[k]["version"], fingerprint=rows[k]["fingerprint"])
        for k in sorted(chains)
    }


def run(source, out):
    specs = read(source)
    if isinstance(specs, dict):
        specs = [specs]
    require(
        isinstance(specs, list) and specs and all(isinstance(s, dict) for s in specs),
        "请输入 JSON 对象或非空列表",
    )
    require(not out.exists(), "请指定新的输出目录")
    chains, versions = published()
    rows = []
    for spec in specs:
        r = evaluate(spec, chains)
        parents = {p["id"] for k in r.get("model", {}).get("uses", []) for p in chains.get(k, [])}
        rows.append(dict(spec=spec, parents={k: versions[k] for k in sorted(parents)}, **r))
    dump(out / "proofs.json", rows)
    lines = [
        "# 数学性质验证",
        "",
        "[输入、依赖和证明记录](proofs.json)",
        "",
        "| 编号 | 性质 | 结果 |",
        "|---|---|---|",
    ]
    for i, r in enumerate(rows, 1):
        s = r["spec"]
        lines.append(
            f"| {s.get('id', i)} | {TITLES.get(s.get('kind'), '未知')} | {r['proof']['status']} |"
        )
    for i, r in enumerate(rows, 1):
        p = r["proof"]
        lines += [
            "",
            f"## {r['spec'].get('id', i)}",
            p["message"],
            "",
            "~~~text",
            str(r.get("model", {}).get("claims", "")),
            str(p.get("claim", "")),
            str(p.get("witness", "")),
            "~~~",
        ]
    write(out / "report.md", "\n".join(lines) + "\n")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    results = run(args.file, args.output)
    for r in results:
        print(r["spec"].get("id", r["spec"].get("kind")), r["proof"]["status"])
    raise SystemExit(int(any(r["proof"]["status"] != "VERIFIED" for r in results)))
