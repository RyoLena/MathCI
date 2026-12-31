import tempfile
import unittest
from graphlib import CycleError
from pathlib import Path

from mathci import Library, dump, read, valid
from mathlib_v1.engine import verify


def item(k, claim, **kw):
    return dict(id=k, title=k, claims=[claim], **kw)


class Checks(unittest.TestCase):
    def status(self, claim, **kw):
        doc = item("case", claim, **kw)
        valid(doc)
        return verify(doc, [])["status"]

    def test_polynomial(self):
        self.assertEqual(self.status("(x+y)**2 == x*x+2*x*y+y*y", vars=["x", "y"]), "VERIFIED")
        self.assertEqual(self.status("x*x>y*y", vars=["x", "y"], assume=["x>y"]), "FAILED")

    def test_guard(self):
        self.assertEqual(self.status("x/x==1", vars=["x"]), "FAILED")
        self.assertEqual(self.status("x/x==1", vars=["x"], assume=["x!=0"]), "VERIFIED")
        self.assertEqual(self.status("clip(x,2,1)==1", vars=["x"]), "FAILED")

    def test_premises(self):
        self.assertEqual(self.status("x>0", vars=["x"], assume=["x>0"]), "UNKNOWN")
        self.assertEqual(self.status("x==0", vars=["x"], assume=["x>0", "x<0"]), "FAILED")

    def test_reject(self):
        for expr in (
            "(1).__class__",
            '__import__("os")',
            "x**0==1",
            "x^2==1",
            "cos(x)==0",
            "undeclared==1",
            "1",
        ):
            self.assertEqual(self.status(expr, vars=["x"]), "UNKNOWN", expr)
        with self.assertRaises(ValueError):
            valid(item("q", "1==2", status="VERIFIED"))

    def test_rational_derivative(self):
        self.assertEqual(
            self.status("diff(x/(x+1),x)==1/(x+1)**2", vars=["x"], assume=["x!=-1"]), "VERIFIED"
        )
        self.assertEqual(self.status("diff(abs(x),x)==1", vars=["x"]), "UNKNOWN")

    def test_flow(self):
        doc = {
            "vars": ["y"],
            "no_flow": {"state": "y", "rhs": "1-y", "initial": 0, "allowed": "0<=y<=1"},
        }
        self.assertEqual(verify(doc, [])["reason"], "invariant_interval")
        doc["no_flow"]["rhs"] = "1/(1-y)"
        self.assertEqual(verify(doc, [])["status"], "UNKNOWN")

    def test_distribution(self):
        spec = {"ess_vs_variance": {"size": 37, "property": "nonincreasing"}}
        r = verify(spec, [])
        self.assertEqual(r["status"], "FAILED")
        self.assertLess(r["witness"][0]["approx"], r["witness"][1]["approx"])
        spec["ess_vs_variance"]["size"] = 2
        self.assertEqual(verify(spec, [])["status"], "UNKNOWN")


class Versions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.lib = Library(self.root)
        self.a = item("a", "y==2*x", vars=["x"], let={"y": "x+x"})
        self.b = item("b", "u==3*x", uses=["a"], let={"u": "y+x"})
        self.c = item("c", "u-x==2*x", uses=["b"])
        self.d = item("d", "2+3==5")
        for doc in [self.a, self.b, self.c, self.d]:
            self.lib.run(doc)
        self.lib = Library(self.root)
        self.assertEqual(self.lib.active, dict(a=1, b=1, c=1, d=1))

    def test_stale_then_failed_then_repaired(self):
        self.assertFalse(self.lib.run()[1])
        self.a["let"]["y"] = "x-x"
        dump(self.lib.docs / "a.json", self.a)
        self.assertEqual(
            [k for k, v in self.lib.plan()[0].items() if v["status"] == "STALE"], ["a", "b", "c"]
        )
        rows, changed = self.lib.run()
        self.assertEqual(changed, ["a", "b", "c"])
        self.assertEqual([rows[k]["status"] for k in changed], ["FAILED", "BLOCKED", "BLOCKED"])
        self.assertEqual(self.lib.active["c"], 1)
        self.assertEqual(self.lib.get("a", 1)["doc"]["let"]["y"], "x+x")
        rows, changed = self.lib.run(self.lib.get("a", 1)["doc"])
        self.assertEqual(self.lib.active, dict(a=3, b=3, c=3, d=1))
        self.assertEqual(rows["c"]["parents"], {"b": 3})

    def test_changed_meaning_keeps_previous_release(self):
        doc = item("a", "y==3*x", vars=["x"], let={"y": "3*x"})
        rows, _ = self.lib.run(doc)
        self.assertEqual([rows[k]["status"] for k in "abc"], ["VERIFIED", "FAILED", "BLOCKED"])
        self.assertEqual(self.lib.active["a"], 1)
        self.lib.run(item("b", "u==3*x", uses=["a"], let={"u": "y"}))
        self.assertEqual(self.lib.active, dict(a=2, b=3, c=3, d=1))

    def test_missing_reference_and_cycles(self):
        self.assertEqual(
            self.lib.run(item("e", "x>0", uses=["unknown"]))[0]["e"]["status"], "BLOCKED"
        )
        with self.assertRaises(CycleError):
            self.lib.run(dict(self.a, uses=["c"]))
        self.assertFalse(read(self.lib.docs / "a.json").get("uses"))

    def test_rename_collision(self):
        self.assertEqual(
            self.lib.run(item("e", "x==1", vars=["x"], uses=["a"]))[0]["e"]["status"], "UNKNOWN"
        )

    def test_diamond(self):
        rows, _ = self.lib.run(item("diamond", "u==y+x", uses=["a", "c"]))
        self.assertEqual(rows["diamond"]["status"], "VERIFIED")

    def test_source(self):
        path = self.root / "model.md"
        path.write_text("one\ntwo\n", encoding="utf8")
        self.lib.run(dict(self.a, source=dict(file="model.md", lines=[2], quote="two")))
        path.write_text("one\nchanged\n", encoding="utf8")
        rows, changed = self.lib.run()
        self.assertEqual(changed, ["a", "b", "c"])
        self.assertEqual(rows["a"]["status"], "UNKNOWN")
        self.assertEqual(rows["c"]["status"], "BLOCKED")

    def test_transfer(self):
        doc = item("e", "y>0", uses=["a"], assume=["x>0"])
        self.assertEqual(self.lib.run(doc)[0]["e"]["status"], "VERIFIED")
        self.assertEqual(self.lib.run(dict(doc, assume=[]))[0]["e"]["status"], "FAILED")


if __name__ == "__main__":
    unittest.main()
