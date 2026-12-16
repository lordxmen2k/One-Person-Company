"""The tests for the chapter programs: one program per recipe, run on its
own document.

Each program reads a raw document and turns it into the artifact the trade
asks for. These tests hold the rule the chapter states on the arithmetic
that the program checks, with no OCR engine and no network involved.
"""

import os
import pathlib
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


from chapters import ch20_accounting as acct

INVOICE = """HARLOW BUILDING SUPPLIES LTD
Invoice 4471 - 12 November 2026
VAT registration GB 284 6193 07

DESCRIPTION QTY UNIT AMOUNT
Timber 47x100 C16 3.6m 12 8.40 100.80
Plasterboard 2400x1200 12.5mm 20 6.15 123.00
Insulation roll 100mm 4 24.50 98.00
Screws 4x40 box of 1000 2 9.75 19.50
Delivery 1 35.00 35.00
NET 376.30
VAT at 20 per cent 75.26
TOTAL 451.56
"""


class TestInvoice(unittest.TestCase):
    """The scan becomes lines, the lines are checked, and the entry balances."""

    def setUp(self):
        self.inv = acct.parse(INVOICE)

    def test_an_invoice_is_parsed_line_by_line(self):
        self.assertEqual(self.inv["missing"], [])
        self.assertEqual(self.inv["number"], "4471")
        self.assertEqual(len(self.inv["items"]), 5)
        self.assertEqual(self.inv["net"], 376.30)
        self.assertEqual(self.inv["vat_rate"], 20)

    def test_the_shipped_invoice_passes(self):
        self.assertEqual(acct.check_invoice(self.inv), [])

    def test_a_line_that_is_not_quantity_times_unit_fails(self):
        self.inv["items"].append(("Membrane roll", 3, 12.00, 40.00))
        self.assertTrue(any("Membrane roll" in p
                            for p in acct.check_invoice(self.inv)))

    def test_a_net_that_does_not_match_the_lines_fails(self):
        self.inv["net"] = 380.00
        self.assertTrue(any("net" in p for p in acct.check_invoice(self.inv)))

    def test_vat_at_the_wrong_rate_fails(self):
        self.inv["vat"] = 90.00
        self.assertTrue(any("VAT" in p for p in acct.check_invoice(self.inv)))

    def test_the_journal_balances(self):
        rows = acct.journal(self.inv)
        dr = sum(r[1] for r in rows if r[2] == "Dr")
        cr = sum(r[1] for r in rows if r[2] == "Cr")
        self.assertAlmostEqual(dr, cr, places=2)
        self.assertAlmostEqual(dr, 451.56, places=2)

    def test_a_document_with_no_review_fails_the_retainer(self):
        acct.REVIEW = 0
        try:
            p = acct.priced(140, 60, 450.00, 0.002)
        finally:
            acct.REVIEW = 2
        self.assertTrue(p["problems"])

    def test_the_month_is_the_workers_minutes(self):
        p = acct.priced(140, 60, 450.00, 0.002)
        self.assertEqual(p["hand"], 840)
        self.assertEqual(p["with_it"], 420)
        self.assertAlmostEqual(p["clients"][0], 4.2857, places=3)


from chapters import ch21_software as sw
from chapters import ch22_creative as cr
from chapters import ch23_education as ed
from chapters import ch24_journalism as jo
from chapters import ch25_health as he
from chapters import ch26_commerce as co
from chapters import ch27_recruitment as rc
from chapters import ch28_trades as tr

TICKET = "SUPPORT TICKET 2318\nEXPECTED: 119.99\nACTUAL: 120.00\nTOTALS ARE ONE PENNY HIGH ON LINES WITH VAT\n"
BRIEF = """BRIEF: WINTER CAMPAIGN
Received: 6 January 2027
Deadline: 20 January 2027
DELIVERABLES: 6 social posts, 2 print adverts, 1 landing page hero
USAGE: UK social and print, 12 months
REVISIONS: 2 rounds included
BUDGET: GBP 3,200
"""
PAPER = """PHYSICS 1
Time allowed: 45 minutes
Total marks: 10
1. A car travels 120 m in 8 s. Calculate its speed. (4)
2. Define acceleration and give its unit. (6)
"""
RELEASE = """PRESS RELEASE
12 January 2027

HEADLINE OF THE RELEASE

"Bath has been our best market," said Jane Harlow, the managing director.
Revenue rose 18 per cent in the year to September 2026, the company said.
"""
LETTER = """WESTGATE PRACTICE
Date of letter: 8 January 2027
Patient reference: WG-449120
Appointment: Tuesday 26 January 2027 at 09:40
Clinic: Diabetic review, Room 3
Please bring: a list of current medicines.
If you cannot attend, telephone 0117 496 0555 at least 48 hours before.
A follow-up is due 6 months after this appointment.
"""
ORDER = """NORTHGATE SUPPLY
ITEM COST RETAIL STOCK
Oak shelf 900mm 18.40 39.00 12
Slate coaster set 6.20 14.00 40
ORDER 8842 - placed 9 January 2027
Lines: 2 Oak shelf 900mm, 5 Slate coaster set
"""
CV = """CURRICULUM VITAE
Priya Nair
EXPERIENCE
2019 - present   Senior operations supervisor, Harlow Logistics
2016 - 2019      Operations supervisor, Severn Freight
SKILLS
stock systems, rota planning, forklift
"""
SCHEDULE = """HARLOW BUILDING LTD
Date: 9 January 2027
ITEM QTY RATE AMOUNT
Excavation for footings 18 42.00 756.00
Concrete footings 6 95.00 570.00
TOTAL 1326.00
Day rate 320.00 days 2
"""


class TestSoftwareTicket(unittest.TestCase):
    def test_the_ticket_is_parsed(self):
        t = sw.parse(TICKET)
        self.assertEqual(t["number"], "2318")
        self.assertEqual(t["expected"], 119.99)
        self.assertEqual(t["actual"], 120.00)

    def test_the_buggy_code_reproduces_and_the_patch_fixes(self):
        here = pathlib.Path(__file__).resolve().parents[2]
        rows = sw.rows_of(here / "examples" / "software" / "lines.csv")
        self.assertEqual(sw.run_total(sw.module_of(here / "examples" / "software" / "billing.py"), rows), 120.00)
        self.assertEqual(sw.run_total(sw.module_of(here / "examples" / "software" / "billing_fix.py"), rows), 119.99)


class TestCreativeBrief(unittest.TestCase):
    def test_the_brief_is_parsed(self):
        b = cr.parse(BRIEF)
        self.assertEqual(b["items"], {"social": 6, "print": 2, "hero": 1})
        self.assertEqual(b["budget"], 3200.0)
        self.assertEqual(b["revisions"], 2)

    def test_ten_working_days_passes_and_fewer_fails(self):
        b = cr.parse(BRIEF)
        self.assertEqual(cr.check_brief(b), [])
        b["deadline"] = cr.parse(BRIEF)["received"]
        self.assertTrue(any("working days" in p for p in cr.check_brief(b)))

    def test_the_review_minutes_are_in_the_quote(self):
        p = cr.priced(cr.parse(BRIEF))
        self.assertEqual(p["hand"], 870)
        self.assertEqual(p["with_it"], 500)


class TestEducationPaper(unittest.TestCase):
    def test_the_paper_is_parsed_and_passes(self):
        p = ed.parse(PAPER)
        self.assertEqual(len(p["questions"]), 2)
        self.assertEqual(ed.check_paper(p), [])

    def test_marks_that_do_not_add_up_fail(self):
        p = ed.parse(PAPER)
        p["total"] = 12
        self.assertTrue(any("add to" in x for x in ed.check_paper(p)))

    def test_a_gap_in_the_numbering_fails(self):
        p = ed.parse(PAPER)
        p["questions"][1] = (3, "x", 6)
        self.assertTrue(any("number" in x for x in ed.check_paper(p)))


class TestJournalismRelease(unittest.TestCase):
    def test_the_release_passes(self):
        d = jo.parse(RELEASE)
        self.assertEqual(jo.check_release(d), [])

    def test_a_percentage_without_attribution_fails(self):
        d = jo.parse(RELEASE.replace(", the company said", ""))
        self.assertTrue(any("percentage" in x for x in jo.check_release(d)))

    def test_the_review_share_is_the_fixing_time(self):
        p = jo.priced(60, 450.0, 0.04)
        self.assertAlmostEqual(p["review_share"], 90 / 150.0, places=2)


class TestHealthLetter(unittest.TestCase):
    def test_the_letter_is_parsed(self):
        d = he.parse(LETTER)
        self.assertEqual(d["reference"], "WG-449120")
        self.assertEqual(d["notice"], 48)
        self.assertEqual(d["follow_up"], 6)

    def test_an_appointment_before_the_letter_fails(self):
        d = he.parse(LETTER)
        d["written"] = d["when"][0]
        self.assertTrue(any("after the letter" in x for x in he.check_letter(d)))

    def test_short_notice_fails(self):
        d = he.parse(LETTER)
        d["notice"] = 24
        self.assertTrue(any("48 hours" in x for x in he.check_letter(d)))


class TestCommerceOrder(unittest.TestCase):
    def test_the_order_matches_the_price_list(self):
        d = co.parse(ORDER)
        lines, problems = co.match(d)
        self.assertEqual(problems, [])
        self.assertEqual(sum(l["count"] for l in lines), 7)

    def test_an_item_off_the_list_fails(self):
        d = co.parse(ORDER.replace("5 Slate coaster set", "5 Slate teapot"))
        _, problems = co.match(d)
        self.assertTrue(any("not on the price list" in p for p in problems))

    def test_more_than_the_stock_fails(self):
        d = co.parse(ORDER.replace("2 Oak shelf 900mm", "20 Oak shelf 900mm"))
        _, problems = co.match(d)
        self.assertTrue(any("stock" in p for p in problems))


class TestRecruitmentCV(unittest.TestCase):
    def test_the_cv_is_parsed_and_the_rows_add_up(self):
        d = rc.parse(CV)
        total, problems = rc.years(d["rows"])
        self.assertEqual(problems, [])
        self.assertEqual(total, 11)

    def test_overlapping_rows_fail(self):
        _, problems = rc.years([(2014, 2018, "a"), (2016, 2020, "b")])
        self.assertTrue(any("overlap" in p for p in problems))

    def test_the_score_against_the_spec(self):
        d = rc.parse(CV)
        s = rc.score(d, rc.SPEC, 11)
        self.assertTrue(s["years_ok"])
        self.assertGreaterEqual(len(s["hits"]), 2)


class TestTradesSchedule(unittest.TestCase):
    def test_the_schedule_passes(self):
        d = tr.parse(SCHEDULE)
        self.assertEqual(tr.check_schedule(d), [])
        self.assertEqual(d["total"], 1326.0)

    def test_a_line_that_is_not_quantity_times_rate_fails(self):
        d = tr.parse(SCHEDULE)
        d["lines"][0] = ("Excavation", 18, 42.00, 800.00)
        self.assertTrue(any("Excavation" in p for p in tr.check_schedule(d)))

    def test_a_quote_that_does_not_cover_its_costs_fails(self):
        d = tr.parse(SCHEDULE)
        d["total"] = 1000.00
        self.assertTrue(any("covers" in p or "add to" in p for p in tr.check_schedule(d)))


if __name__ == "__main__":
    unittest.main()
