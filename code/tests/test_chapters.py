"""The tests for the chapter programs: one program per recipe, run on its
own document.

Each program reads a raw document and turns it into the artifact the trade
asks for. These tests hold the rule the chapter states on the arithmetic
that the program checks, with no OCR engine and no network involved.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from chapters import ch19_legal as legal

OCR = """ASSURED SHORTHOLD TENANCY AGREEMENT

LANDLORD: Jane Harlow
TENANT: Marcus Field
PROPERTY: Flat 2, 14 Larkin Road, Bristol BS5 0QT
TERM: 12 months from 1 September 2026
RENT: GBP 1,150.00 per calendar month, payable in advance
DEPOSIT: GBP 1,326.92, five weeks' rent, held in a deposit scheme
NOTICE: two months' written notice by the tenant, not before 1 March 2027
"""


class TestLease(unittest.TestCase):
    """The scan becomes terms, and the terms are checked."""

    def test_the_terms_come_out_of_the_ocr_text(self):
        t, missing = legal.parse(OCR)
        self.assertEqual(missing, [])
        self.assertEqual(t["landlord"], "Jane Harlow")
        self.assertEqual(t["deposit"], 1326.92)
        self.assertEqual(t["weeks"], 5)
        self.assertEqual(t["notice"], 2)
        self.assertEqual(t["end"].isoformat(), "2027-08-31")

    def test_the_shipped_lease_passes(self):
        t, _ = legal.parse(OCR)
        self.assertEqual(legal.check_lease(t), [])

    def test_a_deposit_off_the_five_weeks_fails(self):
        t, _ = legal.parse(OCR)
        t["deposit"] = 1400.00
        self.assertTrue(any("does not tie" in p for p in legal.check_lease(t)))

    def test_notice_that_ends_after_the_term_fails(self):
        t, _ = legal.parse(OCR)
        t["not_before"] = legal.day_of("1 August 2027")
        self.assertTrue(any("after the term" in p for p in legal.check_lease(t)))

    def test_a_missing_label_is_named(self):
        _, missing = legal.parse("TERM: 12 months from 1 September 2026\n")
        self.assertIn("deposit", missing)
        self.assertIn("notice", missing)

    def test_months_are_added_and_clamped(self):
        self.assertEqual(legal.add_months(legal.day_of("31 January 2026"), 1).isoformat(),
                         "2026-02-28")


class TestMatter(unittest.TestCase):
    """The money a matter is quoted from."""

    def test_the_shipped_matter_passes(self):
        self.assertEqual(legal.check_matter(legal.TASKS, legal.CONSENT), [])

    def test_a_drafted_task_without_review_fails(self):
        problems = legal.check_matter([("chronology", 150, 60, 0)], 15)
        self.assertTrue(any("never reviewed" in p for p in problems))

    def test_no_consent_fails(self):
        self.assertTrue(any("consent" in p
                            for p in legal.check_matter(legal.TASKS, 0)))

    def test_a_matter_longer_than_by_hand_fails(self):
        self.assertTrue(any("longer" in p
                            for p in legal.check_matter([("draft", 60, 90, 30)], 15)))

    def test_the_arithmetic_is_the_recipe(self):
        m = legal.minutes(legal.TASKS, legal.CONSENT)
        self.assertEqual(m["alone"], 495)
        self.assertEqual(m["total"], 350)
        self.assertEqual(m["review"], 170)


if __name__ == "__main__":
    unittest.main()
