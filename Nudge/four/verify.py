"""MathCI 2 replay of the four proposed claims. No navigation code is executed."""

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from mathci import Library, dump, read, valid


def models():
    docs = []

    def add(k, title, steps, defs=None, variables="", where=(), note="", **extra):
        d = dict(
            format="mathci/2",
            id=k,
            title=title,
            steps=steps,
            vars=variables.split(),
            assume=list(where),
            let=defs or {},
            note=note,
            **extra,
        )
        valid(d)
        docs.append(d)

    f = "10*u^3-15*u^4+6*u^5"
    g = "u-6*u^3+8*u^4-3*u^5"
    add(
        "T1.boundary",
        "任意初始斜率的六项边界条件",
        [
            "y=y0+D*f+L*m*g",
            "implies(u=0,y=y0 and p=m and q=0)",
            "implies(u=1,y=y0+D and p=0 and q=0)",
            "q*L^2=D*diff(diff(f,u),u)+m*L*diff(diff(g,u),u)",
        ],
        dict(
            f=f,
            g=g,
            c="m*L",
            y="y0+c*u+(10*D-6*c)*u^3+(-15*D+8*c)*u^4+(6*D-3*c)*u^5",
            p="diff(y,u)/L",
            q="diff(p,u)/L",
        ),
        "y0 m D L u",
        ["L>0", "0<=u<=1"],
    )
    add(
        "T1.coefficients",
        "两个基函数二阶导的全区间上界",
        [
            "A=60*u*(1-u)*(1-2*u)",
            "B=-36*u+96*u^2-60*u^3",
            "A^2<=100/3",
            "100/3<5.78^2",
            "B^2<3.94024^2",
            "3.94023<abs(b0)<3.94024",
            "3.94024<3.95",
        ],
        dict(
            f=f,
            g=g,
            A="diff(diff(f,u),u)",
            B="diff(diff(g,u),u)",
            t="(8-sqrt(19))/15",
            b0="-36*t+96*t^2-60*t^3",
        ),
        "u",
        ["0<=u<=1"],
    )
    add(
        "T1.sum",
        "系数界合成与直线参考下的几何曲率界",
        ["abs(x*a+y*b)<=5.78*abs(x)+3.95*abs(y)", "q^2/(1+p^2)^3<=q^2"],
        {},
        "a b x y p q",
        ["a*a<=100/3", "abs(b)<=3.95"],
        "取 x=D/L²，y=m/L。第二项只适用直线图线。",
    )
    add(
        "T1.ratio",
        "比值上确界是否只有 0.9949",
        ["A^2=100/3", "abs(A)<=0.9949*5.78", "0.99887<abs(A)/5.78<0.99888"],
        dict(t="(3-sqrt(3))/6", A="60*t*(1-t)*(1-2*t)"),
        note="令初始斜率为零，D 非零，取标准基函数二阶导的极值点。",
    )
    add(
        "T1.root",
        "保守不等式的正根及长度取下限",
        [
            "r>=0",
            "0.44*r^2=B*r+A",
            "implies(L>=r, A/L^2+B/L<=0.44)",
            "implies(L<r,A/L^2+B/L>0.44)",
            "h>=0.60 and h>=r",
        ],
        dict(r="(B+sqrt(B^2+4*0.44*A))/(2*0.44)", h="max(0.60,r)"),
        "A B L",
        ["A>=0", "B>=0", "L>0"],
        "A=5.78|D|，B=3.95|m|。A=B=0 时非负根为 0。",
    )
    add(
        "T1.shorter",
        "更短的曲线也满足 0.44 限值",
        ["0.44*L^2<5.78*D", "approx(peak_abs(curvature(f)),0.42637,0.00001)"],
        dict(D="0.65", L="2.90"),
        curves={
            "f": dict(
                arg="s", interval=["0", "L"], degree=5, start=["0", "0", "0"], end=["D", "0", "0"]
            )
        },
    )
    add(
        "T1.curved",
        "常曲率参考线的内侧偏移反例",
        ["0<a<1", "abs(K)+0.44<0.508", "abs(q)<0.44", "K2<=0.508^2", "0.51946^2<K2<0.51948^2"],
        dict(
            K="0.06",
            y0="0.45",
            D="0.20",
            L="sqrt(5.78*D/0.44)",
            u="0.21",
            y="y0+D*(" + f + ")",
            p="D*30*u^2*(1-u)^2/L",
            q="D*60*u*(1-u)*(1-2*u)/L^2",
            a="1-K*y",
            K2="(K*a^2+a*q+2*K*p^2)^2/(a^2+p^2)^3",
        ),
        note="恒定参考曲率，内侧为正，起始斜率为零。曲率表达式由报告中的 Frenet 求导给出。",
    )
    for name, d, lo, at18, at22 in [
        ("065", "0.65", "2.92209", "0.46138", "0.58468"),
        ("085", "0.85", "3.34154", "0.48639", "0.66104"),
        ("105", "1.05", "3.71392", "0.49483", "0.70275"),
    ]:
        add(
            "T1.position" + name,
            "静态截面代入，目标偏移绝对值 " + d + " m",
            [
                "approx(L," + lo + ",0.00001)",
                "approx(y18," + at18 + ",0.00001)",
                "approx(y22," + at22 + ",0.00001)",
            ]
            + (["y18>0.60"] if name != "065" else ["approx(4.5-L,1.58,0.005)"]),
            dict(
                D=d,
                L="max(0.60,sqrt(5.78*D/0.44))",
                v="1.8/L",
                w="2.2/L",
                y18="D*(" + f.replace("u", "v") + ")",
                y22="D*(" + f.replace("u", "w") + ")",
            ),
            note="初始偏移和斜率均为零。假设静止截面，未计车身或障碍物宽度。",
        )
    add(
        "T1.envelope",
        "1.8 m 截面所有候选的横移统一上限",
        [
            "f=u^2*P",
            "P>=0",
            "0.44*1.8^2*P/5.78<0.49576",
            "0.44*1.8^2/5.78<0.49576",
            "implies(d<=0.44*1.8^2/5.78, d<0.49576)",
        ],
        dict(f=f, P="10*u-15*u^2+6*u^3"),
        "u d",
        ["0<=u<=1", "d>=0"],
        "初始斜率为零。过渡中用 |D|u²≤0.44s²/5.78，已完成时用 |D|≤0.44s²/5.78。",
    )
    add(
        "T1.scaling",
        "横移上界的缩放步骤及过渡结束后的边界",
        ["d*u^2<=0.44*s^2/5.78", "implies(L<=1.8,d<=0.44*1.8^2/5.78)"],
        dict(u="s/L"),
        "d s L",
        ["L>0", "s>=0", "d>=0", "5.78*d<=0.44*L^2"],
    )
    for tag, d, y0 in [("085", "0.8", "0.49719"), ("105", "1.0", "0.53144")]:
        add(
            "T1.started" + tag,
            "沿用上一轮非零斜率的截面对照 " + tag,
            ["approx(y," + y0 + ",0.00001)", "y<0.60"],
            dict(
                D=d,
                m="0.212556562",
                L="(3.95*m+sqrt((3.95*m)^2+4*0.44*5.78*D))/(2*0.44)",
                u="1.8/L",
                y="0.05+D*(" + f + ")+L*m*(" + g + ")",
            ),
            note="偏移向右取绝对值，已偏出 0.05 m，m 取 tan(12°) 的近似值。",
        )
    add(
        "T1.motion",
        "匀速正对接近的纵向相遇时间及位移",
        [
            "approx(t,1.46667,0.00001)",
            "approx(s,1.17333,0.00001)",
            "s<1.8",
            "0.44*s^2*(10*u-15*u^2+6*u^3)/5.78<0.211",
        ],
        dict(t="2.2/1.5", s="0.80*t"),
        "u",
        ["0<=u<=1"],
        "假设纵向速度恒为 0.8 与 −0.7 m/s。仅作运动截面对照，不判断会车碰撞。",
    )
    add(
        "T1.samples",
        "端点都满足净空不代表区间内都满足",
        ["implies(t=0 or t=1,g>=0.1)", "g>=0.1"],
        dict(g="abs(0.40*t-0.20)"),
        "t",
        ["0<=t<=1"],
        "一维点到静态障碍的距离。",
    )
    add(
        "T2.latch",
        "固定几何下截取原曲线后缀的保证",
        ["implies(s>=cut,clearance>=0.1)"],
        {},
        "s cut clearance",
        ["0<=s<=1", "0<=cut<=1", "clearance>=0.1"],
        "条件命题，原线整段同一净空函数已满足条件，截取没有新增连接段。",
    )
    add(
        "T2.drift",
        "障碍静止时跟踪误差仍可侵蚀余量",
        ["nominal>=0.10", "actual>=0.10", "actual=0.08"],
        dict(nominal="0.11", toward="0.03", actual="nominal-toward"),
        note="固定直墙，实际车体向墙偏移 3 cm。区分原路径名义净空与实际车体净空。",
    )
    add(
        "T2.merge",
        "复用和释放按并列条件解释时可能重叠",
        ["not (safe=1 and free=1 and back=1)"],
        {},
        "safe free back",
        ["safe=0 or safe=1", "free=0 or free=1", "back=0 or back=1"],
        "有锁存时复用条件为 safe，释放条件为 free 且 back。需要声明优先级。",
    )
    add(
        "T3.range",
        "直线同轴、地图居中、路点可用时的名义链路",
        [
            "old=4.8 and new=5.6",
            "new-old=1",
            "new-old=0.8",
            "gain=8/15",
            "min(6,0.50+5.8)-min(6,0.50+5)=0.5",
        ],
        dict(
            old="min(6,min(0.50+5,min(5,4.8)))",
            new="min(6,min(0.50+5.8,min(5.8,5.6)))",
            gain="(new-old)/1.5",
        ),
        note="理想连续上限。前置 0.5 m 仅在观测原点实际位于雷达时成立。",
    )
    add(
        "T4.jerk",
        "起点右极限的角加速度",
        ["implies(u=0,p=0 and q=0 and j*L^3=60*D)", "implies(u=0,az*L^3=60*D*v^2)"],
        dict(
            f=f,
            p="D*diff(f,u)/L",
            q="diff(p,u)/L",
            j="diff(q,u)/L",
            az="v^2*((1+p^2)*j-3*p*q^2)/(1+p^2)^3",
        ),
        "u L D v",
        ["L>0", "0<=u<=1", "v>0"],
        "直线参考，起始斜率为零，沿实际曲线弧长恒速，车体朝向取曲线切线。",
    )
    add(
        "T4.rate",
        "按推荐长度生成的 0.65 m 横移",
        ["1.00037<az<1.00038", "az<=0.15", "az<=0.30", "az<=0.20"],
        dict(D="0.65", L="sqrt(5.78*D/0.44)", az="60*D*0.80^2/L^3"),
        note="比较起点角加速度绝对值。初始角速度为零时，实际采用的增减幅分支另需核对。",
    )
    add(
        "T4.firstStep",
        "20 Hz 采样下的一步角速度需求",
        [
            "p<=0.42 and p>=0",
            "0.04^2>0.036^2*(1+0.42^2)",
            "0.036>0.012*L and 0.04<0.014*L",
            "implies(0.012<=u<=0.014, p<=0.002 and q>=0.052)",
            "0.041>0.30*0.05",
        ],
        dict(
            p="0.65*30*u^2*(1-u)^2/L",
            q="0.65*60*u*(1-u)*(1-2*u)/L^2",
            omega2="0.80^2*q^2/(1+p^2)^3",
        ),
        "u L",
        ["0<=u<=1", "2.922<=L<=2.923"],
        "一个周期实际弧长 0.04 m，按导数界投影到纵向。理想切线跟踪，不是车辆实测。",
    )
    add(
        "T4.lower",
        "由第一拍的斜率和二阶导界推得角速度下界",
        ["0.80^2*q^2>0.041^2*(1+p^2)^3"],
        {},
        "p q",
        ["0<=p<=0.002", "q>=0.052"],
    )
    add(
        "T4.horizon",
        "即使把过渡段拉满 5.6 m，三个候选的起点需求仍不同",
        [
            "approx(a*0.65,0.14213,0.00001)",
            "approx(a*0.85,0.18586,0.00001)",
            "approx(a*1.05,0.22959,0.00001)",
            "a*0.85<0.15",
            "a*1.05<0.15",
        ],
        dict(a="60*0.8^2/5.6^3"),
    )
    for k, title, why in [
        ("T2.stop", "失败后 MPPI 必能停稳", "缺制动轨迹、时延、可用距离及执行反馈"),
        ("T3.cpu", "零额外 CPU 开销", "缺同场景耗时与处理量对照"),
        ("T4.zero", "直行摆动归零", "缺闭环模型、测量指标与相同工况对照"),
    ]:
        add(k, title, ['unresolved("' + why + '")'])
    return docs


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "mathci"
    lib = Library(out)
    for d in models():
        p = lib.docs / (d["id"] + ".json")
        if p.exists() and read(p) != d:
            raise ValueError("请使用新目录，已有输入与本次不同")
        if not p.exists():
            dump(p, d)
    rows, _ = lib.run()
    print(Counter(r["status"] for r in rows.values()))
    for k, r in rows.items():
        if r["status"] != "VERIFIED":
            print(k, r["status"], r["message"][:95])
