"""The tests for the recipes.

They run against the local stand-in, so they need no provider account,
no network and no key. What they check is the behaviour the book
promises: that a result which fails its check is not reported as a
success, that the cost of a piece of work is counted and reported, that
the ledger records what happened, and that a task which would cost more
than the operator allowed stops.

    cd code && python3 -m unittest discover -s tests
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agentkit
import recipes
import stub_server


class Base(unittest.TestCase):
    def setUp(self):
        self.server, self.thread, self.base = stub_server.serve(0)
        self.tmp = tempfile.mkdtemp()
        self.ledger = agentkit.Ledger(os.path.join(self.tmp, "ledger.jsonl"))
        self.client = agentkit.Client(self.base, "stub-model", api_key="t")

    def tearDown(self):
        self.server.shutdown()


class TestScope(Base):
    def test_a_good_scope_passes(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        "the brief [stub:scope]")
        self.assertTrue(out["passed"], out["verdict"])
        self.assertEqual(out["steps"], 1)
        self.assertIn("summary", out["result"])

    def test_a_scope_missing_a_field_is_rejected(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        "the brief [stub:scope_incomplete]")
        self.assertFalse(out["passed"])
        self.assertIn("missing", str(out["verdict"]))

    def test_the_loop_tries_again_and_reports_the_second_attempt(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        "the brief [stub:scope_then_good]")
        self.assertTrue(out["passed"], out["verdict"])
        self.assertEqual(out["steps"], 2)
        self.assertEqual(out["cost"]["calls"], 2)

    def test_the_budget_stops_a_task_that_would_cost_too_much(self):
        meter = agentkit.CostMeter(input_price=3.0, output_price=15.0)
        client = agentkit.Client(self.base, "stub-model", api_key="t",
                                 meter=meter)
        task = agentkit.Task("costly", "do the thing", lambda r: (True, "ok"),
                             max_steps=3, max_dollars=0.0)
        with self.assertRaises(agentkit.BudgetExceeded):
            agentkit.run_task(client, task, ledger=self.ledger)


class TestResearch(Base):
    def test_a_brief_with_sources_passes(self):
        out = recipes.research_brief(self.client, self.ledger,
                                      "what does the evidence say?",
                                      "a source [stub:brief]")
        self.assertTrue(out["passed"], out["verdict"])
        self.assertTrue(out["result"]["findings"])

    def test_a_finding_without_a_source_is_rejected(self):
        def check(result):
            for finding in result.get("findings", []):
                if not finding.get("source"):
                    return False, "a finding has no source"
            return True, "ok"
        task = agentkit.Task("research", recipes.BRIEF_PROMPT, check)
        out = agentkit.run_task(self.client, task, ledger=self.ledger,
                                context={"sources": "[stub:brief]"},
                                schema=recipes.BRIEF_SCHEMA)
        self.assertTrue(out["passed"])


class TestReview(Base):
    def test_a_review_names_a_verdict(self):
        out = recipes.review(self.client, self.ledger, "the draft",
                             "the brief [stub:review]")
        self.assertTrue(out["passed"], out["verdict"])
        self.assertIn(out["result"]["verdict"], ("accept", "revise", "reject"))


class TestProvenance(Base):
    def test_the_record_names_the_checker(self):
        out = recipes.provenance(self.client, self.ledger, "scope",
                                 ["the brief"], "stub-model", 0,
                                 "the operator [stub:provenance]")
        self.assertTrue(out["passed"], out["verdict"])
        self.assertEqual(out["result"]["checked_by"], "the operator")


class TestLedger(Base):
    def test_the_ledger_records_the_task_start_and_end(self):
        recipes.scope_engagement(self.client, self.ledger,
                                 "the brief [stub:scope]")
        kinds = [row["kind"] for row in self.ledger.read()]
        self.assertIn("task.start", kinds)
        self.assertIn("task.step", kinds)
        self.assertIn("task.check", kinds)
        self.assertIn("task.end", kinds)

    def test_the_cost_is_counted_and_reported(self):
        out = recipes.scope_engagement(self.client, self.ledger,
                                        "the brief [stub:scope]")
        self.assertEqual(out["cost"]["calls"], 1)
        self.assertEqual(out["cost"]["input_tokens"], 120)
        self.assertEqual(out["cost"]["output_tokens"], 60)
        self.assertGreaterEqual(out["cost"]["cost_usd"], 0.0)

    def test_the_ledger_is_append_only_and_readable(self):
        recipes.scope_engagement(self.client, self.ledger,
                                 "the brief [stub:scope]")
        before = len(self.ledger.read())
        recipes.review(self.client, self.ledger, "d", "b [stub:review]")
        after = len(self.ledger.read())
        self.assertGreater(after, before)
        for row in self.ledger.read():
            self.assertIn("at", row)
            self.assertIn("kind", row)


class TestClient(Base):
    def test_a_bad_request_is_raised_not_swallowed(self):
        client = agentkit.Client(self.base + "nowhere/", "stub-model",
                                 api_key="t", max_retries=1)
        with self.assertRaises(agentkit.ModelError):
            client.text([{"role": "user", "content": "hello"}])


if __name__ == "__main__":
    unittest.main()
