import unittest

from mathscan import scan


class MarkdownTests(unittest.TestCase):
    def test_formula(self):
        rows = scan(r"$z = \frac{3}{4}\times 2 = \mathbf{1.7\text{ m}}$")
        self.assertEqual(rows[-1]["status"], "NUMERIC_REVIEW")
        self.assertEqual(rows[-1]["values"], [1.5, 1.7])

    def test_math(self):
        for s in (
            r"$90^\circ=\pi/2$",
            r"$250\text{ ms}=0.25\text{ s}$",
            r"$\sqrt{3^2+4^2}=5$",
            r"$10\%=0.1$",
        ):
            self.assertEqual(scan(s)[-1]["status"], "NUMERIC_MATCH", s)
        self.assertEqual(scan(r"$2/3\approx 0.67$")[-1]["status"], "ROUNDING")

    def test_symbols(self):
        self.assertEqual(scan("$x^2+2xy+y^2=(x+y)^2$")[0]["status"], "IDENTITY")
        self.assertEqual(scan("$(x+y)^2=x^2+y^2$")[0]["status"], "SYMBOLIC_REVIEW")
        self.assertEqual(scan(r"$y=\frac{a}{b}$")[0]["status"], "DOMAIN_REVIEW")

    def test_library(self):
        self.assertEqual(scan("$refX=vx+b*w$")[0]["status"], "LIBRARY_REVIEW")
        self.assertEqual(scan(r"$\omega=(right-left)/track$")[0]["status"], "LIBRARY_MATCH")

    def test_scope(self):
        rows = scan("$p=3$\n$2p=9$\n# next\n$2p=9$")
        self.assertEqual(rows[1]["status"], "NUMERIC_REVIEW")
        self.assertEqual(rows[1]["context_lines"], {"p": 1})
        self.assertNotIn("values", rows[2])

    def test_reject(self):
        for raw in ('$q = __import__("os")$', r"$a=\int_0^1 f(x)dx$", "$x=(1).__class__$"):
            self.assertEqual(scan(raw)[0]["status"], "UNRESOLVED")

    def test_source(self):
        self.assertEqual(scan("~~~\n$x=1=2$\n~~~\n$1+1=2$")[0]["line"], 4)

    def test_units_and_records(self):
        for raw in ("~1s=3 / 5s=10 MB~", "~a/b = 2 MiB~"):
            self.assertEqual(scan(raw.replace("~", chr(96)))[0]["status"], "UNRESOLVED")
        self.assertEqual(scan("$20-3.24=16.8 mm$")[0]["status"], "UNIT_REVIEW")
        self.assertEqual(scan("$R^2=0.9976$")[0]["status"], "CONSTRAINT")

    def test_diagonal(self):
        raw = r"$\operatorname{diag}(\|z\|^2-z_i^2)$ 严格正定"
        probe = scan(raw)[-1]
        self.assertEqual(probe["status"], "MODEL_REVIEW")
        w = probe["proof"]["witness"]
        self.assertIn("0", [w[k] for k in ("g1", "g2", "g3")])
        self.assertFalse(any(r["kind"] == "probe" for r in scan(raw.replace("严格正定", "半正定"))))

    def test_rotation_model(self):
        raw = r"SO(3) 旋转增量严格正定膨胀，二阶非对角项。$E^\top E-I=\operatorname{diag}(x)+O(\phi^4)$"
        a, b = [r["proof"] for r in scan(raw) if r["kind"] == "probe"]
        self.assertEqual(a["witness"]["gain"], "0")
        self.assertEqual(b["witness"]["d3"], "-3")

    def test_interpolation(self):
        probe = scan("四元数线性插值保持模长")[-1]
        w = probe["proof"]["witness"]
        self.assertEqual(w["norm2"], w["end2"])
        self.assertNotEqual(w["blend2"], w["norm2"])
        self.assertFalse(any(r["kind"] == "probe" for r in scan("两个四元数线性插值")))
