"""Offline tests: python -m unittest discover -s tests -v  (no deps)."""
import json
import os
import pathlib
import subprocess
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from analog_agent_skills.verify_claims import verify  # noqa: E402


def claim(**kw):
    base = {"id": "c", "type": "general", "statement": "s", "confidential": False,
            "sources": [{"id": "a", "tier": "L3_probe"}, {"id": "b", "tier": "L2_rag"}]}
    base.update(kw)
    return base


class TestVerifyClaims(unittest.TestCase):
    def test_two_strong_sources_pass(self):
        self.assertEqual(verify([claim()])[0]["verdict"], "PASS")

    def test_single_source_fails(self):
        r = verify([claim(sources=[{"id": "a", "tier": "L2_rag"}])])[0]
        self.assertEqual(r["verdict"], "FAIL")
        self.assertIn("insufficient_sources", r["violations"])

    def test_weak_sources_do_not_count(self):
        r = verify([claim(sources=[{"id": "a", "tier": "L0_text"},
                                    {"id": "b", "tier": "L1_weak"}])])[0]
        self.assertIn("insufficient_strong_sources", r["violations"])

    def test_version_claim_needs_probe_or_exec(self):
        r = verify([claim(type="version",
                           sources=[{"id": "a", "tier": "L2_rag"},
                                    {"id": "b", "tier": "L2_rag"}])])[0]
        self.assertIn("version_requires_probe_or_exec", r["violations"])

    def test_contradicting_source_fails(self):
        r = verify([claim(type="version",
                           sources=[{"id": "a", "tier": "L3_probe",
                                     "contradicts_probe": True},
                                    {"id": "b", "tier": "L2_rag"}])])[0]
        self.assertEqual(r["verdict"], "FAIL")

    def test_signoff_requires_local_exec_not_sandbox(self):
        r = verify([claim(type="signoff",
                           sources=[{"id": "a", "tier": "L4_exec",
                                     "execution_env": "remote_sandbox"},
                                    {"id": "b", "tier": "L3_probe"}])])[0]
        self.assertIn("signoff_requires_local_exec", r["violations"])

    def test_signoff_local_passes(self):
        r = verify([claim(type="signoff",
                           sources=[{"id": "a", "tier": "L4_exec",
                                     "execution_env": "local"},
                                    {"id": "b", "tier": "L3_probe"}])])[0]
        self.assertEqual(r["verdict"], "PASS")

    def test_confidential_public_share_blocked(self):
        r = verify([claim(confidential=True, share_scope="public")])[0]
        self.assertEqual(r["verdict"], "BLOCK")

    def test_confidential_unverified_upload_blocked(self):
        r = verify([claim(confidential=True, upload_dest="somewhere",
                           dest_verified=False)])[0]
        self.assertEqual(r["verdict"], "BLOCK")

    def test_malformed_input_rejected(self):
        with self.assertRaises(ValueError):
            verify([{"id": "x"}])
        with self.assertRaises(ValueError):
            verify("not a list")

    def test_sample_file_passes_via_cli(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        env = dict(os.environ, PYTHONPATH=str(root / "src"))
        out = subprocess.run(
            [sys.executable, "-m", "analog_agent_skills.verify_claims",
             str(root / "examples" / "claims_sample.json")],
            capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertTrue(all(r["verdict"] == "PASS"
                            for r in json.loads(out.stdout)["results"]))


if __name__ == "__main__":
    unittest.main()
