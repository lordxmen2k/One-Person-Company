"""The tests for the command line and the two API shapes.

The CLI tests run entirely against the stand-in: no account, no key, no
network beyond localhost. They check the things a reader is promised:
that a brief with no marker in it gets the canned artifact for the
worked job, that the artifact is written as JSON, that the ledger is
appended to, and that the same client speaks both API shapes.
"""

import contextlib
import io
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agentkit
import opc
import recipes
import stub_server

ROOT = pathlib.Path(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
BRIEF = ROOT / "examples" / "larkspur" / "brief.txt"


class TestCannedAnswer(unittest.TestCase):
    """A request for the scope schema gets the worked job's scope, with
    no [stub:...] marker anywhere near the brief."""

    def setUp(self):
        self.server, self.thread, self.base = stub_server.serve(0)
        self.tmp = tempfile.mkdtemp()
        self.ledger = agentkit.Ledger(os.path.join(self.tmp, "ledger.jsonl"))
        self.client = agentkit.Client(self.base, "stub-model", api_key="t")

    def tearDown(self):
        self.server.shutdown()

    def test_a_brief_without_a_marker_gets_the_canned_scope(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        BRIEF.read_text(encoding="utf-8"))
        self.assertTrue(out["passed"], out["verdict"])
        self.assertIn("Larkspur", out["result"]["summary"])
        self.assertEqual(out["result"]["estimate_days"], 4)
        self.assertGreater(out["cost"]["input_tokens"], 120)


class TestAnthropicShape(unittest.TestCase):
    """The same client and the same recipes work over the Messages API."""

    def setUp(self):
        self.server, self.thread, self.base = stub_server.serve(0)
        self.tmp = tempfile.mkdtemp()
        self.ledger = agentkit.Ledger(os.path.join(self.tmp, "ledger.jsonl"))
        self.client = agentkit.Client(self.base, "claude-sonnet-5-5",
                                      api_key="t", style="anthropic")

    def tearDown(self):
        self.server.shutdown()

    def test_text_comes_back_in_the_chat_shape(self):
        reply = self.client.text([{"role": "user",
                                   "content": "Reply with the single word: ready."},
                                  {"role": "system", "content": "be brief"}])
        self.assertEqual(reply.strip(), "ready")
        self.assertEqual(self.client.meter.receipt()["calls"], 1)

    def test_a_structured_recipe_returns_the_canned_scope(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        BRIEF.read_text(encoding="utf-8"))
        self.assertTrue(out["passed"], out["verdict"])
        self.assertIn("Larkspur", out["result"]["summary"])


class TestCli(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ledger = os.path.join(self.tmp, "ledger.jsonl")

    def run_cli(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = opc.main(["--offline", "--ledger", self.ledger] + list(argv))
        return code, buf.getvalue()

    def test_scope_writes_the_artifact_and_ledger(self):
        out = os.path.join(self.tmp, "scope.json")
        code, text = self.run_cli("scope", str(BRIEF), "--out", out)
        self.assertEqual(code, 0, text)
        self.assertIn("check    passed", text)
        self.assertIn("Larkspur", text)
        artifact = json.loads(pathlib.Path(out).read_text(encoding="utf-8"))
        self.assertEqual(artifact["estimate_days"], 4)
        rows = agentkit.Ledger(self.ledger).read()
        kinds = [r["kind"] for r in rows]
        self.assertIn("task.end", kinds)
        self.assertEqual(kinds.count("task.step"), 1)

    def test_check_reports_ready(self):
        code, text = self.run_cli("check")
        self.assertEqual(code, 0, text)
        self.assertIn("ready", text)

    def test_price_puts_a_token_count_against_every_profile(self):
        code, text = self.run_cli("price", "2346", "1459")
        self.assertEqual(code, 0, text)
        self.assertIn("2,346 in", text)
        self.assertIn("$0.0193", text)   # Claude Sonnet 5.5
        self.assertIn("$0.0000", text)   # the local rows
        self.assertIn("anthropic-sonnet", text)

    def test_ledger_and_cost_read_the_file_back(self):
        self.run_cli("scope", str(BRIEF))
        code, text = self.run_cli("ledger")
        self.assertEqual(code, 0)
        self.assertIn("task.end", text)
        code, text = self.run_cli("cost")
        self.assertIn("ledger lines", text)


class TestEngineProfiles(unittest.TestCase):
    """A profile the book prices but does not wire says so, and the same
    usage is priced at the provider's list price when one is chosen."""

    def run_cli(self, argv, env):
        full = dict(os.environ)
        full.update(env)
        return subprocess.run(
            [sys.executable, str(ROOT / "code" / "opc.py")] + argv,
            capture_output=True, text=True, env=full, cwd=str(ROOT))

    def test_a_profile_with_no_client_wiring_says_so(self):
        r = self.run_cli(["check"], {"OPC_PROFILE": "google-neon",
                                      "OPC_API_KEY": ""})
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("no client wiring", r.stdout + r.stderr)

    def test_the_same_usage_is_priced_at_the_profile_rate(self):
        tmp = tempfile.mkdtemp()
        r = self.run_cli(["--offline", "--ledger",
                          os.path.join(tmp, "ledger.jsonl"), "check"],
                         {"OPC_PROFILE": "anthropic-sonnet"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("$0.0008", r.stdout)
        self.assertIn("$2.00 in / $10.00 out", r.stdout)


if __name__ == "__main__":
    unittest.main()
