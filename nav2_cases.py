"""One-time transcription, tied to the supplied source revision. No answers or witnesses."""

import argparse
import hashlib
import re
from pathlib import Path

from mathci import dump, valid


def import_cases(model, root, archive=None):
    main = model / "NAVIGATION_SYSTEM_MATH_MODEL.md"
    branch = model / "ackermann_mppi_modeling_and_tuning.md"

    def original(path, expected):
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected.lower():
            raise ValueError(f"版本已变动，请复核转写后再导入 {path}")
        return path.read_text(encoding="utf-8-sig").splitlines()

    g = original(main, "B284DF6AD214126B8B636E22E616DD13AC91C07748E8E425100DDABA5C9C08BD")
    b = original(branch, "5360D2463CCFEFAE5C5498BBB7F54445BEBAAB0F5EA6FE6CCC014395B385A7BB")
    src = {main: g, branch: b}
    cases = []

    def case(key, title, lines, note="", file=main, **fields):
        source = {
            "file": file.resolve().as_posix(),
            "lines": lines,
            "quote": "\n".join(src[file][i - 1] for i in lines),
        }
        doc = dict(id=key, title=title, source=source, note=note, **fields)
        valid(doc)
        cases.append(doc)

    case(
        "M2.rigid",
        "刚体偏移的车体速度",
        [211, 212],
        "c、s 表示车身朝向的余弦、正弦。按位姿微分后在世界系得到 dx、dy，再投回车体。",
        vars=["v", "a", "w", "c", "s"],
        assume=["a > 0", "c*c+s*s == 1"],
        let={"dx": "v*c-a*w*s", "dy": "v*s+a*w*c", "vx": "dx*c+dy*s", "vy": "-dx*s+dy*c"},
        claims=["vx == v", "vy == a*w"],
    )
    case(
        "M2.world",
        "从车体系重建地图系速度",
        [215, 216],
        uses=["M2.rigid"],
        let={"worldX": "vx*c-vy*s", "worldY": "vx*s+vy*c"},
        claims=["worldX == dx", "worldY == dy"],
    )
    case(
        "M4.euler",
        "首阶欧拉位移的表达式",
        [349, 350, 351],
        "只检查离散化的代数表达式，不给出截断误差界。",
        uses=["M2.world"],
        vars=["dt", "x", "y", "heading"],
        assume=["dt>0"],
        let={"X": "x+worldX*dt", "Y": "y+worldY*dt", "T": "heading+w*dt"},
        claims=["X == x+(v*c-a*w*s)*dt", "Y == y+(v*s+a*w*c)*dt", "T-heading == w*dt"],
    )
    case(
        "M2.inverse",
        "反求转角公式是否在全部速度上有定义",
        [212, 222],
        "用 t 表示 tan(δ)，只检查反正切的输入。若原意已排除静止，应补写前提。",
        vars=["v", "L", "t"],
        assume=["L>0"],
        let={"w": "v*t/L"},
        claims=["L*w/v == t"],
    )
    case(
        "M2.inverseMoving",
        "限定非零速度后反求转角正切",
        [212, 222],
        "修正候选，未覆盖 arctan 的分支选择。",
        vars=["v", "L", "t"],
        assume=["L>0", "v!=0"],
        let={"w": "v*t/L"},
        claims=["L*w/v == t"],
    )
    case(
        "M2.servo",
        "跨会话滞后差唯一归因于舵机惯性",
        [256],
        unsupported="缺少同一会话下的执行器与时钟观测，当前语言不能判断此因果推断。",
    )
    case(
        "M3.radius",
        "稳态后轴半径的千分位舍入",
        [330, 331],
        vars=["r"],
        assume=["r>=0", "r*r+0.35**2==1.82**2"],
        claims=["1.7855<=r<1.7865"],
    )
    case(
        "M3.tangent",
        "路径切向速度及相对航向的微分关系",
        [212, 333],
        "人工构造。z=tan(β/2)，β 为路径切线角减车身角，独立变量为参考点弧长。C、S 分别为 cosβ、sinβ。车身单位弧长角速率 Ω=S/a。验证半角公式和链式法则。",
        vars=["z"],
        let={
            "a": "0.35",
            "R": "1.82",
            "C": "(1-z*z)/(1+z*z)",
            "S": "2*z/(1+z*z)",
            "Omega": "S/a",
            "F": "(1+z*z)*(1/R-Omega)/2",
        },
        claims=[
            "C*C+(a*Omega)**2 == 1",
            "a*Omega == S",
            "diff(C,z)*F == -S*(1/R-Omega)",
            "diff(S,z)*F == C*(1/R-Omega)",
        ],
    )
    case(
        "M3.jump",
        "只要求参考点重合时，是否不存在连续入弯解",
        [333],
        "对前向单位弧长模型搜索不变区间。若找到，切点必须跳变的必要性被推翻。未要求车身航向等同切线，未验证执行器动态。",
        uses=["M3.tangent"],
        no_flow={"state": "z", "rhs": "F", "initial": 0, "allowed": "C>0 and abs(Omega)<=C/1.60"},
    )
    n = int(re.search(r"K\s*=\s*(\d+)", g[341]).group(1))
    for key, title, prop in [
        ("M4.essEqual", "代价方差相同是否必有相同 ESS", "depends_only"),
        ("M4.essOrder", "代价方差更大是否必有更小或相等的 ESS", "nonincreasing"),
    ]:
        case(
            key,
            title,
            [342, 346, 355],
            "固定正温度，采用标准 softmax 有效样本量。按两档分布执行有限反例搜索。",
            ess_vs_variance={"size": n, "property": prop},
        )
    case(
        "M4.near",
        "4 cm 位置的法向代价斜率是否约 287.8",
        [363, 373, 374],
        "远离目标且无碰撞。只在 0<c<0.06 的可微区间取值。",
        vars=["d"],
        assume=["d==0.04"],
        let={"cost": "2*(0.35-d)+8*(0.15-d)+25*(1-d/0.06)**2", "slope": "-diff(cost,d)"},
        claims=["287.75<=slope<287.85"],
    )
    h = int(re.search(r"H\s*=\s*(\d+)", g[341]).group(1))
    w = int(re.search(r"w=(\d+)", g[367]).group(1))
    controls = [f"u{i}" for i in range(1, h + 1)]
    positions = {"p1": "v0*0.1"}
    for i in range(1, h):
        positions[f"p{i + 1}"] = f"p{i}+u{i}*0.1"
    positions["meanProgress"] = "(" + "+".join(positions) + f")/{h}"
    positions["J"] = f"{w}*(goal-meanProgress)"
    case(
        "M4.progress",
        "固定首速时逐步推进收益",
        [347, 368],
        "直线、固定前方目标且无截断。距离函数取目标在前的线性分支。只核对该分支的偏导。",
        vars=["v0", "goal", *controls],
        let=positions,
        assume=["0<v0<=0.8", *[f"0<{u}<=0.8" for u in controls], f"goal>p{h}"],
        claims=[f"-diff(J,u{i})=={w}*0.1*({h}-{i})/{h}" for i in range(1, h + 1)],
    )
    case(
        "M4.mean",
        "1.55 s 能否用于首步固定的控制增量",
        [86],
        "条件性检查。这里将时间系数理解为只同时改变控制量时的平均推进导数。若连首步也改变，见下一项。",
        file=branch,
        uses=["M4.progress"],
        let={"gainSum": "+".join(f"diff(meanProgress,{v})" for v in controls)},
        claims=["gainSum==1.55"],
    )
    case(
        "M4.meanAll",
        "含实测首速的全部速度同步变化",
        [86],
        file=branch,
        uses=["M4.progress"],
        claims=["+".join(f"diff(meanProgress,{v})" for v in ["v0", *controls]) + "==1.55"],
    )
    case(
        "M5.reverse",
        "目标在后方且距离为 0.50 m，分母必为负",
        [403, 405, 406],
        "只使用原文的几何条件，未加入额外的航向角限制。",
        vars=["x", "y"],
        let={"d2": "x*x+y*y", "den": "d2+2*0.35*x"},
        assume=["x<0", "d2==0.5**2"],
        claims=["den<0"],
    )
    case(
        "M5.condition",
        "修正候选，负分母的精确条件",
        [405, 406],
        vars=["x", "y", "a"],
        let={"d2": "x*x+y*y", "den": "d2+2*a*x"},
        assume=["a>0"],
        claims=["(den<0 and x< -d2/(2*a)) or (den>=0 and x>= -d2/(2*a))"],
    )
    if archive:
        (cpp,) = (archive / "报告").glob("09*/*/src/optimizer.cpp")
        src[cpp] = original(cpp, "954FCD0A3C3945B217BF850AE94C36BFB80FD3704BACC101C532611BBA8379B1")
        config = archive / "源码差异" / "params.yaml"
        src[config] = original(
            config, "95E85947E09BF430C43CE1F459CB88B03F559D62ADCFC50D06FF3D8632EF3B0A"
        )
        fields = [
            "min_turning_r",
            "ax_max",
            "ax_min",
            "az_max",
            "model_dt",
            "vx_max",
            "vx_min",
            "wz_max",
        ]
        values = {
            k: v.strip()
            for line in src[config]
            if ":" in line
            for k, v in [line.strip().split(":", 1)]
            if k in fields
        }
        case(
            "C.bounds",
            "归档 C 的约束参数定义",
            [5, 54, 55, 56, 73, 84, 85, 87],
            "此组为离线 C 版本，与总模型参数分开。",
            file=config,
            let=values,
            claims=[
                "min_turning_r>0",
                "model_dt>0",
                "vx_min<0<vx_max",
                "ax_min<0<ax_max",
                "az_max>0",
                "wz_max>0",
            ],
        )
        case(
            "C.rate",
            "顺序限幅能否始终保证单步角速度变化界",
            list(range(241, 257)),
            "归档 C 源码手工转为表达式。限定前一状态满足边界且前向运动、前向请求，避免把换向效应混入反例。",
            file=cpp,
            uses=["C.bounds"],
            vars=["v", "w", "requestedV", "requestedW"],
            assume=[
                "0<v<=vx_max",
                "0<requestedV<=vx_max",
                "abs(w)<=wz_max",
                "abs(w)*min_turning_r<=abs(v)",
            ],
            let={
                "turn": "az_max*model_dt",
                "nextV": "clip(clip(requestedV,v+ax_min*model_dt,v+ax_max*model_dt),vx_min,vx_max)",
                "cap": "min(wz_max,abs(nextV)/min_turning_r)",
                "nextW": "clip(clip(requestedW,w-turn,w+turn),-cap,cap)",
                "change": "abs(nextW-w)",
            },
            claims=["change<=turn"],
        )
    if (root / "drafts").exists():
        raise ValueError("已有草稿，请指定空目录，避免覆盖手工改动")
    for doc in cases:
        dump(root / "drafts" / (doc["id"] + ".json"), doc)
    print("转写命题数", len(cases))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    import_cases(args.model, args.output, args.archive)
