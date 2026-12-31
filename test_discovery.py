"""Acceptance corpus. Expected kinds and outcomes are outside the model input."""

import unittest
from pathlib import Path

from autocheck import verify
from mathci import dump, write
from mathprops import TITLES


def cases():
    # All examples go through the same parser. Only the last line changes.
    yield "symmetric", "A=[[1,2],[2,3]]", "A=[[1,2],[0,3]]"
    yield "skew", "hat=[[0,-1],[1,0]]", "hat=[[0,1],[1,0]]"
    yield "pd", "P=[[1,0],[0,2]]", "P=[[1,0],[0,0]]"
    yield "psd", "P=[[1,0],[0,0]]", "P=[[1,0],[0,-1]]"
    yield "orthogonal", "A=[[0,1],[1,0]]", "A=[[0,2],[1,0]]"
    yield "rotation", "R=[[0,-1],[1,0]]", "R=[[0,1],[1,0]]"
    yield "rigid", "T=[[1,0,x],[0,1,y],[0,0,1]]", "T=[[1,0,x],[0,1,y],[0,1,1]]"
    yield "inverse", "A=[[2]]", "A_inv=[[0.5]]", "A_inv=[[2]]"
    yield "full_rank", "h(x,y)=[x,y]", "h(x,y)=[x,x]"
    yield "null", "A=[[1,-1]]", "null_vector=[1,1]", "null_vector=[0,0]"
    yield "covariance", "P=[[2]]", "F=[[2]]", "Q=[[1]]", "P_next=F@P@F.T+Q", "P_next=F@P@F.T"
    yield (
        "joseph",
        "P=[[1]]",
        "H=[[1]]",
        "R=[[1]]",
        "K=[[0.5]]",
        "P_post=[[0.5]]",
        "P_post=[[0.25]]",
    )
    yield "normal", "r(x)=[x,2*x]", "J=[[1],[2]]", "H=[[5]]", "H=[[4]]"
    yield "jacobian", "r(x)=x*x", "J=[[2*x]]", "J=[[-2*x]]"
    yield "hessian", "cost(x)=x*x", "H=[[2]]", "H=[[1]]"
    yield "convex", "g(x)=x*x", "g(x)=-x*x"
    yield "taylor", "假设 x>-1", "1/(1+x)=1-x+O(x^2)", "1/(1+x)=1-x+O(x^3)"
    yield "monotone", "g(x)=x^3", "g(x)=x^2"
    yield "domain", "z=1/(x*x+1)", "z=1/x"
    yield "range", "u_min=-1", "u_max=1", "u=clip(y,-1,1)", "u=clip(y,-1,2)"
    yield "nonnegative", "variance=x*x", "variance=x"
    yield "bounded_rate", "dt=1", "rate_max=2", "x_next=x+2", "x_next=x+3"
    yield "invariant", "假设 -1<=x<=1", "x_next=x/2", "x_next=2*x"
    yield "contraction", "e_next=e/2", "e_next=-e"
    yield "injective", "g(x)=x^3", "g(x)=x^2"
    yield "unit", "quaternion=[1,0,0,0]", "quaternion=[1,0,0,1]"
    yield "norm", "R=[[0,1],[-1,0]]", "u=[x,y]", "out=R@u", "out=2*(R@u)"
    yield "simplex", "weights=[0.25,0.75]", "weights=[0.25,0.8]"
    yield "ess", "weights=[0.5,0.5]", "ESS=2", "ESS=1"
    yield "twist", "refX=vx-b*w", "refY=vy+a*w", "refY=vy-a*w"
    yield (
        "diff_drive",
        "track=2",
        "forward=(left+right)/2",
        "omega=(right-left)/track",
        "omega=(left-right)/track",
    )
    yield "ackermann", "L=2", "omega=v*t/L", "omega=-v*t/L"
    yield "curvature", "Rmin=2", "w=v/2", "w=v"
    yield "euler", "dt=1", "c=1", "s=0", "dx=v*dt", "dy=a*w*dt", "dtheta=w*dt", "dtheta=2*w*dt"
    yield "projection", "假设 Z>0", "fx=1", "fy=1", "u=X/Z+cx", "v=Y/Z+cy", "v=Y/Z-cy"
    yield "plane", "nx=1", "ny=0", "nz=0", "r=nx*dx+ny*dy+nz*dz", "r=-nx*dx+ny*dy+nz*dz"
    yield "scale", "假设 Z>0", "pixel(X,Y,Z)=[X/Z,Y/Z]", "pixel(X,Y,Z)=[X/Z,Y]"
    yield "gain", "P=1", "R=1", "H=1", "K=0.5", "K=1"
    yield (
        "schur",
        "H=[[4]]",
        "B=[[1]]",
        "D=[[2]]",
        "D_inv=[[0.5]]",
        "S=H-B@D_inv@B.T",
        "S=H+B@D_inv@B.T",
    )
    yield "stationary", "J=[[1],[1]]", "r_star=[1,-1]", "r_star=[1,1]"
    yield "brake", "delay=1", "decel=1", "假设 v>=0", "stop_distance=v+v^2/2", "stop_distance=v^2/2"
    yield "distance", "delta=[3,4]", "distance=5", "distance=-5"
    yield "equality", "z=2*x", "z==x+x", "z==x+1"
    yield "lyapunov", "V=x*x", "V_next=x*x/4", "V_next=x*x"
    yield (
        "chain",
        "J_outer=[[1,1],[0,1]]",
        "J_inner=[[1,0],[0,2]]",
        "J_total=J_outer@J_inner",
        "J_total=J_inner@J_outer",
    )
    yield "mse", "errors=[3,4]", "mse=12.5", "mse=25"
    yield "cross", "a=[1,0,0]", "b=[0,1,0]", "cross_product=[0,0,1]", "cross_product=[0,0,-1]"
    for k in ["partition", "coverage", "exclusion"]:
        yield (
            k,
            "guard_a=v<0",
            "guard_b=v>=0",
            ("guard_b=v>0" if k == "coverage" else "guard_b=v>=-1"),
        )
    yield "implication", "requires_drive=speed>0", "guard_drive=speed>1", "guard_drive=speed>=0"
    yield "dwell", "t_enter=1", "min_dwell=2", "t_exit=3", "t_exit=2"
    yield "freshness", "now=10", "max_age=1", "stamp=9", "stamp=11"
    yield "periodic", "period=1", "work=0.1", "jitter=0.2", "deadline=1.3", "deadline=1.2"
    yield "balance", "total=3", "counts=[1,2]", "counts=[1,3]"
    yield "timeout", "expired=limit>0 and elapsed>=limit", "expired=elapsed>=limit"
    yield "ordered", "timestamps=[1,2,3]", "timestamps=[1,3,2]"


def audit():
    for k, *sample in cases():
        for i, tail in enumerate(sample[-2:]):
            doc = dict(
                id="Example",
                title={"ackermann": "阿克曼", "plane": "点到平面", "euler": "欧拉积分"}.get(
                    k, "推导"
                ),
                derivation=sample[:-2] + [tail],
            )
            row = verify(doc, [])
            checks = [c for c in row.get("checks", []) if c["kind"] == k]
            expected = ["VERIFIED", "FAILED"][i]
            yield dict(
                target=k,
                expected=expected,
                input=doc,
                overall=row["status"],
                checks=checks,
                unresolved=row.get("unresolved", []),
                ok=bool(checks)
                and any(c["status"] == expected and (not i or "witness" in c) for c in checks),
            )


class Discovery(unittest.TestCase):
    def test_cases(self):
        from mathscan import scan

        sample = r"$F=\begin{cases}0,&|x|<0.01\\x/b,&v\le 1\\x/v,&v>1\end{cases}$"
        rows = [r for r in scan(sample) if r["kind"] == "piecewise"]
        self.assertEqual(
            [r["status"] for r in rows],
            ["AUTO_MATCH", "AUTO_REVIEW", "AUTO_REVIEW", "CONDITION_REVIEW", "AUTO_MATCH"],
        )
        example = rows[1]["proof"]["different_outputs"]
        self.assertNotEqual(*example["outputs"])
        self.assertEqual(example["inputs"]["b"], "1")
        ordered = r"$a=\begin{cases}p,&x<0\\q,&\text{其他}\end{cases}$"
        self.assertEqual(
            [r["status"] for r in scan(ordered) if r["kind"] == "piecewise"], ["AUTO_MATCH"] * 3
        )
        self.assertFalse(any(r["kind"] == "piecewise" for r in scan("~~~\n" + sample + "\n~~~")))

    def test_document(self):
        from mathscan import scan

        for text, kind in [
            ("$h(x,y)=[x*x,y]$\n$J=[[2*x,0],[0,-1]]$", "jacobian"),
            ("P=[[1]]\nQ=[[1]]\nF=[[2]]\nP_next=F@P@F.T", "covariance"),
            ("guard_a=v>=0\nguard_b=v<=0", "partition"),
        ]:
            rows = scan(text)
            self.assertTrue(
                any(r["status"] == "AUTO_REVIEW" and r["proof"]["kind"] == kind for r in rows)
            )
        split = scan("$h(x)=x*x$\n# 另一个问题\n$J=[[0]]$")
        self.assertFalse(any(r.get("proof", {}).get("kind") == "jacobian" for r in split))

    def test_implicit_domains(self):
        from mathscan import scan

        rows = scan(r"$z=\sqrt{1-x^2}$ 与 $b=\frac{u}{v-a}$")
        self.assertEqual(
            {r["condition"] for r in rows if "condition" in r}, {"(1-x**2)>=0", "(v-a)!=0"}
        )
        row = verify(dict(id="Example", title="推导", derivation=["g=x/(a-b)"]), [])
        self.assertIn("condition", row["checks"][0])

    def test_prose_and_precision(self):
        from mathscan import scan

        prose = (
            r"$v=0.3\text{ m/s}$ 和 $a=0.3\text{ rad/s²}$ 与 "
            + chr(96)
            + "Planner/Controller"
            + chr(96)
        )
        self.assertFalse(any("condition" in r for r in scan(prose)))
        self.assertTrue(any("condition" in r for r in scan("$y=1/s$")))
        self.assertEqual(scan("$0.3*0.625=0.188$")[0]["status"], "ROUNDING")
        rows = scan("[1.0, 1.5] m（宽 500 mm）与 [2, 1] m（宽 1 m）")
        self.assertEqual(
            [r["status"] for r in rows if r["kind"] == "interval"],
            ["NUMERIC_MATCH", "NUMERIC_REVIEW"],
        )

    def test_all_properties(self):
        self.assertCountEqual([row[0] for row in cases()], TITLES)
        for r in audit():
            with self.subTest(kind=r["target"], expected=r["expected"]):
                self.assertTrue(r["ok"], r)


if __name__ == "__main__":
    rows = list(audit())
    dest = Path("automatic/coverage")
    dump(dest / "results.json", rows)
    lines = [
        "# 逐项自动选择验收",
        "",
        "[完整输入、命题与反例](results.json)",
        "每项各一组正例与反例。求解器只收到 input，目标性质和预期结果留在测试端。表格统计对应子项，诊断不一定影响整篇发布。正反例是构造的回归测试，不能用于估算真实文档的检出率。",
        "",
        "| 性质 | 输入正例 | 输入反例 | 触发原因 |",
        "|---|---|---|---|",
    ]
    for good, bad in zip(rows[::2], rows[1::2]):
        kind = good["target"]

        def cell(r):
            return r["expected"] if r["ok"] else "未满足预期"

        why = next((c["why"] for c in good["checks"]), "")
        lines.append(f"| {TITLES[kind]} ({kind}) | {cell(good)} | {cell(bad)} | {why} |")
    write(dest / "report.md", "\n".join(lines) + "\n")
    print(sum(r["ok"] for r in rows), "/", len(rows))
    for r in rows:
        if not r["ok"]:
            print(r["target"], r["expected"], r["unresolved"], str(r["checks"])[:200])
    raise SystemExit(int(not all(r["ok"] for r in rows)))
