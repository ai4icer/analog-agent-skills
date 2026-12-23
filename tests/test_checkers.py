"""Offline tests: python -m unittest discover -s tests -v  (no deps)."""
import io, json, math, pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from analog_agent_skills.checkers import pn_to_jitter, spur_mask_check, adpll_fom
from analog_agent_skills.cli import main as cli_main
from analog_agent_skills.mcp_server import handle

class TestCheckers(unittest.TestCase):
    def test_flat_pn(self):
        # flat -120 dBc/Hz, 10k-10M, carrier 3.6G: var=2*1e-12*~1e7=2e-5 rad2
        r = pn_to_jitter([(1e4, -120), (1e7, -120)], 1e4, 1e7, 3.6e9)
        expect = math.sqrt(1e-12 * (1e7 - 1e4) * 2) / (2 * math.pi * 3.6e9) * 1e15
        self.assertLess(abs(r["rms_jitter_fs"] - expect) / expect, 0.02)
        self.assertEqual(r["band_hz"], [1e4, 1e7])

    def test_pn_validation(self):
        for pts, lo, hi in [([(1e4, -120)], 1e4, 1e7),                      # <2 points
                            ([(1e4, -120), (1e4, -121)], 1e4, 1e7),          # duplicate offset
                            ([(0, -120), (1e7, -120)], 1e4, 1e7),            # non-positive offset
                            ([(1e4, -120), (1e7, -120)], 1e7, 1e4)]:         # inverted band
            with self.assertRaises(ValueError):
                pn_to_jitter(pts, lo, hi, 3.6e9)

    def test_spur(self):
        self.assertEqual(spur_mask_check([(4e7, -48.9)], -50)["verdict"], "fail")
        r = spur_mask_check([(4e7, -55)], -50)
        self.assertEqual((r["verdict"], r["worst_spur"]["margin_db"]), ("pass", 5.0))
        self.assertEqual(spur_mask_check([], -50)["verdict"], "pass")
        with self.assertRaises(ValueError):
            spur_mask_check([(-1, -55)], -50)

    def test_fom(self):
        r = adpll_fom(111e-15, 5e-3)
        self.assertTrue(-255 < r["fom_db"] < -240, r)
        self.assertEqual(adpll_fom(111e-15, 5e-3, ref_hz=40e6)["ref_hz"], 40e6)
        with self.assertRaises(ValueError):
            adpll_fom(0, 5e-3)

    def test_cli_header_csv_and_errors(self):
        with tempfile.TemporaryDirectory() as d:
            csv_path = pathlib.Path(d) / "pn.csv"
            csv_path.write_text("offset_hz,dbc_per_hz\n10000,-120\n10000000,-120\n")
            out = io.StringIO()
            old = sys.stdout; sys.stdout = out
            try:
                rc = cli_main(["pn2jitter", "--csv", str(csv_path), "--carrier", "3.6e9"])
                bad = cli_main(["pn2jitter", "--csv", str(csv_path), "--carrier", "-1"])
            finally:
                sys.stdout = old
            self.assertEqual(rc, 0)
            self.assertGreater(json.loads(out.getvalue())["rms_jitter_fs"], 0)
            self.assertEqual(bad, 2)  # clean error, no traceback

    def test_mcp_roundtrip(self):
        init = handle({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["result"]["serverInfo"]["name"], "analog-agent-skills")
        tools = handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual([t["name"] for t in tools["result"]["tools"]],
                         ["pn_to_jitter", "spur_mask_check", "adpll_fom"])
        call = handle({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                       "params": {"name": "spur_mask_check",
                                  "arguments": {"spurs": [[4e7, -48.9]], "mask_dbc": -50}}})
        self.assertEqual(call["result"]["structuredContent"]["verdict"], "fail")
        bad = handle({"jsonrpc": "2.0", "id": 4, "method": "tools/call",
                      "params": {"name": "adpll_fom", "arguments": {"rms_jitter_s": 0, "power_w": 5e-3}}})
        self.assertTrue(bad["result"]["isError"])
        self.assertIsNone(handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))

    def test_mcp_malformed_requests_do_not_crash(self):
        # Non-object request / params / arguments used to raise
        # AttributeError and kill the stdio server loop.
        self.assertEqual(handle([1, 2])["error"]["code"], -32600)
        self.assertEqual(handle("ping")["error"]["code"], -32600)
        bad_params = handle({"jsonrpc": "2.0", "id": 5, "method": "tools/call",
                             "params": [1]})
        self.assertEqual(bad_params["error"]["code"], -32602)
        bad_args = handle({"jsonrpc": "2.0", "id": 6, "method": "tools/call",
                           "params": {"name": "adpll_fom", "arguments": [1]}})
        self.assertEqual(bad_args["error"]["code"], -32602)
        # Server still answers after the malformed requests.
        self.assertEqual(handle({"jsonrpc": "2.0", "id": 7,
                                 "method": "ping"})["result"], {})

    def test_cli_csv_strictness(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "x.csv"
            # Half-numeric first row is bad data, not a header to drop.
            p.write_text("10000,abc\n10000000,-120\n")
            self.assertEqual(
                cli_main(["pn2jitter", "--csv", str(p), "--carrier", "3.6e9"]), 2)
            # Extra columns are rejected instead of silently ignored.
            p.write_text("10000,-120,999\n10000000,-120,888\n")
            self.assertEqual(
                cli_main(["pn2jitter", "--csv", str(p), "--carrier", "3.6e9"]), 2)
            # Header + trailing comma + blank line still work.
            p.write_text("offset_hz,dbc_per_hz\n\n10000,-120,\n10000000,-120\n")
            out = io.StringIO(); old = sys.stdout; sys.stdout = out
            try:
                rc = cli_main(["pn2jitter", "--csv", str(p), "--carrier", "3.6e9"])
            finally:
                sys.stdout = old
            self.assertEqual(rc, 0)

if __name__ == "__main__":
    unittest.main()
