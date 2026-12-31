import unittest

from mathprops import ROOT, TITLES, evaluate, published, read
from mathscan import scan
from property_examples import examples


class PropertyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chains, _ = published()

    def test_every_pair(self):
        samples = examples()
        self.assertEqual(samples, read(ROOT / "properties/examples.json"))
        self.assertEqual(len(samples), 2 * len(TITLES))
        for spec in samples:
            with self.subTest(spec["id"]):
                result = evaluate(spec, self.chains)["proof"]
                good = spec["id"].startswith("Good.")
                self.assertEqual(result["status"], "VERIFIED" if good else "FAILED", result)
                if not good:
                    self.assertIn(result["reason"], ("counterexample", "domain"))

    def test_fail_closed(self):
        for s in (
            dict(kind="rotation", A=[[1, 0], [0]]),
            dict(kind="equality", f=[1], z=[1], extra=42),
            dict(kind="pd", A=[[1]], uses=["Missing"]),
            dict(kind="unit", vars=["x"], assume=["x*x==1"], f=["x"]),
            dict(kind="unit", f=["unbound"]),
        ):
            self.assertEqual(evaluate(s, self.chains)["proof"]["status"], "UNKNOWN", s)

    def test_assumption_does_not_hide_bad_component(self):
        r = evaluate(
            dict(kind="ackermann", uses=["AGV.ackermann"], args=["v", "-omega", "L", "t"]),
            self.chains,
        )
        self.assertEqual(r["proof"]["reason"], "counterexample")
        self.assertTrue(r["proof"]["given"])

    def test_discovery(self):
        for fragment, kind in [
            (r"严格正定矩阵 $\begin{bmatrix}1&1\\1&1\end{bmatrix}$", "pd"),
            (r"旋转矩阵 $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$", "rotation"),
            (r"$f(x)=x^2$ 单调递增", "monotone"),
            ("AR(1) 相关系数 α=1.01", "contraction"),
            (
                "~~~mathprops"
                + "\n"
                + r'{"kind":"timeout","args":[0,1],"trigger":"1>=0"}'
                + "\n~~~",
                "timeout",
            ),
        ]:
            self.assertTrue(
                any(
                    r.get("spec", {}).get("kind") == kind and r["status"] == "PROPERTY_REVIEW"
                    for r in scan(fragment)
                ),
                fragment,
            )

    def test_adjacent_parameters(self):
        rows = scan("inflation_radius 放开至 0.80 m（repulsion_weight: 10.0）")
        self.assertEqual(
            [r["spec"]["must"] for r in rows if r.get("spec", {}).get("kind") == "implication"],
            ["(0.80)>0"],
        )
