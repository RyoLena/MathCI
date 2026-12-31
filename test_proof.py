import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from mathci import Library, read, valid
from proof import verify


def doc(*steps, **kw):
    return (
        dict(
            format="mathci/2",
            id="Sample",
            title="公式",
            vars=["x"],
            assume=[],
            let={},
            steps=list(steps),
        )
        | kw
    )


class ProofTest(unittest.TestCase):
    def test_contract(self):
        for case in [
            doc("x=1", kind="rotation"),
            doc("x=1", claims=[]),
            doc(),
            doc("x=0", vars=["x", "x"]),
            doc("x=1", let={"x": "0"}),
            doc("x=1", integers=["k"]),
            doc("x=0", format="bad"),
        ]:
            with self.assertRaises(ValueError):
                valid(case)
        for s in [
            "z=0",
            'x==__import__("os")',
            "(1).__class__=0",
            'unresolved("超出范围")',
            "x=x+",
        ]:
            self.assertEqual(verify(doc(s), [])["status"], "UNKNOWN")

    def test_no_symbol_or_title_inference(self):
        with (
            tempfile.TemporaryDirectory() as path,
            patch("autocheck.verify", side_effect=AssertionError),
        ):
            for name, title in [
                ("P", "协方差矩阵"),
                ("R", "旋转矩阵"),
                ("weights", "概率"),
                ("J", "雅可比"),
            ]:
                d = doc(name + " = [[-2]]", title=title, let={name: "[[-2]]"})
                row = Library(path).run(d, save=False)[0]["Sample"]
                self.assertEqual(row["status"], "VERIFIED")
                self.assertEqual([c["kind"] for c in row["checks"]], ["assume", "relation"])

    def test_cancel(self):
        d = read(Path("agent/example.json"))
        r = verify(d, [])
        self.assertEqual(r["sufficient"], "a != 0")
        self.assertEqual(r["witness"]["a"], "0")
        d["assume"].append("a!=0")
        self.assertEqual(verify(d, [])["status"], "VERIFIED")

    def test_domain(self):
        for s in [
            "1/x=1/x",
            "sqrt(x)^2=x",
            "clip(1,x,0)<=0",
            "approx(x,x,-1)",
            "inv([[x]])@[[x]]=[[1]]",
        ]:
            r = verify(doc(s), [])
            self.assertEqual(r["reason"], "domain", s)
        for s in [
            "implies(x!=0,x/x=1)",
            "sqrt(x^2)=abs(x)",
            "approx(0.1875,0.188,0.0005)",
            "diff(x^2,x)=2*x",
            "0<=x*x",
            "1+1=2=4/2",
            "cases(x=0,0,x!=0,x/x)>=0",
        ]:
            self.assertEqual(verify(doc(s), [])["status"], "VERIFIED", s)

    def test_independent(self):
        row = verify(doc("x=3", "x+1=4", "x+2=2+x"), [])
        self.assertEqual([c["status"] for c in row["checks"][1:]], ["FAILED", "FAILED", "VERIFIED"])
        self.assertEqual(verify(doc("x=2", assume=["x=2"]), [])["status"], "UNKNOWN")
        self.assertEqual(verify(doc("x=x", assume=["x>1", "x<0"]), [])["reason"], "inconsistent")
        self.assertEqual(
            verify(doc("x=x", let={"p": "1/x"}, assume=["x*p=1"]), [])["status"], "UNKNOWN"
        )
        self.assertEqual(
            verify(doc("v=1.55", let={"v": "1.45"}), [])["checks"][-1]["sides"], ["29/20", "31/20"]
        )

    def test_matrices(self):
        a = {"A": "[[x,1],[0,2]]", "I": "[[1,0],[0,1]]"}
        r = verify(doc("A @ inv(A)=I", "det(A)=2*x", "A.T.T+A=2*A", let=a, assume=["x!=0"]), [])
        self.assertEqual(r["status"], "VERIFIED", r)
        self.assertEqual(verify(doc("[[1,2]]@[[1]]=[[1]]"), [])["status"], "UNKNOWN")

    def test_actors(self):
        for form, kind in [
            ("cases(x<0,1,x>0,2)", "coverage"),
            ("cases(x<=0,1,x>=0,2)", "exclusion"),
        ]:
            r = verify(doc("c>0", let={"c": form}), [])
            self.assertEqual(next(c for c in r["checks"] if c["status"] == "FAILED")["kind"], kind)
        self.assertEqual(verify(doc("x!=0.5", integers=["x"]), [])["status"], "VERIFIED")
        self.assertEqual(verify(doc("x!=0.5"), [])["status"], "FAILED")

    def test_enclosures(self):
        for s in ("approx(atan(1),pi()/4,0.00001)", "atan(-1)<0", "atan(100)>1.5"):
            self.assertEqual(verify(doc(s), [])["status"], "VERIFIED", s)
        self.assertEqual(verify(doc("atan(1)=pi()/4"), [])["status"], "UNKNOWN")
        self.assertEqual(verify(doc("diff(atan(x),x)=0"), [])["status"], "UNKNOWN")
        self.assertEqual(verify(doc("atan(0.5)=0.5"), [])["status"], "FAILED")

    def test_revisions(self):
        with tempfile.TemporaryDirectory() as temp:
            l = Library(temp)
            p = doc("y=x+1", let={"y": "x+1"})
            l.run(p)
            l.run(doc("y-1=x", id="Child", vars=[], uses=["Sample"]))
            rows, _ = l.run(p | {"steps": ["y=x"]})
            self.assertEqual(rows["Child"]["status"], "BLOCKED")
            self.assertEqual(l.active, {"Sample": 1, "Child": 1})
            rows, updates = l.run(p)
            self.assertEqual(set(updates), {"Child", "Sample"})
            self.assertEqual(rows["Child"]["status"], "VERIFIED")
            self.assertEqual(l.active["Sample"], 3)

    def test_nav2(self):
        d = read(Path("agent/fixtures/Step.Rate.json"))
        self.assertNotIn("0.5", d["assume"])
        r = verify(d, [])
        self.assertEqual(r["status"], "FAILED")
        self.assertIn("target", r["witness"])
        self.assertEqual(len(r["checks"][-1]["sides"]), 2)
        d = read(Path("agent/fixtures/Step.Piece.json"))
        self.assertTrue(any("outputs" in c for c in verify(d, [])["checks"]))
