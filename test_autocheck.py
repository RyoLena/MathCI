"""User-level inference tests. Inputs contain formulas only, no property types."""

import tempfile
import unittest
from pathlib import Path

from autocheck import markdown, verify
from mathci import Library, valid


def model(*lines, **fields):
    return dict(id="Sample", title="推导", derivation=list(lines)) | fields


def find(row, key):
    return next(c for c in row["checks"] if c["kind"] == key)


class Inference(unittest.TestCase):
    def test_l1_steps(self):
        row = verify(model("y=x+1=1+x", "y*y=x*x+1", "y-1=x"), [])
        self.assertEqual(
            [c["status"] for c in row["checks"]], ["VERIFIED", "VERIFIED", "FAILED", "VERIFIED"]
        )
        self.assertIn("x", row["witness"])

    def test_implicit_checks(self):
        tests = [
            (
                "rotation",
                [
                    "R=[[cos(theta),-sin(theta)],[sin(theta),cos(theta)]]",
                    "R=[[cos(theta),sin(theta)],[sin(theta),cos(theta)]]",
                ],
            ),
            ("rigid", ["T=[[1,0,x],[0,1,y],[0,0,1]]", "T=[[1,0,x],[0,1,y],[0,1,1]]"]),
            ("psd", ["P=[[1,1],[1,1]]", "P=[[1,2],[2,1]]"]),
            ("simplex", ["weights=[0.3,0.7]", "weights=[0.3,0.8]"]),
            ("unit", ["quaternion=[1,0,0,0]", "quaternion=[1,0,0,1]"]),
            ("taylor", ["假设 x>-1", "1/(1+x)=1-x+x**2+O(x**3)", "1/(1+x)=1-x+x**2+O(x**4)"]),
            ("jacobian", ["r(p,q)=[p*q,p+q]", "J=[[q,p],[1,1]]", "J=[[q,-p],[1,1]]"]),
            ("hessian", ["loss(x,y)=x*x+x*y+y*y", "H=[[2,1],[1,2]]", "H=[[2,0],[0,2]]"]),
            (
                "normal",
                ["r(x,y)=[x+y,x-y]", "J=[[1,1],[1,-1]]", "H=J.T@J", "H=J.T@J+[[1,0],[0,0]]"],
            ),
            (
                "covariance",
                [
                    "P=[[1,0],[0,1]]",
                    "F=[[1,1],[0,1]]",
                    "Q=[[1,0],[0,1]]",
                    "P_next=F@P@F.T+Q",
                    "P_next=F@P@F.T",
                ],
            ),
            (
                "projection",
                ["假设 Z>0", "假设 fx>0", "假设 fy>0", "u=fx*X/Z+cx", "v=fy*Y/Z+cy", "v=fy*Y/Z-cy"],
            ),
            (
                "brake",
                [
                    "假设 v>0",
                    "假设 delay>0",
                    "假设 decel>0",
                    "stop_distance=v*delay+v*v/(2*decel)",
                    "stop_distance=v*v/(2*decel)",
                ],
            ),
            (
                "curvature",
                [
                    "假设 Rmin>0",
                    "假设 v>=0",
                    "w=clip(u,-v/Rmin,v/Rmin)",
                    "w=clip(u,-v/Rmin,2*v/Rmin)",
                ],
            ),
            ("exclusion", ["guard_hold=x<0", "guard_run=x>=0", "guard_run=x<=0 or x>=0"]),
            ("coverage", ["guard_hold=x<0", "guard_run=x>=0", "guard_run=x>0"]),
            (
                "bounded_rate",
                [
                    "假设 dt>0",
                    "假设 rate_max>0",
                    "w_next=clip(u,w-rate_max*dt,w+rate_max*dt)",
                    "w_next=clip(u,w-rate_max*dt,w+rate_max*dt)+1",
                ],
            ),
        ]
        for key, steps in tests:
            for sample, status in zip(steps[-2:], ["VERIFIED", "FAILED"]):
                with self.subTest(key, sample=sample):
                    row = verify(model(*steps[:-2], sample), [])
                    self.assertEqual(row["status"], status, row.get("unresolved"))
                    self.assertEqual(find(row, key)["status"], status)
                    self.assertTrue(find(row, key)["required"])

    def test_l1_assumptions(self):
        self.assertEqual(verify(model("z=x/x"), [])["reason"], "domain")
        self.assertEqual(verify(model("z=x/x=1", assume=["x!=0"]), [])["status"], "VERIFIED")
        self.assertEqual(
            verify(model("P=[[1]]", assume=["x>0", "x<0"]), [])["reason"], "inconsistent"
        )
        self.assertEqual(verify(model("x/x==1"), [])["reason"], "domain")

    def test_no_accidental_release(self):
        for sample in [
            model("y=x+1"),
            model("R=[[1,0],[0,1]]", "所以一定稳定"),
            model("J=[[1,2],[3]]"),
            model("P=[[1,0],[0,1]]", "z=sin(2*t)"),
            model("y=z+1", "y-1=z", vars=["x"]),
            model("f(x)=cos(x)", "J=[[0]]"),
            model('y=__import__("os")'),
            model("Y=1", "Y[0]=0"),
            model("R=[[1,0],[0,1]]", "x==1", assume=["x==1"]),
        ]:
            with self.subTest(sample):
                self.assertEqual(verify(sample, [])["status"], "UNKNOWN")
        with self.assertRaises(ValueError):
            valid(model("R=[[1]]", kind="rotation"))

    def test_rank_does_not_replace_injectivity(self):
        row = verify(model("f(x)=x**3", "J=[[3*x*x]]"), [])
        self.assertEqual(row["status"], "VERIFIED")
        self.assertEqual(find(row, "full_rank")["status"], "FAILED")
        self.assertFalse(find(row, "full_rank")["required"])
        self.assertEqual(find(row, "injective")["status"], "VERIFIED")

    def test_unbound_derivatives(self):
        for lines in [
            ("J=[[1,1]]", "g=x+1", "g-1=x"),
            ("f(x)=x", "J_missing=[[3]]", "f(x)==x"),
            ("foo(x)=x", "bar(x)=x*x", "J=[[1]]", "foo(x)==x"),
        ]:
            with self.subTest(lines=lines):
                row = verify(model(*lines), [])
                self.assertEqual(row["status"], "UNKNOWN")
                self.assertTrue(row["unresolved"])

    def test_parameter_assumptions(self):
        for premise, want in [([], "FAILED"), (["v1!=v2"], "VERIFIED")]:
            row = verify(model("h(a,b)=[a*v1+b,a*v2+b]", "J=[[v1,1],[v2,1]]", assume=premise), [])
            self.assertEqual(find(row, "injective")["status"], want)
            self.assertEqual(find(row, "full_rank")["status"], want)
            self.assertEqual(row["status"], "VERIFIED")
            if not premise:
                self.assertIn("v1=", find(row, "injective")["detail"])

    def test_observation_and_claim(self):
        row = verify(model("f(x)=x**2", "J=[[2*x]]"), [])
        self.assertEqual(row["status"], "VERIFIED")
        self.assertFalse(find(row, "injective")["required"])
        self.assertEqual(find(row, "injective")["status"], "FAILED")
        self.assertEqual(verify(model("f(x)=x**2", "f 为单射"), [])["status"], "FAILED")

    def test_global_properties(self):
        r = verify(model("f(x)=-1/x", "f 单调不减", assume=["x!=0"]), [])
        self.assertEqual(find(r, "monotone")["status"], "VERIFIED")
        self.assertEqual(find(r, "nondecreasing")["status"], "FAILED")
        self.assertEqual(verify(model("f(x)=x*x", "f 是凸函数"), [])["status"], "VERIFIED")
        self.assertEqual(verify(model("f(x)=x-x", "f 严格单调递增"), [])["status"], "FAILED")

    def test_existing_format(self):
        row = verify(
            dict(
                id="Example",
                title="旧格式",
                vars=["p"],
                let={"weights": ["p", "p"]},
                assume=["0<=p<=1"],
                claims=["p*p>=0"],
            ),
            [],
        )
        self.assertEqual(find(row, "simplex")["status"], "FAILED")
        self.assertEqual(row["status"], "FAILED")

    def test_markdown_and_versions(self):
        with tempfile.TemporaryDirectory() as temp:
            doc = Path(temp) / "Pose.md"
            doc.write_text("# 旋转\n$R=[[1,0],[0,1]]$\n", encoding="utf8")
            lib = Library(Path(temp) / "library")
            rows, _ = lib.run(markdown(doc), save=False)
            self.assertFalse(lib.root.exists())
            lib.run(markdown(doc))
            child = model("R_1_1==1", uses=["Pose"])
            lib.run(child)
            self.assertEqual(lib.active, {"Pose": 1, "Sample": 1})
            doc.write_text("# 旋转\nR=[[1,0],[0,-1]]\n", encoding="utf8")
            rows, changed = lib.run(markdown(doc))
            self.assertEqual(set(changed), {"Pose", "Sample"})
            self.assertEqual(rows["Sample"]["status"], "BLOCKED")
            self.assertEqual(lib.active["Pose"], 1)
            rows, changed = lib.run(lib.get("Pose", 1)["doc"])
            self.assertEqual(lib.active, {"Pose": 3, "Sample": 3})
            self.assertEqual(lib.plan()[0]["Sample"]["status"], "VERIFIED")


if __name__ == "__main__":
    unittest.main()
