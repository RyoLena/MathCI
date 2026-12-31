"""Reproducible transcription of the supplied claims. No controller code is executed."""

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mathci import Library, dump, read, valid

here = Path(__file__).resolve().parent
docs = []


def model(key, title, steps, variables="", premises=(), defs=None, note=""):
    d = dict(
        format="mathci/2",
        id=key,
        title=title,
        vars=variables.split(),
        assume=list(premises),
        let=defs or {},
        steps=steps,
        note=note,
    )
    valid(d)
    docs.append(d)
    return d


def build():
    docs.clear()
    model(
        "A.distance",
        "同一静止障碍、同一纵向坐标的距离账",
        ["3.5-0.8=2.2", "3.5-0.8=2.7", "3.5-0.8-2.2=0.5", "0.80*0.3=0.24"],
        note="最后一项仅按恒速 0.80 m/s 计算。若前缘、投影或目标改变，原距离账不能直接套用。",
    )
    model(
        "A.ramp",
        "过渡段下限的精确触发条件",
        [
            "implies(r>0.85, (h>0.85 or s<=1.40) and (s>1.40 or h=0.85))",
            "implies(r<=0.85,h=0.85)",
            "implies(s=1.60,0.85<=h<=1.05)",
            "implies(s=2.20 and r>=1.65,h=1.65)",
            "implies(s=3.5 and r>=2.95,h=2.95)",
        ],
        "s r",
        ["s>=0", "r>=0"],
        {"h": "max(0.85,min(s-0.55,r))"},
        "s 是障碍物前缘距离，r 是 req_ramp。",
    )
    model(
        "A.lock",
        "小于 2 m 就一定取到下限吗",
        ["h=0.85", "implies(s=1.8 and r=2,h=1.25)"],
        "s r",
        ["0<=s<2", "r>0.85"],
        {"h": "max(0.85,min(s-0.55,r))"},
    )
    model(
        "A.angle",
        "初始斜率及剩余横移量",
        [
            "atan(-0.212556562)<-12*pi()/180",
            "-12*pi()/180<atan(-0.212556561)",
            "-0.65-(-0.05)=-0.60",
            "approx(5.774*0.60,3.46,0.005)",
        ],
    )
    model(
        "A.standard",
        "零端点斜率五次基函数的二阶导峰值",
        [
            "diff(diff(f,u),u)=60*u*(1-u)*(1-2*u)",
            "q^2<=100/3",
            "(60*t*(1-t)*(1-2*t))^2=100/3",
            "approx(sqrt(100/3),5.774,0.0005)",
        ],
        "u",
        ["0<=u<=1"],
        {"f": "10*u^3-15*u^4+6*u^5", "q": "diff(diff(f,u),u)", "t": "(3-sqrt(3))/6"},
    )
    f = "10*u^3-15*u^4+6*u^5"
    g = "u-6*u^3+8*u^4-3*u^5"
    base = {
        "f": f,
        "g": g,
        "y": "D*f+L*m*g",
        "p": "diff(y,u)/L",
        "q": "diff(p,u)/L",
        "K2": "q^2/(1+p^2)^3",
    }
    model(
        "A.boundary",
        "五次插值的六个边界条件及几何曲率",
        ["implies(u=0,y=0 and p=m and q=0)", "implies(u=1,y=D and p=0 and q=0)", "K2<=q^2"],
        "u L D m",
        ["L>0", "0<=u<=1"],
        base,
        "假设局部参考线笔直，横移终点斜率和首尾二阶导为零，u=s/L。",
    )
    model(
        "A.robust",
        "给定短过渡区间的超限见证",
        ["K2>2.30^2", "K2>0.52^2"],
        "u L m",
        ["u=0.85", "0.85<=L<=1.05", "-0.213<=m<=-0.21"],
        {"D": "-0.60", **base},
        "只需证明一个曲线位置超限。这里的纵向位置为总过渡长度的 85%。",
    )
    model(
        "A.at220",
        "前缘距 2.20 m 时该候选已经超限",
        ["K2>0.89^2", "K2>0.52^2"],
        "u L m",
        ["u=0.85", "0.85<=L<=1.65", "-0.213<=m<=-0.21"],
        {"D": "-0.60", **base},
        "由长度公式可知不论 req_ramp 取值，L 都在该区间内。仅约束题述同一横移与初始斜率。",
    )
    model(
        "A.gate",
        "示例曲线在整个区间都不超过门限吗",
        ["K2<=0.52^2"],
        "u",
        ["0<=u<=1"],
        {"D": "-0.60", "L": "1", "m": "-0.212556562", **base},
    )
    # Lower bound from an interior point. Upper bound must hold everywhere,
    # not just on a floating-point sample grid.
    for key, length, at, lo, hi in [
        ("085", "0.85", "0.8506", "3.4721", "3.4722"),
        ("100", "1", "0.8395", "2.5663", "2.5664"),
        ("105", "1.05", "0.8361", "2.3398", "2.3399"),
        ("165", "1.65", "0.8055", "0.9529", "0.9530"),
        ("295", "2.95", "0.7653", "0.2599", "0.2600"),
    ]:
        model(
            "A.peak" + key,
            "长度 " + length + " m 的全段峰值界",
            ["K2<" + hi + "^2", "implies(u=" + at + ",K2>" + lo + "^2)"],
            "u",
            ["0<=u<=1"],
            {"D": "-0.60", "L": length, "m": "-0.212556562", **base},
            f"固定初始斜率为 -0.212556562。待证峰值区间为 ({lo}, {hi}) 每米。",
        )
    model(
        "A.small",
        "同样的起始姿态和长度，小横移不一定被淘汰",
        [
            "y=m*(u-u^3+u^4/2)",
            "q=-6*m*u*(1-u)",
            "abs(q)<=0.3195",
            "5.774*abs(D)/L^2>0.52",
            "K2<0.52^2",
        ],
        "u m",
        ["0<=u<=1", "-0.213<=m<=-0.21"],
        {"L": "1", "D": "m*L/2", **base},
        "构造数学对照，未假定它属于真实 10 条候选。",
    )
    model(
        "A.terminal",
        "只使用终点平行条件得到的横移必要界的数值",
        ["0.52*L<1", "0.31195<b<0.31196", "b<0.60"],
        defs={"L": "1.05", "c": "0.52", "b": "(1-sqrt(1-(c*L)^2))/c"},
        note="积分论证见核验说明。这里仅检验代入界值。",
    )
    model(
        "B.clearance",
        "同中心同障碍的圆与外包矩形距离界",
        ["gap<=0", "gap<0.10"],
        "d gap",
        ["0<=d<=0.415", "gap<=max(0,d-0.415)"],
        note="连续几何，矩形包含半径 0.415 m 的同心圆。gap 为点到闭矩形的非负距离，上界来自集合包含。",
    )
    model(
        "B.bare",
        "改用裸车半宽的净空上界",
        ["gap<=0.045", "gap<0.10"],
        "d gap",
        ["0<=d<=0.415", "0<=gap<=max(0,d-0.370)"],
    )
    model(
        "C.rates",
        "时延位移、角速度减幅和理想回零时间",
        [
            "0.8*0.240=0.192",
            "0.35/0.20=1.75",
            "0.42/0.30=1.4",
            "0.20/0.20=1",
            "approx(0.20/0.35,0.5714,0.00005)",
        ],
        note="回零时间按初始角速度绝对值 0.20 rad/s 且持续达到限制值计算，不是闭环阻尼。",
    )
    for key, claim, missing in [
        (
            "A.all",
            "十条全被曲率门禁淘汰，回退引发左舵",
            "缺十条实际参数、离散采样、逐条淘汰原因、回退标志及同拍控制输出",
        ),
        (
            "B.cause",
            "靶点前移是这次向障碍侧反拉的原因",
            "缺同版本代码、代价图、靶点索引及轨迹分项评分",
        ),
        ("C.cause", "角减速上限放宽导致直线摇摆", "缺闭环模型和保持其余参数不变的对照数据"),
    ]:
        model(key, claim, ['unresolved("' + missing + '")'])


if __name__ == "__main__":
    build()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "mathci"
    lib = Library(out)
    for d in docs:
        path = lib.docs / (d["id"] + ".json")
        if path.exists() and d != read(path):
            raise ValueError("请使用新的输出目录")
        if not path.exists():
            dump(path, d)
    rows, _ = lib.run()
    print(Counter(r["status"] for r in rows.values()))
    for k, r in rows.items():
        if r["status"] != "VERIFIED":
            print(k, r["status"], r["message"], r.get("witness", ""))
