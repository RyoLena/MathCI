"""Conditional probes for statements about rotations. Assumptions travel with each result."""

import re

from mathlib_v1 import engine


def linear_norm():
    # End points (u,a), (v,b) share a squared norm. Test an interior point
    # with a positive inner product above 1 (non-unit case).
    coords = [("u", "v"), ("a1", "b1"), ("a2", "b2"), ("a3", "b3")]
    return dict(
        uses=["SO3.quaternion"],
        vars=["t"],
        let={
            "end2": "v*v+bb",
            "dot": "u*v+ab",
            "blend2": "+".join(f"((1-t)*{x}+t*{y})**2" for x, y in coords),
            "gap2": "+".join(f"({x}-{y})**2" for x, y in coords),
        },
        assume=[
            "norm2==end2",
            "dot>1",
            "norm2<1.02",
            "t==0.5",
            "u==v",
            "a1==-b1",
            "a2==0",
            "b2==0",
            "a3==0",
            "b3==0",
        ],
        claims=["blend2==(1-t)*norm2+t*end2-t*(1-t)*gap2", "blend2==norm2"],
    )


def growth():
    # General Rodrigues coefficients. If a is axial, off-diagonal symmetric
    # terms vanish for every coefficient. Probe the quadratic form on e1.
    off = ["a1*(a2*b2+a3*b3)", "a2*(a1*b1+a3*b3)", "a3*(a1*b1+a2*b2)"]
    values = {
        f"p{i}": f"b{i}+A*{c}+B*{f}" for i, (c, f) in enumerate(zip(("cx", "cy", "cz"), off), 1)
    }
    values["gain"] = "p1*p1+p2*p2+p3*p3-bb"
    return dict(
        uses=["SO3.cross"],
        vars=["A", "B"],
        let=values,
        assume=["0<aa<0.0000000001", "b1==1", "b2==0", "b3==0", "A==1", "B==0.5"],
        claims=["gain>0"],
    )


def diagonal_growth():
    # A diagonal quadratic form is positive definite iff all diagonal entries
    # are positive. The zero rotation is already excluded.
    return dict(
        uses=["SO3.cross"],
        assume=["0<aa<0.0000000001"],
        let={f"g{i}": f"aa-a{i}**2" for i in range(1, 4)},
        claims=["g1>0 and g2>0 and g3>0"],
    )


def remainder(order):
    # Sweep the mixed direction (t,t,0). Constant leading coefficients
    # suffice through degree three for the off-diagonal Gram entry below.
    axis = ["t", "t", "0"]
    matrix = {}
    for i in range(3):
        for j in range(3):
            k = 3 - i - j
            sign = "-" if (j - i) % 3 == 1 else "+"
            matrix[f"e{i}{j}"] = "1" if i == j else f"({sign}{axis[k]})+{axis[i]}*{axis[j]}/2"
    matrix["mix"] = "+".join(f"e{i}0*e{i}2" for i in range(3))
    claims = ["mix==0"]
    for j in range(1, order):
        prev = "mix" if j == 1 else f"d{j - 1}"
        matrix[f"d{j}"] = f"diff({prev},t)"
        claims.append(f"d{j}==0")
    return dict(vars=["t"], let=matrix, assume=["t==0"], claims=claims)


def probes(text, catalog):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        around = "\n".join(lines[max(0, i - 5) : i + 5])
        # Only the supplied mathematical model is screened, never a binary implementation.
        specs = []
        if (
            re.search("线性插值|线性混合", line)
            and re.search("保持|不变|守恒", line)
            and re.search("模平方|模长|范数", line)
            and re.search("四元数|slerp", around, re.I)
        ):
            specs.append(
                (
                    "等模四元数的线性插值保持模长",
                    linear_norm(),
                    "等模非单位端点，共同实部，一个虚部分量互为相反数，其余为零。内积大于 1，模平方低于 1.02，线性取中点，无后续归一化。",
                )
            )
        rotation = re.search(r"SO\(?3|增量矩阵|旋转增量|Rodrigues", around, re.I)
        degenerate = re.search(r"B_\{?(?:\\text\{)?off|二阶非对角", around)
        condensed = re.sub(r"\\(?:boldsymbol|mathbf|operatorname)|[{}\s]", "", line)
        diag = re.search(r"diag\(\\\|(\\[A-Za-z]+|[a-zA-Z])\\\|\^2-\1_i\^2\)", condensed)
        if diag and re.search("严格正定|正定膨胀", line):
            specs.append(
                (
                    "对角二次型的严格正定性",
                    diagonal_growth(),
                    "对角元素为向量模平方减去本分量平方，输入为任意充分小的非零三维向量。",
                )
            )
        elif rotation and degenerate and re.search("严格正定|正定膨胀", line):
            specs.append(
                (
                    "旋转增量的长度严格增加",
                    growth(),
                    "对角元置 1，保留反对称项及二阶非对角项。用第一坐标轴作检验向量。",
                )
            )
        order = re.search(r"O\s*\(\s*(?:\\phi|φ)\s*\^\{?([34])", line)
        if rotation and degenerate and order and "diag" in line and "top" in line:
            specs.append(
                (
                    "旋转增量 Gram 矩阵的非对角余项阶数",
                    remainder(int(order[1])),
                    "沿 (t,t,0) 检查第 1、3 列内积在零点的各阶导数。斜对称及二阶系数取 1 和 1/2，检查连续展开，不模拟逐位舍入。",
                )
            )
        for title, doc, note in specs:
            parents = []
            for k in doc.get("uses", []):
                if k not in catalog.chains:
                    break
                parents.extend(catalog.chains[k])
            else:
                result = engine.verify(doc, parents)
                yield dict(
                    line=i + 1,
                    fragment=line,
                    kind="probe",
                    title=title,
                    note=note,
                    status="MODEL_REVIEW" if result["status"] == "FAILED" else "UNRESOLVED",
                    model=doc,
                    proof=result,
                )
