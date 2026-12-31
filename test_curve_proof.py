import unittest
from pathlib import Path

from mathci import read, valid
from proof import verify


def example(name):
    return read(Path(__file__).parent / "Nudge" / "curves" / "drafts" / ("Curve." + name + ".json"))


class CurveProofTest(unittest.TestCase):
    def test_estimate_without_model_hints(self):
        d = example("original")
        self.assertNotIn("expression", d["curves"]["f"])
        self.assertNotIn("derivative", str(d["steps"]))
        d.update(title="unlabelled", id="Test")
        r = verify(d, [])
        self.assertEqual(r["status"], "FAILED")
        self.assertEqual(r["checks"][-2]["peak"], ["2.56633", "2.56634"])
        self.assertEqual(
            [x["matches"] for x in r["checks"][-1]["alternatives"]], [False, False, True]
        )

    def test_directly_submitted_formula(self):
        r = verify(example("candidate"), [])
        failed = [c for c in r["checks"] if c["status"] == "FAILED"]
        self.assertEqual([c["kind"] for c in failed], ["endpoint", "peak"])
        self.assertEqual(failed[0]["witness"]["actual"], "0")
        self.assertEqual(failed[1]["peak"], ["2.84050", "2.84051"])
        self.assertEqual(verify(example("correct"), [])["status"], "VERIFIED")

    def test_peak_comparison(self):
        r = verify(example("identify"), [])
        self.assertEqual(r["status"], "FAILED")
        self.assertEqual(r["checks"][-1]["sides"][1], ["3.06565", "3.06566"])

    def test_insufficient_inputs(self):
        for name in ("incomplete", "substitution"):
            self.assertEqual(verify(example(name), [])["status"], "UNKNOWN")
        d = example("original")
        d.pop("curves")
        self.assertEqual(verify(d, [])["status"], "UNKNOWN")
        d = example("original")
        d["curves"]["f"]["interval"] = ["0", "0"]
        self.assertEqual(verify(d, [])["status"], "UNKNOWN")

    def test_nonunit_interval(self):
        d = example("original")
        d["curves"] = {
            "Z": dict(degree=2, arg="r", start=["1", "2"], end=["9"], interval=["1", "3"])
        }
        d["steps"] = [
            "peak_abs(derivative(Z,2))=2",
            "approx(peak_abs(curvature(Z)),0.178885,0.000001)",
        ]
        self.assertEqual(verify(d, [])["status"], "VERIFIED")
        d["curves"]["Z"]["expression"] = "r^2"
        self.assertEqual(verify(d, [])["status"], "VERIFIED")
        d["curves"]["Z"]["expression"] = "r^2+(r-1)^2*(r-3)"
        self.assertEqual(verify(d, [])["status"], "UNKNOWN")

    def test_no_secret_checks(self):
        d = example("original")
        d["curves"]["f"]["check"] = "boundary"
        with self.assertRaises(ValueError):
            valid(d)
        d = example("original")
        d["curves"]["f"]["expression"] = "1/(s-0.5)"
        self.assertEqual(verify(d, [])["status"], "UNKNOWN")

    def test_parent(self):
        d = example("correct")
        child = dict(
            format="mathci/2",
            id="Child",
            title="child",
            vars=[],
            assume=[],
            let={},
            uses=[d["id"]],
            steps=["approx(peak_abs(derivative(f,2)),3.06565,0.00001)"],
        )
        self.assertEqual(verify(child, [d])["status"], "VERIFIED")
