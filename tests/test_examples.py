"""Documented worked examples must reproduce their stated outputs.

Mirrors docs/examples/01..03; offline, stdlib only.
"""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from analog_agent_skills.checkers import pn_to_jitter, spur_mask_check, adpll_fom
from analog_agent_skills.cli import _read_csv

ROOT = pathlib.Path(__file__).parents[1]

class TestWorkedExamples(unittest.TestCase):
    def test_example1_jitter(self):
        r = pn_to_jitter(_read_csv(str(ROOT / "examples/pn_sample.csv")), 1e4, 1e7, 3.6e9)
        self.assertAlmostEqual(r["rms_jitter_fs"], 64.02, delta=0.1)
        self.assertAlmostEqual(r["integrated_dbc"], -59.79, delta=0.05)
        self.assertEqual(r["band_hz"], [1e4, 1e7])

    def test_example2_spur_mask(self):
        spurs = _read_csv(str(ROOT / "examples/spurs_sample.csv"))
        strict = spur_mask_check(spurs, -50)
        self.assertEqual(strict["verdict"], "fail")
        self.assertEqual(strict["worst_spur"]["margin_db"], -1.1)
        relaxed = spur_mask_check(spurs, -45)
        self.assertEqual(relaxed["verdict"], "pass")
        self.assertEqual(relaxed["worst_spur"]["margin_db"], 3.9)

    def test_example3_fom(self):
        r = adpll_fom(111e-15, 5e-3, ref_hz=40e6)
        self.assertAlmostEqual(r["fom_db"], -252.10, delta=0.01)
        self.assertEqual(r["ref_hz"], 40e6)

if __name__ == "__main__":
    unittest.main()
