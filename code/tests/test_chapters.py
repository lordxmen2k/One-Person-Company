"""The tests for the chapter programs: one program per recipe, run on its
own document.

Each program reads a raw document and turns it into the artifact the trade
asks for. These tests hold the rule the chapter states on the arithmetic
that the program checks, with no OCR engine and no network involved.
"""

import datetime
import os
import pathlib
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "chapters"))

from chapters import ch01_firm as firm
from chapters import ch02_price as price
from chapters import ch03_ledger as ledger
from chapters import ch04_ownership as ownership
from chapters import ch05_shape as shape
from chapters import ch06_ninety as ninety
from chapters import ch07_engine as engine
from chapters import ch08_finding as finding
from chapters import ch09_scoping as scoping
from chapters import ch10_proposal as proposal
from chapters import ch11_sources as sources
from chapters import ch12_production as production
from chapters import ch13_verdict as verdict
from chapters import ch14_record as record
from chapters import ch15_handover as handover
from chapters import ch16_cash as cash
from chapters import ch17_renewal as renewal
from chapters import ch18_register as register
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



PROSPECTS = """PROSPECT LIST - January 2027

FIRM SECTOR STAFF BUDGET FIT
Harlow Logistics haulage 48 1200 warm
Severn Freight haulage 120 900 cold
Larkin & Sons building 14 1500 warm
Northgate Supply retail 6 600 cold
Avonmouth Care care 34 1100 warm
Harlow Building building 2 400 cold
"""


class TestProspects(unittest.TestCase):
    """The list becomes rows, the rows become a band, the band becomes a month."""

    def test_the_rows_come_out_of_the_ocr_text(self):
        d = finding.parse(PROSPECTS)
        self.assertEqual(d["missing"], [])
        self.assertEqual(len(d["rows"]), 6)
        self.assertEqual(d["rows"][0], {"firm": "Harlow Logistics", "sector": "haulage",
                                        "staff": 48, "budget": 1200.0, "fit": "warm"})

    def test_a_firm_name_may_hold_spaces(self):
        d = finding.parse(PROSPECTS)
        self.assertEqual(d["rows"][4]["firm"], "Avonmouth Care")
        self.assertEqual(d["rows"][5]["firm"], "Harlow Building")

    def test_the_shipped_list_passes(self):
        self.assertEqual(finding.check(finding.parse(PROSPECTS)), [])

    def test_the_band_keeps_three_of_the_six(self):
        d = finding.parse(PROSPECTS)
        self.assertEqual([r["firm"] for r in d["rows"] if finding.in_band(r)],
                         ["Harlow Logistics", "Larkin & Sons", "Avonmouth Care"])

    def test_a_row_that_lost_its_fit_word_is_named(self):
        d = finding.parse("Harlow Logistics haulage 48 1200\n")
        self.assertEqual(d["rows"], [])
        self.assertTrue(d["missing"])

    def test_an_unknown_fit_word_fails(self):
        d = finding.parse(PROSPECTS.replace("1200 warm", "1200 hold"))
        self.assertTrue(any("no fit word" in p for p in finding.check(d)))

    def test_a_list_with_no_firm_in_the_band_fails(self):
        d = finding.parse(PROSPECTS)
        for row in d["rows"]:
            row["staff"], row["budget"] = 2, 400.0
        self.assertTrue(any("no firm on the list is in the band" in p
                            for p in finding.check(d)))

    def test_the_month_pays_for_the_finding_hours(self):
        m = finding.money(30.0, 8, 30, 6.0, 900.0, 45.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["finding"], 4.0)
        self.assertEqual(m["jobs"], 3.0)
        self.assertEqual(m["finding_hours"], 12.0)
        self.assertEqual(round(m["revenue"], 2), 2700.00)
        self.assertEqual(round(m["hour"], 2), 90.00)

    def test_a_fee_under_the_floor_fails(self):
        m = finding.money(30.0, 8, 30, 6.0, 300.0, 45.0)
        self.assertEqual(round(m["hour"], 2), 30.00)
        self.assertTrue(any("under the 45.00 floor" in p for p in m["problems"]))

    def test_a_month_too_short_for_one_job_fails(self):
        m = finding.money(5.0, 8, 30, 6.0, 900.0, 45.0)
        self.assertTrue(any("does not fit" in p for p in m["problems"]))



CLIENT_BRIEF = """CLIENT BRIEF - Larkspur & Co

Received: 2 March 2027
Due: 31 March 2027
Staff: 9
Drawing: 5
Budget: GBP 1,200
Asked: four questions at Friday's meeting
"""


class TestScoping(unittest.TestCase):
    """One brief becomes the four fields and the day rate behind the estimate."""

    def brief(self, text=CLIENT_BRIEF):
        return scoping.parse(text)

    def test_the_five_facts_come_out_of_the_labels(self):
        b = self.brief()
        self.assertEqual(b["missing"], [])
        self.assertEqual(b["received"].isoformat(), "2027-03-02")
        self.assertEqual(b["due"].isoformat(), "2027-03-31")
        self.assertEqual(b["staff"], 9.0)
        self.assertEqual(b["budget"], 1200.0)
        self.assertEqual(b["asked"], "four questions at Friday's meeting")

    def test_the_window_is_counted_in_working_days(self):
        b = self.brief()
        self.assertEqual(scoping.working_days(b["received"], b["due"]), 21)

    def test_the_shipped_brief_passes(self):
        self.assertEqual(scoping.check(self.brief()), [])

    def test_a_deadline_the_days_do_not_fit_fails(self):
        b = self.brief(CLIENT_BRIEF.replace("Due: 31 March 2027", "Due: 4 March 2027"))
        self.assertTrue(any("does not fit" in p for p in scoping.check(b)))

    def test_a_budget_under_the_floor_fails(self):
        b = self.brief(CLIENT_BRIEF.replace("GBP 1,200", "GBP 800"))
        self.assertTrue(any("under the 250.00 floor" in p for p in scoping.check(b)))

    def test_a_missing_fact_is_named(self):
        b = self.brief("Staff: 9\nDrawing: 5\n")
        self.assertIn("budget", b["missing"])
        self.assertIn("due", b["missing"])

    def test_the_estimate_is_built_from_three_parts(self):
        self.assertEqual(scoping.estimate(), 4.0)

    def test_the_day_rate_and_the_day_over(self):
        m = scoping.money(1200.0, 4.0, 6.0, 250.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["rate"], 2), 300.00)
        self.assertEqual(round(m["hour"], 2), 50.00)
        self.assertEqual(round(m["over"], 2), 240.00)
        self.assertEqual(round(m["over_short"], 2), 10.00)


FEE_QUOTE = """FEE PROPOSAL - Larkspur & Co

Work: AI use policy, one page
Build: 2 days
Review: 1 day
Revisions: 1 round, 1 day
Fee: GBP 1,200
Terms: 14 days from delivery
"""


class TestProposal(unittest.TestCase):
    """One proposal becomes the day rate, the review's share and the refused discount."""

    def quote(self, text=FEE_QUOTE):
        d = proposal.parse(text)
        d["days"] = d["build"] + d["review"] + d["revisions"]
        return d

    def test_the_five_figures_come_out_of_the_labels(self):
        d = self.quote()
        self.assertEqual(d["missing"], [])
        self.assertEqual((d["build"], d["review"], d["revisions"]), (2.0, 1.0, 1.0))
        self.assertEqual(d["fee"], 1200.0)
        self.assertEqual(d["terms"], 14.0)
        self.assertEqual(d["work"], "AI use policy, one page")

    def test_the_shipped_proposal_passes(self):
        self.assertEqual(proposal.check(self.quote()), [])

    def test_days_that_disagree_with_the_scope_fail(self):
        d = self.quote(FEE_QUOTE.replace("Revisions: 1 round, 1 day", "Revisions: 0 day"))
        self.assertTrue(any("the scope states" in p for p in proposal.check(d)))

    def test_an_unpriced_review_fails(self):
        d = self.quote(FEE_QUOTE.replace("Review: 1 day", "Review: 0 day"))
        self.assertTrue(any("review" in p for p in proposal.check(d)))

    def test_a_fee_under_the_floor_fails(self):
        d = self.quote(FEE_QUOTE.replace("GBP 1,200", "GBP 800"))
        self.assertTrue(any("under the 250.00 floor" in p for p in proposal.check(d)))

    def test_the_day_rate_the_review_share_and_the_build_price(self):
        m = proposal.money(2.0, 1.0, 1.0, 1200.0, 6.0, 250.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["days"], 4.0)
        self.assertEqual(round(m["rate"], 2), 300.00)
        self.assertEqual(round(m["review_share"], 2), 0.25)
        self.assertEqual(round(m["from_build"], 2), 600.00)
        self.assertEqual(round(m["from_build_rate"], 2), 150.00)


SOURCE_CORPUS = """SOURCE LIST - Larkspur & Co

FILE: census-2026
TITLE: Business Trends and Outlook Survey
ISSUER: US Census Bureau
DATE: 2026
HELD: yes
FILE: clio-2026
TITLE: 2026 Legal Trends Report
ISSUER: Clio
DATE: 2026
HELD: yes
FILE: terminal-2026
TITLE: Terminal-Bench
ISSUER: Merrill et al.
DATE: 2026
HELD: no
"""


class TestSources(unittest.TestCase):
    """One source list becomes the held and the unheld, and the trace a memo costs."""

    def test_the_sources_come_out_of_the_labelled_blocks(self):
        d = sources.parse(SOURCE_CORPUS)
        self.assertEqual(d["missing"], [])
        self.assertEqual(len(d["sources"]), 3)
        self.assertEqual(d["sources"][0]["file"], "census-2026")
        self.assertEqual(d["sources"][0]["issuer"], "US Census Bureau")
        self.assertEqual(len(d["held"]), 2)
        self.assertEqual([s["file"] for s in d["unheld"]], ["terminal-2026"])

    def test_the_shipped_list_passes(self):
        self.assertEqual(sources.check(sources.parse(SOURCE_CORPUS)), [])

    def test_a_source_without_an_issuer_is_named(self):
        d = sources.parse(SOURCE_CORPUS.replace("ISSUER: Clio", "ISSUER:"))
        self.assertTrue(any("clio-2026 has no issuer" in p for p in sources.check(d)))

    def test_a_list_that_holds_no_full_text_fails(self):
        d = sources.parse(SOURCE_CORPUS.replace("HELD: yes", "HELD: no"))
        self.assertTrue(any("held as full text" in p for p in sources.check(d)))

    def test_the_minutes_a_memo_takes_two_ways(self):
        m = sources.money(5, 35, 12, 120, 900.0, 60.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual((m["read"], m["trace"], m["write"]), (175, 60, 120))
        self.assertEqual((m["alone"], m["brief"]), (295, 180))
        self.assertEqual(round(m["memos_alone"], 1), 12.2)
        self.assertEqual(round(m["revenue_brief"], 2), 18000.00)

    def test_a_brief_with_no_trace_is_refused(self):
        m = sources.money(5, 35, 0, 120, 900.0, 60.0)
        self.assertTrue(any("no trace" in p for p in m["problems"]))

    def test_a_brief_that_does_not_shorten_the_memo_fails(self):
        m = sources.money(5, 5, 12, 120, 900.0, 60.0)
        self.assertTrue(any("does not shorten" in p for p in m["problems"]))



DRAFT_RETURN = """DRAFT RETURN - AI use policy

Body: 980 words, 4 sections
CLAIM 1: staff use AI in email drafts
SOURCE 1: census-2026
CLAIM 2: 41 per cent of construction firms use AI
SOURCE 2: houzz-2026
Steps: 2
Spent: 0.41
"""


class TestDraftReturn(unittest.TestCase):
    """One return becomes the criterion it has to pass and the minute the draft costs."""

    def test_the_body_and_the_claims_come_out_of_the_scan(self):
        d = production.parse(DRAFT_RETURN)
        self.assertEqual(d["missing"], [])
        self.assertEqual((d["words"], d["sections"]), (980, 4))
        self.assertEqual((d["steps"], d["spent"]), (2, 0.41))
        self.assertEqual([c[1] for c in d["claims"]],
                         ["staff use AI in email drafts", "41 per cent of construction firms use AI"])
        self.assertEqual([c[2] for c in d["claims"]], ["census-2026", "houzz-2026"])

    def test_the_shipped_return_passes(self):
        self.assertEqual(production.check(production.parse(DRAFT_RETURN)), [])

    def test_a_short_body_fails(self):
        d = production.parse(DRAFT_RETURN.replace("980 words", "600 words"))
        self.assertTrue(any("under the 700" in p for p in production.check(d)))

    def test_a_missing_section_fails(self):
        d = production.parse(DRAFT_RETURN.replace("4 sections", "3 sections"))
        self.assertTrue(any("sections" in p for p in production.check(d)))

    def test_a_claim_without_a_source_fails(self):
        d = production.parse(DRAFT_RETURN.replace("SOURCE 2: houzz-2026", "SOURCE 2:"))
        self.assertTrue(any("carry no source" in p for p in production.check(d)))

    def test_a_fourth_step_fails(self):
        d = production.parse(DRAFT_RETURN.replace("Steps: 2", "Steps: 4"))
        self.assertTrue(any("past the cap" in p for p in production.check(d)))

    def test_a_dollar_and_a_cent_fails(self):
        d = production.parse(DRAFT_RETURN.replace("Spent: 0.41", "Spent: 1.41"))
        self.assertTrue(any("past the 1.00 cap" in p for p in production.check(d)))

    def test_the_minutes_and_the_cents_of_a_draft(self):
        m = production.money(180.0, 30.0, 15.0, 50.0, 0.41, 4)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["with_return"], 45.0)
        self.assertEqual(round(m["cost_alone"], 2), 150.00)
        self.assertEqual(round(m["cost_return"], 2), 37.50)
        self.assertEqual(round(m["minute_a_claim"], 2), 3.75)

    def test_a_return_that_does_not_shorten_the_draft_fails(self):
        m = production.money(40.0, 30.0, 15.0, 50.0, 0.41, 4)
        self.assertTrue(any("does not shorten" in p for p in m["problems"]))


REVIEW_VERDICT = """REVIEW RECORD - AI use policy

Verdict: revise
Checker: the operator
External check: 980 words, 4 sections, exit 0
PROBLEM 1: internal use in email drafts is not stated
FIX 1: add the sentence to section 2
PROBLEM 2: the date has no named owner
FIX 2: name the partner and the date
"""


class TestReviewRecord(unittest.TestCase):
    """One record becomes the verdict, the error rate and the share of the week."""

    def test_the_verdict_and_the_problems_come_out_of_the_scan(self):
        d = verdict.parse(REVIEW_VERDICT)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["verdict"], "revise")
        self.assertEqual(d["checker"], "the operator")
        self.assertEqual(len(d["problems"]), 2)
        self.assertEqual([p[2] for p in d["problems"]], ["add the sentence to section 2",
                                                         "name the partner and the date"])

    def test_the_shipped_record_passes(self):
        self.assertEqual(verdict.check(verdict.parse(REVIEW_VERDICT)), [])

    def test_a_verdict_that_is_not_one_of_the_three_fails(self):
        d = verdict.parse(REVIEW_VERDICT.replace("Verdict: revise", "Verdict: approved"))
        self.assertTrue(any("not one of the three" in p for p in verdict.check(d)))

    def test_a_negative_verdict_with_no_problem_fails(self):
        d = verdict.parse("Verdict: reject\nChecker: the operator\nExternal check: exit 0\n")
        self.assertTrue(any("names no problem" in p for p in verdict.check(d)))

    def test_a_problem_without_a_fix_fails(self):
        d = verdict.parse(REVIEW_VERDICT.replace("FIX 2: name the partner and the date\n", ""))
        self.assertTrue(any("problem 2 has no fix" in p for p in verdict.check(d)))

    def test_a_record_with_no_checker_fails(self):
        d = verdict.parse(REVIEW_VERDICT.replace("Checker: the operator\n", ""))
        self.assertTrue(any("named checker" in p for p in verdict.check(d)))

    def test_the_minutes_the_error_rate_and_the_review_share(self):
        m = verdict.money(60.0, 15.0, 20.0, 12, 3, 30.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["with_list"], 35.0)
        self.assertEqual(round(m["error_rate"], 2), 0.25)
        self.assertEqual(round(m["review_hours"], 1), 7.0)
        self.assertEqual(round(m["share"], 2), 0.23)

    def test_a_sample_of_zero_leaves_the_error_rate_unknown(self):
        m = verdict.money(60.0, 15.0, 20.0, 0, 0, 30.0)
        self.assertTrue(any("sample of zero" in p for p in m["problems"]))


RECORD_TEXT = """PROVENANCE RECORD - AI use policy

Task: AI use policy for Larkspur & Co
Input: examples/larkspur/brief.txt
Input: examples/larkspur/sources.txt
Model: claude-sonnet, dated 2026-11
Tool call: tesseract --psm 4
Checked by: the operator
Date: 26 March 2027
"""


class TestProvenanceRecord(unittest.TestCase):
    """One record becomes the five fields, the named checker and the dispute it pays for."""

    def test_the_five_fields_come_out_of_the_scan(self):
        d = record.parse(RECORD_TEXT)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["task"], "AI use policy for Larkspur & Co")
        self.assertEqual(len(d["inputs"]), 2)
        self.assertEqual(d["tools"], ["tesseract --psm 4"])
        self.assertEqual(d["checked_by"], "the operator")
        self.assertEqual(d["date"], "26 March 2027")

    def test_the_shipped_record_passes(self):
        self.assertEqual(record.check(record.parse(RECORD_TEXT)), [])

    def test_a_checker_that_is_a_role_fails(self):
        d = record.parse(RECORD_TEXT.replace("Checked by: the operator", "Checked by: the team"))
        self.assertTrue(any("is a role" in p for p in record.check(d)))

    def test_a_model_without_a_date_fails(self):
        d = record.parse(RECORD_TEXT.replace("Model: claude-sonnet, dated 2026-11", "Model: claude-sonnet"))
        self.assertTrue(any("no version or date" in p for p in record.check(d)))

    def test_no_checker_is_named(self):
        d = record.parse(RECORD_TEXT.replace("Checked by: the operator\n", ""))
        self.assertIn("checked by", d["missing"])
        self.assertTrue(any("no checked by" in p for p in record.check(d)))

    def test_a_date_that_does_not_read_fails(self):
        d = record.parse(RECORD_TEXT.replace("Date: 26 March 2027", "Date: 32 March 2027"))
        self.assertTrue(any("does not read as a date" in p for p in record.check(d)))

    def test_the_minutes_the_month_and_the_dispute(self):
        m = record.money(10.0, 50.0, 12, 5.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["cost"], 2), 8.33)
        self.assertEqual(round(m["hours"], 1), 2.0)
        self.assertEqual(round(m["dispute"], 2), 250.00)
        self.assertEqual(round(m["paid_for"]), 30)


ACCEPTANCE_TEXT = """ACCEPTANCE LINE - Larkspur & Co

Deliverable 1: AI use policy, one page
Deliverable 2: risk record, one page
Parts: 5
Version: 1
Accepted by: A Partner
Dated: 27 March 2027
Invoiced: 27 March 2027
Invoice: GBP 1,200, 14 days
"""


class TestAcceptanceLine(unittest.TestCase):
    """One signed line becomes the fee it gates and the days it takes to become cash."""

    def test_the_deliverables_and_the_dates_come_out_of_the_scan(self):
        d = handover.parse(ACCEPTANCE_TEXT)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["deliverables"], ["AI use policy, one page", "risk record, one page"])
        self.assertEqual((d["parts"], d["version"]), (5, 1))
        self.assertEqual(d["accepted_by"], "A Partner")
        self.assertEqual(handover.day(d["dated"]).isoformat(), "2027-03-27")

    def test_the_shipped_acceptance_passes(self):
        d = handover.parse(ACCEPTANCE_TEXT)
        self.assertEqual(handover.check(d), [])

    def test_a_third_line_fails_the_scope(self):
        d = handover.parse(ACCEPTANCE_TEXT.replace(
            "Deliverable 2:", "Deliverable 3: summary, one page\nDeliverable 2:"))
        self.assertTrue(any("the scope names 2" in p for p in handover.check(d)))

    def test_a_package_in_four_parts_fails(self):
        d = handover.parse(ACCEPTANCE_TEXT.replace("Parts: 5", "Parts: 4"))
        self.assertTrue(any("takes 5" in p for p in handover.check(d)))

    def test_an_invoice_dated_before_the_signature_fails(self):
        d = handover.parse(ACCEPTANCE_TEXT.replace("Invoiced: 27 March 2027", "Invoiced: 26 March 2027"))
        self.assertTrue(any("before the acceptance" in p for p in handover.check(d)))

    def test_the_fee_the_due_date_and_the_days_to_cash(self):
        d = handover.parse(ACCEPTANCE_TEXT)
        m = handover.money(d["invoice"], handover.day(d["dated"]), handover.day(d["invoiced"]),
                           14, handover.START)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["fee"], 2), 1200.00)
        self.assertEqual(m["due"].isoformat(), "2027-04-10")
        self.assertEqual(m["to_signature"], 25)
        self.assertEqual(m["to_cash"], 39)



STATEMENT = """BANK STATEMENT - April 2027

Opening: 600.00
10 April IN Larkspur invoice 1,200.00
14 April OUT tokens 3.80
14 April OUT subscription 22.00
Closing: 1,774.20
"""


class TestBankStatement(unittest.TestCase):
    """One statement becomes the three numbers that say how long the firm can wait."""

    def test_the_balances_and_the_lines_come_out_of_the_scan(self):
        d = cash.parse(STATEMENT)
        self.assertEqual(d["missing"], [])
        self.assertEqual((d["opening"], d["closing"]), (600.00, 1774.20))
        self.assertEqual(len(d["lines"]), 3)
        self.assertEqual(d["lines"][0]["direction"], "IN")
        self.assertEqual(d["lines"][0]["what"], "Larkspur invoice")

    def test_the_balance_is_the_opening_plus_the_lines(self):
        d = cash.parse(STATEMENT)
        ins, outs = cash.totals(d)
        self.assertEqual(round(ins, 2), 1200.00)
        self.assertEqual(round(outs, 2), 25.80)
        self.assertEqual(cash.check(d), [])

    def test_a_balance_that_does_not_tie_fails(self):
        d = cash.parse(STATEMENT.replace("Closing: 1,774.20", "Closing: 1,774.00"))
        self.assertTrue(any("is not the opening" in p for p in cash.check(d)))

    def test_the_days_to_cash_the_on_time_share_and_the_buffer(self):
        d = cash.parse(STATEMENT)
        m = cash.money(d, datetime.date(2027, 3, 27), 14, 50.00, 1200.00, 30.0, 30.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["days_to_cash"], 14)
        self.assertEqual((m["on_time"], m["invoices"]), (1, 1))
        self.assertEqual(round(m["buffer"], 1), 43.3)

    def test_a_buffer_under_the_floor_fails(self):
        d = cash.parse(STATEMENT)
        m = cash.money(d, datetime.date(2027, 3, 27), 14, 50.00, 1200.00, 30.0, 60.0)
        self.assertTrue(any("under the 60" in p for p in m["problems"]))


RENEWAL_REVIEW = """RENEWAL REVIEW - Larkspur & Co

First delivered: 27 March 2027
Review date: 27 March 2028
Repeat: yes
Referral: yes
Price: accepted
Complaints: 0
Deliverables: 2
Fee: GBP 1,200
"""


class TestRenewalReview(unittest.TestCase):
    """One review becomes the four tests and the hour it costs to keep a client."""

    def test_the_dates_and_the_four_tests_come_out_of_the_scan(self):
        d = renewal.parse(RENEWAL_REVIEW)
        self.assertEqual(d["missing"], [])
        self.assertEqual(renewal.day(d["first"]).isoformat(), "2027-03-27")
        self.assertEqual(renewal.day(d["review"]).isoformat(), "2028-03-27")
        self.assertEqual((d["repeat"], d["referral"], d["price"]), ("yes", "yes", "accepted"))

    def test_the_shipped_review_passes(self):
        self.assertEqual(renewal.check(renewal.parse(RENEWAL_REVIEW)), [])

    def test_a_review_three_months_on_fails(self):
        d = renewal.parse(RENEWAL_REVIEW.replace("27 March 2028", "27 June 2027"))
        self.assertTrue(any("not a year on" in p for p in renewal.check(d)))

    def test_more_complaints_than_deliverables_fails(self):
        d = renewal.parse(RENEWAL_REVIEW.replace("Complaints: 0", "Complaints: 5"))
        self.assertTrue(any("check is failing" in p for p in renewal.check(d)))

    def test_an_unanswered_test_fails(self):
        d = renewal.parse(RENEWAL_REVIEW.replace("Referral: yes", "Referral: maybe"))
        self.assertTrue(any("referral test" in p for p in renewal.check(d)))

    def test_the_hour_against_the_finding_hours(self):
        m = renewal.money(8, 30, 60.0, 50.0, 0, 2)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["finding_hours"], 4.0)
        self.assertEqual(m["keep_hours"], 1.0)
        self.assertEqual(round(m["finding_cost"], 2), 200.00)
        self.assertEqual(round(m["keep_cost"], 2), 50.00)
        self.assertEqual(round(m["ratio"], 1), 4.0)
        self.assertEqual(m["complaints_a_deliverable"], 0.0)


REGISTER = """AGENT REGISTER - March 2027

AGENT: scope
VERSION: 3
TESTS: 5/5
COST: 0.41
REVIEWED: 10 February 2027
AGENT: review
VERSION: 2
TESTS: 2/2
COST: 0.24
REVIEWED: 26 February 2027
"""


class TestAgentRegister(unittest.TestCase):
    """One register becomes the cost per passed task and the month the fleet costs."""

    def test_the_agents_come_out_of_the_blocks(self):
        d = register.parse(REGISTER)
        self.assertEqual(len(d["agents"]), 2)
        a = d["agents"][0]
        self.assertEqual((a["agent"], a["version"], a["passed"], a["written"]),
                         ("scope", 3, 5, 5))
        self.assertEqual(a["cost"], 0.41)
        self.assertEqual(register.day(a["reviewed"]).isoformat(), "2027-02-10")

    def test_the_shipped_register_passes(self):
        self.assertEqual(register.check(register.parse(REGISTER)), [])

    def test_an_agent_that_passes_no_test_is_retired(self):
        d = register.parse(REGISTER.replace("TESTS: 2/2", "TESTS: 0/2"))
        self.assertTrue(any("passes no test" in p for p in register.check(d)))

    def test_an_agent_past_its_review_fails(self):
        d = register.parse(REGISTER)
        problems = register.check(d, today=datetime.date(2028, 6, 1))
        self.assertTrue(any("last reviewed" in p for p in problems))

    def test_the_cost_per_passed_task_and_the_month(self):
        d = register.parse(REGISTER)
        m = register.money(d["agents"], 20, 7.0, 50.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(m["passed"], 7)
        self.assertEqual(round(m["run_cost"], 2), 0.65)
        self.assertEqual(round(m["per_passed"], 2), 0.09)
        self.assertEqual(round(m["month_cost"], 2), 1.86)
        self.assertEqual(round(m["review_cost"], 2), 350.00)



PRICE_PAGE = """PRICE LIST - taken 15 December 2026

MODEL: Claude Fable 5.2
IN: 8.00
OUT: 40.00
MODEL: Claude Sonnet 5.5
IN: 2.00
OUT: 10.00
MODEL: Claude Haiku 5.5
IN: 0.10
OUT: 0.50
"""


class TestPricePage(unittest.TestCase):
    """One page becomes the menu and the bill for the worked job."""

    def test_the_rates_and_the_date_come_out_of_the_scan(self):
        d = price.parse(PRICE_PAGE)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["taken"], "15 December 2026")
        self.assertEqual(len(d["rows"]), 3)
        self.assertEqual(d["rows"][0], {"model": "Claude Fable 5.2", "in": 8.0, "out": 40.0})
        self.assertEqual(d["rows"][2]["out"], 0.50)

    def test_the_shipped_page_passes(self):
        self.assertEqual(price.check(price.parse(PRICE_PAGE)), [])

    def test_a_row_without_an_output_rate_fails(self):
        d = price.parse(PRICE_PAGE.replace("OUT: 40.00\n", ""))
        self.assertTrue(any("no an output rate" in p for p in price.check(d)))

    def test_a_page_with_no_date_fails(self):
        d = price.parse(PRICE_PAGE.replace("taken 15 December 2026", "taken"))
        self.assertTrue(any("the date the page was taken" in p for p in price.check(d)))

    def test_the_worked_job_on_every_row(self):
        d = price.parse(PRICE_PAGE)
        m = price.money(d["rows"], 2346, 1459)
        self.assertEqual(m["problems"], [])
        self.assertEqual([r["model"] for r in m["priced"]],
                         ["Claude Fable 5.2", "Claude Sonnet 5.5", "Claude Haiku 5.5"])
        self.assertEqual(round(m["priced"][0]["cost"], 4), 0.0771)
        self.assertEqual(round(m["priced"][1]["cost"], 4), 0.0193)
        self.assertEqual(round(m["priced"][2]["cost"], 4), 0.0010)
        self.assertEqual(round(m["spread"], 1), 77.1)


USAGE = """USAGE STATEMENT - March 2027

Input: 10,000,000 tokens
Output: 3,000,000 tokens
Account: the busy intensity, five clients
"""


class TestUsageStatement(unittest.TestCase):
    """One month's statement becomes the menu priced on it and the rent beside it."""

    def test_the_month_and_the_counts_come_out_of_the_scan(self):
        d = engine.parse(USAGE)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["month"], "March 2027")
        self.assertEqual((d["tokens_in"], d["tokens_out"]), (10000000, 3000000))
        self.assertEqual(d["account"], "the busy intensity, five clients")

    def test_the_shipped_statement_passes(self):
        self.assertEqual(engine.check(engine.parse(USAGE)), [])

    def test_a_statement_with_no_usage_fails(self):
        d = engine.parse(USAGE.replace("Output: 3,000,000 tokens\n", ""))
        self.assertTrue(any("tokens out" in p for p in engine.check(d)))

    def test_the_month_on_the_menu_and_the_rent_beside_it(self):
        d = engine.parse(USAGE)
        m = engine.money(d["tokens_in"], d["tokens_out"], engine.PRICES, engine.RENT, 176)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["sonnet"], 2), 50.00)
        hydrogen = [r["cost"] for r in m["rows"] if r["engine"] == "Gemini 4 Hydrogen"][0]
        self.assertEqual(round(hydrogen, 2), 37.50)
        self.assertEqual(round(m["rented"][0]["cost"], 2), 332.64)
        self.assertEqual(round(m["rented"][0]["times"], 1), 6.7)
        self.assertEqual(round(m["rented"][1]["times"], 1), 20.7)



ARRANGEMENT_PAGE = """ARRANGEMENT - the firm

Operator: the owner, a natural person
Sells: one-page AI use policy, fixed fee
Agents: research and the first draft
Never: the signature, the client call, the final yes
Relationship: the owner, in the ledger
Judgement: the owner, in the scope
Provenance: the owner, in the record
Liability: the owner, in the terms
Desk: 38.0 hours
Review: 12.5 hours
Tasks: 4
"""


class TestArrangement(unittest.TestCase):
    """One page becomes the four holders and the review share of the month."""

    def test_the_arrangement_and_the_holders_come_out_of_the_scan(self):
        d = firm.parse(ARRANGEMENT_PAGE)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["sells"], "one-page AI use policy, fixed fee")
        self.assertEqual(d["never"], "the signature, the client call, the final yes")
        self.assertEqual(d["holders"]["liability"], ("the owner", "in the terms"))
        self.assertEqual((d["desk"], d["review"], d["tasks"]), (38.0, 12.5, 4))

    def test_the_shipped_page_passes(self):
        self.assertEqual(firm.check(firm.parse(ARRANGEMENT_PAGE)), [])

    def test_a_holder_who_is_the_agent_fails(self):
        d = firm.parse(ARRANGEMENT_PAGE.replace("Relationship: the owner, in the ledger",
                                                "Relationship: the agent, in the ledger"))
        self.assertTrue(any("cannot hold it" in p for p in firm.check(d)))

    def test_a_holder_with_no_recorded_place_fails(self):
        d = firm.parse(ARRANGEMENT_PAGE.replace("Judgement: the owner, in the scope",
                                                "Judgement: the owner"))
        self.assertTrue(any("no recorded place" in p for p in firm.check(d)))

    def test_a_missing_line_is_named(self):
        d = firm.parse(ARRANGEMENT_PAGE.replace("Never: the signature, the client call, the final yes\n", ""))
        self.assertIn("the line never crossed", d["missing"])

    def test_the_review_share_and_the_capacity_two_ways(self):
        m = firm.money(38.0, 12.5, 4, 1200.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["share"], 3), 0.329)
        self.assertEqual(round(m["per_task"], 1), 9.5)
        self.assertEqual(round(m["check_a_task"], 2), 3.12)
        self.assertEqual(round(m["without"], 1), 6.0)
        self.assertEqual(round(m["revenue"], 2), 4800.00)


LEDGER_PRINTOUT = """LEDGER PRINTOUT - the worked job, priced at Claude Sonnet 5.5

TASK: scope
TOKENS: 385 in, 301 out
COST: 0.003780
STEPS: 1
TASK: review
TOKENS: 716 in, 223 out
COST: 0.003662
STEPS: 1
ATTENTION: 38.0 hours at the desk, 12.5 checking, 2 tasks
TOTAL: 0.007442
"""


class TestLedgerPrintout(unittest.TestCase):
    """One printout becomes the cost of the job and the fee over the hours."""

    def test_the_rows_the_attention_line_and_the_total_come_out_of_the_scan(self):
        d = ledger.parse(LEDGER_PRINTOUT)
        self.assertEqual(d["missing"], [])
        self.assertEqual(len(d["tasks"]), 2)
        self.assertEqual(d["tasks"][0], {"task": "scope", "in": 385, "out": 301,
                                         "cost": 0.003780, "steps": 1})
        self.assertEqual((d["desk"], d["review"], d["attended"]), (38.0, 12.5, 2))
        self.assertEqual(round(d["total"], 6), 0.007442)

    def test_the_shipped_printout_passes(self):
        self.assertEqual(ledger.check(ledger.parse(LEDGER_PRINTOUT)), [])

    def test_a_row_whose_cost_is_not_its_tokens_fails(self):
        d = ledger.parse(LEDGER_PRINTOUT.replace("COST: 0.003780", "COST: 0.010000"))
        self.assertTrue(any("its tokens at 2.00 and 10.00" in p for p in ledger.check(d)))

    def test_a_total_that_is_not_the_sum_fails(self):
        d = ledger.parse(LEDGER_PRINTOUT.replace("TOTAL: 0.007442", "TOTAL: 0.020000"))
        self.assertTrue(any("is not the sum of the rows" in p for p in ledger.check(d)))

    def test_tasks_that_do_not_tie_to_the_attention_line_fail(self):
        d = ledger.parse(LEDGER_PRINTOUT.replace("2 tasks", "3 tasks"))
        self.assertTrue(any("attention line counts" in p for p in ledger.check(d)))

    def test_the_cost_a_task_the_fee_an_hour_and_the_share(self):
        d = ledger.parse(LEDGER_PRINTOUT)
        m = ledger.money(d["total"], len(d["tasks"]), d["desk"], d["review"], 1200.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["a_task"], 6), 0.003721)
        self.assertEqual(round(m["hour"], 2), 31.58)
        self.assertEqual(round(m["producing_hour"], 2), 47.06)
        self.assertEqual(round(m["check_a_task"], 1), 6.2)


OWNERSHIP_REGISTER = """REGISTER - the four assets

Relationship: the owner, the engagement letter, the client sends a scope
Judgement: the owner, the ledger, a decision the model did not make
Provenance: the owner, the job folder, a stranger can name the choices
Liability: the owner, the contract, the underwriter finds it at renewal
Project: 1,200.00 for one scope
Hourly: 50.00 an hour
Hours: 24.0 by hand, 6.0 with the agent
"""


class TestOwnershipRegister(unittest.TestCase):
    """One register becomes the four holders and the price the hour gives away."""

    def test_the_four_assets_and_the_prices_come_out_of_the_scan(self):
        d = ownership.parse(OWNERSHIP_REGISTER)
        self.assertEqual(d["missing"], [])
        self.assertEqual(d["assets"]["provenance"]["record"], "the job folder")
        self.assertEqual(d["assets"]["liability"]["test"], "the underwriter finds it at renewal")
        self.assertEqual((d["project"], d["hourly"]), (1200.0, 50.0))
        self.assertEqual((d["by_hand"], d["with_agent"]), (24.0, 6.0))

    def test_the_shipped_register_passes(self):
        self.assertEqual(ownership.check(ownership.parse(OWNERSHIP_REGISTER)), [])

    def test_a_record_in_a_chat_fails(self):
        d = ownership.parse(OWNERSHIP_REGISTER.replace("the job folder", "a chat"))
        self.assertTrue(any("not a file the firm owns" in p for p in ownership.check(d)))

    def test_a_holder_who_is_the_agent_fails(self):
        d = ownership.parse(OWNERSHIP_REGISTER.replace("Judgement: the owner, the ledger",
                                                       "Judgement: the agent, the ledger"))
        self.assertTrue(any("is held by the agent" in p for p in ownership.check(d)))

    def test_what_the_hour_gives_away(self):
        m = ownership.money(1200.0, 50.0, 24.0, 6.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["hour_by_hand"], 2), 1200.00)
        self.assertEqual(round(m["hour_with_agent"], 2), 300.00)
        self.assertEqual(round(m["given_away"], 2), 900.00)
        self.assertEqual(round(m["share"], 2), 0.75)


JOB_SCREEN = """JOB SCREEN - March 2027

JOB: AI use policy for a nine-person practice
FEE: 1,200
HARM: no
SIGNATURE: no
POOL: no
JOB: audit opinion for a builder
FEE: 2,400
HARM: no
SIGNATURE: yes
POOL: no
"""


class TestJobScreen(unittest.TestCase):
    """One screen becomes the shape of each job and what it declines."""

    def test_the_jobs_come_out_of_the_blocks(self):
        d = shape.parse(JOB_SCREEN)
        self.assertEqual(d["missing"], [])
        self.assertEqual(len(d["jobs"]), 2)
        self.assertEqual(d["jobs"][0]["fee"], 1200.0)
        self.assertEqual(d["jobs"][1]["signature"], True)

    def test_the_shape_is_the_closed_list_of_four(self):
        d = shape.parse(JOB_SCREEN)
        self.assertEqual(shape.shape(d["jobs"][0]), "in shape")
        self.assertEqual(shape.shape(d["jobs"][1]), "a second signature")
        self.assertEqual(shape.shape({"harm": True}), "safety-critical")
        self.assertEqual(shape.shape({"harm": True, "pool": True}), "past the pool")

    def test_the_shipped_screen_passes(self):
        self.assertEqual(shape.check(shape.parse(JOB_SCREEN)), [])

    def test_an_answer_that_contradicts_the_facts_fails(self):
        d = shape.parse(JOB_SCREEN)
        d["jobs"][1]["shape"] = "in shape"
        self.assertTrue(any("with a test firing" in p for p in shape.check(d)))

    def test_what_the_screen_takes_and_declines(self):
        d = shape.parse(JOB_SCREEN)
        m = shape.money(d["jobs"])
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["taken"], 2), 1200.00)
        self.assertEqual(round(m["out"], 2), 2400.00)
        self.assertEqual(round(m["share_out"], 2), 0.67)
        self.assertEqual(round(m["largest"], 2), 2400.00)


NINETY_CALENDAR = """NINETY-DAY CALENDAR - the firm

Day 7: the form is filed, GBP 100
Day 14: the ledger is open
Day 45: the scope is signed, 1,200.00
Day 60: the scope is delivered
Day 75: the check is recorded
Day 90: the invoice is paid
"""


class TestNinetyDayCalendar(unittest.TestCase):
    """One calendar becomes the order it holds and the first cash."""

    def test_the_milestones_and_the_fee_come_out_of_the_scan(self):
        d = ninety.parse(NINETY_CALENDAR)
        self.assertEqual(d["missing"], [])
        self.assertEqual(len(d["milestones"]), 6)
        self.assertEqual(d["fee"], 1200.0)
        self.assertEqual(ninety.at(d, "scope is signed"), 45)
        self.assertEqual(ninety.at(d, "paid"), 90)

    def test_the_shipped_calendar_passes(self):
        self.assertEqual(ninety.check(ninety.parse(NINETY_CALENDAR)), [])

    def test_days_out_of_order_fail(self):
        d = ninety.parse(NINETY_CALENDAR.replace("Day 14: the ledger is open",
                                                 "Day 60: the ledger is open"))
        self.assertTrue(any("day order" in p for p in ninety.check(d)))

    def test_a_milestone_past_the_ninety_fails(self):
        d = ninety.parse(NINETY_CALENDAR.replace("Day 90: the invoice is paid",
                                                 "Day 97: the invoice is paid"))
        self.assertTrue(any("past the 90" in p for p in ninety.check(d)))

    def test_a_check_recorded_after_the_payment_fails(self):
        d = ninety.parse(NINETY_CALENDAR.replace("Day 75: the check is recorded",
                                                 "Day 95: the check is recorded"))
        self.assertTrue(any("after the payment" in p for p in ninety.check(d)))

    def test_the_cost_of_the_form_and_the_days_to_cash(self):
        d = ninety.parse(NINETY_CALENDAR)
        m = ninety.money(d, 100.0, 50.0)
        self.assertEqual(m["problems"], [])
        self.assertEqual(round(m["spent"], 2), 150.00)
        self.assertEqual(round(m["net"], 2), 1050.00)
        self.assertEqual(m["gap"], 45)
        self.assertEqual(round(m["a_day"], 2), 26.67)



from chapters import ch29_form as form
from chapters import ch30_rights as rights
from chapters import ch31_liability as liability
from chapters import ch32_professions as professions
from chapters import ch33_paperwork as paperwork
from chapters import ch34_deployer as deployer
from chapters import ch35_frontier as frontier
from chapters import ch36_continuity as continuity
from chapters import ch37_fleet as fleet
from chapters import ch38_afternoon as afternoon

FORM_FEES = """COMPANY FORM COSTS - the yard lease

CASH: 3200.00
OBLIGATION: 18000.00, the yard lease over 18 months
SET ASIDE: 12.50 a month for the filings
FORM | CAPITAL | FILING | ANNUAL
United Kingdom | 0 | 100 | 50
Wyoming LLC | 0 | 100 | 60
Germany UG | 1 | 0 | 0
Estonia OU | 2500 | 0 | 0
Germany GmbH | 25000 | 0 | 0
"""


class TestFormFees(unittest.TestCase):
    """One page of forms becomes the exposure, the forms the cash pays and the multiple."""

    def setUp(self):
        self.d = form.parse(FORM_FEES)

    def test_the_page_comes_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(self.d["cash"], 3200.00)
        self.assertEqual(self.d["obligation"], 18000.00)
        self.assertEqual(self.d["set_aside"], 12.50)
        self.assertEqual(len(self.d["forms"]), 5)
        self.assertEqual(self.d["forms"][0], ("United Kingdom", 0.0, 100.0, 50.0))

    def test_the_shipped_page_passes(self):
        self.assertEqual(form.check(self.d), [])

    def test_a_form_the_cash_cannot_pay_is_not_a_choice(self):
        m = form.priced(self.d)
        self.assertEqual(len(m["choices"]), 4)
        self.assertEqual(m["cheapest"]["form"], "United Kingdom")
        self.assertEqual(m["cheapest"]["over_years"], 350.00)
        self.assertEqual(m["exposure"], 14800.00)
        self.assertAlmostEqual(m["multiple"], 42.2857, places=3)
        self.assertEqual(m["locked"]["form"], "Estonia OU")

    def test_an_obligation_inside_the_cash_fails(self):
        d = form.parse(FORM_FEES.replace("18000.00", "2800.00"))
        self.assertTrue(any("obligation" in p for p in form.check(d)))


AUTHORSHIP_RECORD = """PROVENANCE RECORD - March 2027

DELIVERABLE: Matter note
FEE: 1800.00
CHOICES: 4
INSTRUMENT: signed
FIELDS: 6
WARRANTY: authorship

DELIVERABLE: Site report
FEE: 2600.00
CHOICES: 2
INSTRUMENT: signed
FIELDS: 6
WARRANTY: authorship

DELIVERABLE: Dataset card
FEE: 4000.00
CHOICES: 1
INSTRUMENT: none
FIELDS: 4
WARRANTY: none

DELIVERABLE: Brand audit
FEE: 1500.00
CHOICES: 5
INSTRUMENT: signed
FIELDS: 6
WARRANTY: authorship

TOTAL: 9900.00
"""


class TestAuthorshipRecord(unittest.TestCase):
    """The record becomes the share that passes the resale test and the premium it carries."""

    def setUp(self):
        self.d = rights.parse(AUTHORSHIP_RECORD)

    def test_the_blocks_and_the_total_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["items"]), 4)
        self.assertEqual(self.d["total"], 9900.00)
        self.assertEqual(self.d["items"][0]["fee"], 1800.00)
        self.assertEqual(self.d["items"][2]["instrument"], "none")

    def test_the_shipped_record_passes(self):
        self.assertEqual(rights.check(self.d), [])

    def test_a_warranty_on_an_unsigned_record_fails(self):
        d = rights.parse(AUTHORSHIP_RECORD.replace(
            "INSTRUMENT: none\nFIELDS: 4\nWARRANTY: none",
            "INSTRUMENT: none\nFIELDS: 4\nWARRANTY: authorship"))
        self.assertTrue(any("Dataset card" in p for p in rights.check(d)))

    def test_the_share_and_the_premium(self):
        m = rights.money(self.d)
        self.assertEqual(len(m["complete"]), 3)
        self.assertEqual(m["fee_complete"], 5900.00)
        self.assertEqual(m["fee_holes"], 4000.00)
        self.assertEqual(m["charged"], 1475.00)
        self.assertEqual(m["foregone"], 1000.00)
        self.assertAlmostEqual(m["whole_premium"], 2475.00, places=2)


CHECK_REGISTER = """CHECK REGISTER - March 2027
TOTAL ITEMS: 60
MONTH HOURS: 110

TYPE: Case note
ITEMS: 12
CHECKER: H. Harlow
STANDARD: dated 4 March 2027
MINUTES: 20

TYPE: Research memo
ITEMS: 8
CHECKER: H. Harlow
STANDARD: dated 4 March 2027
MINUTES: 35

TYPE: Client email
ITEMS: 40
CHECKER: H. Harlow
STANDARD: dated 4 March 2027
MINUTES: 5
"""


class TestCheckRegister(unittest.TestCase):
    """The month's register becomes the minutes, the cost and the exposure behind it."""

    def setUp(self):
        self.d = liability.parse(CHECK_REGISTER)

    def test_the_types_and_the_total_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["types"]), 3)
        self.assertEqual(self.d["total"], 60)
        self.assertEqual(self.d["month_hours"], 110.0)
        self.assertEqual(self.d["types"][1]["minutes"], 35)

    def test_the_shipped_register_passes(self):
        self.assertEqual(liability.check(self.d), [])

    def test_the_agent_as_checker_fails(self):
        d = liability.parse(CHECK_REGISTER.replace(
            "TYPE: Client email\nITEMS: 40\nCHECKER: H. Harlow",
            "TYPE: Client email\nITEMS: 40\nCHECKER: the agent"))
        self.assertTrue(any("Client email" in p for p in liability.check(d)))
        self.assertEqual(liability.money(d)["uncovered"], 40)

    def test_the_minutes_and_the_cost(self):
        self.assertEqual(liability.check_minutes(self.d), 720)
        m = liability.money(self.d)
        self.assertEqual(m["hours"], 12.0)
        self.assertEqual(m["cost"], 540.00)
        self.assertEqual(m["per_item"], 9.00)
        self.assertAlmostEqual(m["share"], 12.0 / 110.0, places=4)
        self.assertAlmostEqual(m["exposure"], 60 * 812.02, places=2)


PROFESSION_MATTERS = """MATTER REGISTER - March 2027
HOURS THIS MONTH: 13.5

MATTER: 4471 tenancy
FIRST INPUT: 2 March 2027
CONSENT: 27 February 2027
CHECKER: H. Harlow, admitted 2019
HOURS: 6.5

MATTER: 4472 lease review
FIRST INPUT: 9 March 2027
CONSENT: 9 March 2027
CHECKER: H. Harlow, admitted 2019
HOURS: 4.0

MATTER: 4473 policy note
FIRST INPUT: 12 March 2027
CONSENT: 10 March 2027
CHECKER: H. Harlow, admitted 2019
HOURS: 3.0
"""


class TestProfessionMatters(unittest.TestCase):
    """The register becomes consent before the input, the licence on the check and the share."""

    def setUp(self):
        self.d = professions.parse(PROFESSION_MATTERS)

    def test_the_matters_and_the_dates_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["matters"]), 3)
        self.assertEqual(self.d["hours_month"], 13.5)
        self.assertEqual(self.d["matters"][0]["consent"],
                         datetime.date(2027, 2, 27))
        self.assertEqual(self.d["matters"][1]["licence"], 2019)

    def test_the_shipped_register_passes(self):
        self.assertEqual(professions.check(self.d), [])

    def test_a_consent_after_the_first_input_fails(self):
        d = professions.parse(PROFESSION_MATTERS.replace(
            "FIRST INPUT: 2 March 2027\nCONSENT: 27 February 2027",
            "FIRST INPUT: 2 March 2027\nCONSENT: 4 March 2027"))
        self.assertTrue(any("4471" in p for p in professions.check(d)))

    def test_a_checker_with_no_admission_fails(self):
        d = professions.parse(PROFESSION_MATTERS.replace(
            "CHECKER: H. Harlow, admitted 2019", "CHECKER: the operator"))
        self.assertTrue(any("licence" in p for p in professions.check(d)))

    def test_the_supervision_and_its_share(self):
        m = professions.money(self.d)
        self.assertEqual(m["minutes"], 135)
        self.assertEqual(m["cost"], 165.00)
        self.assertEqual(m["per_matter"], 55.00)
        self.assertAlmostEqual(m["share"], 2.75 / 13.5, places=4)


YEAR_OBLIGATIONS = """THE YEAR'S OBLIGATIONS - year to 5 April 2027
INCOME IN THE LEDGER: 18400.00
INCOME ON THE RETURN: 18400.00
TOTAL FEES: 670.00

OBLIGATION: Self Assessment
TRIGGER: earnings over 1,000
DUE: 31 January 2028
FEE: 0
DOCUMENT: return
NAMED: the operator

OBLIGATION: Confirmation statement
TRIGGER: the company is on the register
DUE: 14 March 2027
FEE: 50
DOCUMENT: statement
NAMED: the operator

OBLIGATION: Accounts
TRIGGER: the year end
DUE: 30 September 2027
FEE: 0
DOCUMENT: accounts
NAMED: the operator

OBLIGATION: Insurance renewal
TRIGGER: the policy year
DUE: 1 June 2027
FEE: 620
DOCUMENT: schedule
NAMED: the operator
"""


class TestYearObligations(unittest.TestCase):
    """The year's list becomes the fees, the half day and the first date it is due."""

    def setUp(self):
        self.d = paperwork.parse(YEAR_OBLIGATIONS)

    def test_the_obligations_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["obligations"]), 4)
        self.assertEqual(self.d["fees"], 670.00)
        self.assertEqual(self.d["ledger"], self.d["return"])
        self.assertEqual(self.d["obligations"][0]["due"],
                         datetime.date(2028, 1, 31))

    def test_the_shipped_list_passes(self):
        self.assertEqual(paperwork.check(self.d), [])

    def test_a_return_that_disagrees_with_the_ledger_fails(self):
        d = paperwork.parse(YEAR_OBLIGATIONS.replace(
            "INCOME ON THE RETURN: 18400.00", "INCOME ON THE RETURN: 18450.00"))
        self.assertTrue(any("return" in p for p in paperwork.check(d)))

    def test_an_obligation_with_no_document_fails(self):
        d = paperwork.parse(YEAR_OBLIGATIONS.replace("DOCUMENT: schedule\nNAMED: the operator",
                                                     "NAMED: the operator"))
        self.assertTrue(any("Insurance renewal" in p
                            for p in paperwork.check(d)))

    def test_the_year_costed(self):
        m = paperwork.money(self.d)
        self.assertEqual(m["total"], 850.00)
        self.assertAlmostEqual(m["month"], 70.8333, places=3)
        self.assertAlmostEqual(m["share"], 850.0 / 18400.0, places=4)
        self.assertEqual(m["days"], 13)
        self.assertEqual(m["overdue"], [])


DEPLOYER_STATEMENT = """DEPLOYER STATEMENT - 1 March 2027
LEGAL NAME: Harlow Research
USES AI: in the course of a professional activity

SYSTEM: drafting agent
PROVIDER: Anthropic, account 4471
PURPOSE: first draft of a memo
DATA: the client brief
CHECK: the operator reads every line
PUBLISHED: no
LIST: outside

SYSTEM: blog drafting
PROVIDER: Anthropic, account 4471
PURPOSE: a note on the public record
DATA: public sources
CHECK: the operator edits and signs
PUBLISHED: yes, disclosed
LIST: outside

SYSTEM: candidate screener
PROVIDER: Anthropic, account 4471
PURPOSE: rank applicants for a client
DATA: application forms
CHECK: the operator reads every shortlist
PUBLISHED: no
LIST: on the list

CLAIM: drafts a memo in an hour
RUN: 12 March 2027, 20 of 20 passed

CLAIM: replaces a junior analyst
RUN: none
"""


class TestDeployerStatement(unittest.TestCase):
    """The statement becomes the systems, the annex decision, the claims and the page's price."""

    def setUp(self):
        self.d = deployer.parse(DEPLOYER_STATEMENT)

    def test_the_systems_and_claims_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(self.d["name"], "Harlow Research")
        self.assertEqual(len(self.d["systems"]), 3)
        self.assertEqual(len(self.d["claims"]), 2)
        self.assertEqual(self.d["systems"][2]["list"], "on the list")
        self.assertIsNone(self.d["claims"][1]["run"])

    def test_the_shipped_statement_passes(self):
        self.assertEqual(deployer.check(self.d), [])

    def test_a_check_by_the_agent_fails(self):
        d = deployer.parse(DEPLOYER_STATEMENT.replace(
            "CHECK: the operator reads every line", "CHECK: the agent reads every line"))
        self.assertTrue(any("drafting agent" in p for p in deployer.check(d)))

    def test_a_published_output_with_no_disclosure_fails(self):
        d = deployer.parse(DEPLOYER_STATEMENT.replace(
            "PUBLISHED: yes, disclosed", "PUBLISHED: yes"))
        self.assertTrue(any("blog drafting" in p for p in deployer.check(d)))

    def test_the_claims_and_the_page(self):
        m = deployer.money(self.d)
        self.assertEqual(len(m["listed"]), 1)
        self.assertEqual(m["outside"], 2)
        self.assertEqual(m["supported"], 1)
        self.assertEqual(m["delete"], ["replaces a junior analyst"])
        self.assertEqual(m["cost"], 135.00)
        self.assertAlmostEqual(m["multiple"], 193000.0 / 135.0, places=1)


PROBE_RECORD = "PROBE RECORD - 19 March 2027\nMODEL: Claude Sonnet 5.5\n" \
    "TASKS: 20\nTHRESHOLD: 98\n\n" + \
    "\n".join("RUN: %d %s" % (i, "fail" if i in (7, 14, 19) else "pass")
              for i in range(1, 21)) + "\n\n" \
    "FAIL: 7, repeated the same edit twice\n" \
    "FAIL: 14, stopped short of the last check\n" \
    "FAIL: 19, passed a citation that was not retrieved\n"


class TestProbeRecord(unittest.TestCase):
    """The twenty runs become the rate, its lower limit and the re-probe date."""

    def setUp(self):
        self.d = frontier.parse(PROBE_RECORD)

    def test_the_runs_and_the_failures_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["runs"]), 20)
        self.assertEqual(self.d["tasks"], 20)
        self.assertEqual(len(self.d["failures"]), 3)
        self.assertEqual(self.d["model"], "Claude Sonnet 5.5")

    def test_the_shipped_record_passes(self):
        self.assertEqual(frontier.check(self.d), [])

    def test_a_failure_with_no_mechanism_fails(self):
        d = frontier.parse(PROBE_RECORD.replace(
            "FAIL: 19, passed a citation that was not retrieved\n", ""))
        self.assertTrue(any("19" in p for p in frontier.check(d)))

    def test_the_two_floors_the_chapter_quotes(self):
        self.assertAlmostEqual(frontier.lower(20, 20), 0.8316, places=3)
        self.assertAlmostEqual(frontier.lower(19, 20), 0.7513, places=3)
        self.assertAlmostEqual(frontier.lower(18, 20), 0.6830, places=3)

    def test_the_rate_the_floor_and_the_date(self):
        m = frontier.money(self.d)
        self.assertEqual(m["passed"], 17)
        self.assertAlmostEqual(m["rate"], 0.85, places=4)
        self.assertAlmostEqual(m["lower"], 0.6211, places=3)
        self.assertEqual(m["probe"], 8.20)
        self.assertEqual(m["failures_cost"], 270.00)
        self.assertEqual(m["next"], datetime.date(2027, 7, 7))


REHEARSAL_RECORD = """REHEARSAL RECORD - 2 and 3 March 2027
RUNNER: M. Field
DAYS: 2
UNRESOLVED: 2
INCOME A MONTH: 18400.00
VAULT: opened by M. Field, 2 March 2027
LEDGER OPEN INVOICES: 4200.00
SHEET OPEN INVOICES: 4200.00

CREDENTIAL: model provider key
ADMIN: M. Field
REVOKED: 4 minutes

CREDENTIAL: bank account
ADMIN: the accountant
REVOKED: 20 minutes

CREDENTIAL: email
ADMIN: M. Field
REVOKED: 6 minutes

CREDENTIAL: domain registrar
ADMIN: M. Field
REVOKED: 11 minutes
"""


class TestRehearsalRecord(unittest.TestCase):
    """The rehearsal becomes the credentials, the reconciliation and the exposure."""

    def setUp(self):
        self.d = continuity.parse(REHEARSAL_RECORD)

    def test_the_record_comes_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(self.d["runner"], "M. Field")
        self.assertEqual(self.d["days"], 2)
        self.assertEqual(len(self.d["credentials"]), 4)
        self.assertTrue(self.d["vault"])
        self.assertEqual(self.d["ledger"], self.d["sheet"])

    def test_the_shipped_record_passes(self):
        self.assertEqual(continuity.check(self.d), [])

    def test_a_credential_the_owner_alone_adminsters_fails(self):
        d = continuity.parse(REHEARSAL_RECORD.replace(
            "ADMIN: the accountant", "ADMIN: the owner only"))
        self.assertTrue(any("bank account" in p for p in continuity.check(d)))

    def test_a_sheet_that_disagrees_with_the_ledger_fails(self):
        d = continuity.parse(REHEARSAL_RECORD.replace(
            "SHEET OPEN INVOICES: 4200.00", "SHEET OPEN INVOICES: 3900.00"))
        self.assertTrue(any("sheet" in p for p in continuity.check(d)))

    def test_the_exposure_and_its_multiple(self):
        m = continuity.money(self.d)
        self.assertAlmostEqual(m["days"], 1672.7272, places=3)
        self.assertEqual(m["open"], 4200.00)
        self.assertEqual(m["cost"], 720.00)
        self.assertAlmostEqual(m["multiple"], 4200.0 / 720.0, places=3)
        self.assertEqual(m["slowest"], 20)


FLEET_COMPARISON = """TWO CONFIGURATIONS - 20 tasks, one judge

TASKS: 20
JUDGE: the program check
JUDGE DISAGREED: 1
FEE: 900.00

CONFIG: loop
PASSES: 14
TOKENS: 240000
MINUTES: 38

CONFIG: fleet
PASSES: 15
TOKENS: 3600000
MINUTES: 21
"""


class TestFleetComparison(unittest.TestCase):
    """The comparison becomes tokens a pass, the bill and the verdict the margin buys."""

    def setUp(self):
        self.d = fleet.parse(FLEET_COMPARISON)

    def test_the_two_configurations_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(self.d["tasks"], 20)
        self.assertEqual(self.d["disagree"], 1)
        self.assertEqual(self.d["fee"], 900.00)
        self.assertEqual([c["config"] for c in self.d["configs"]],
                         ["loop", "fleet"])
        self.assertEqual(self.d["configs"][1]["tokens"], 3600000)

    def test_the_shipped_comparison_passes(self):
        self.assertEqual(fleet.check(self.d), [])

    def test_a_fleet_beyond_the_cap_fails(self):
        d = fleet.parse(FLEET_COMPARISON.replace("TOKENS: 3600000",
                                                 "TOKENS: 4800000"))
        self.assertTrue(any("fifteen" in p for p in fleet.check(d)))

    def test_the_verdict_turns_on_the_judge(self):
        m = fleet.money(self.d)
        self.assertEqual(m["margin"], 1)
        self.assertEqual(m["verdict"], "keep the loop")
        self.assertAlmostEqual(m["multiple"], 15.0, places=4)
        self.assertAlmostEqual(m["pass_multiple"], 14.0, places=2)
        self.assertAlmostEqual(m["configs"][0]["bill"], 0.48, places=2)
        self.assertAlmostEqual(m["configs"][1]["bill"], 7.20, places=2)

    def test_a_margin_beyond_the_disagreement_buys_the_fleet(self):
        d = fleet.parse(FLEET_COMPARISON.replace("JUDGE DISAGREED: 1",
                                                 "JUDGE DISAGREED: 0"))
        self.assertEqual(fleet.money(d)["verdict"], "build the fleet")


AFTERNOON_LIST = """THE EIGHT CHANGES - one afternoon

REVIEW SHARE: 33
COST PER TASK: 0.41

ITEM: 1 write the check before the work
MINUTES: 20
DONE: yes

ITEM: 2 keep the ledger from the first day
MINUTES: 20
DONE: yes

ITEM: 3 start with the smallest model
MINUTES: 20
DONE: yes

ITEM: 4 measure the edge with a probe
MINUTES: 20
DONE: no

ITEM: 5 price the judgement not the hours
MINUTES: 25
DONE: no

ITEM: 6 write the continuity file
MINUTES: 20
DONE: yes

ITEM: 7 refuse the work that needs a licence
MINUTES: 30
DONE: yes

ITEM: 8 disclose the agent's part in writing
MINUTES: 20
DONE: yes
"""


class TestAfternoonList(unittest.TestCase):
    """The list becomes the afternoon's cost, the share done and the item still undone."""

    def setUp(self):
        self.d = afternoon.parse(AFTERNOON_LIST)

    def test_the_eight_come_out_of_the_scan(self):
        self.assertEqual(self.d["missing"], [])
        self.assertEqual(len(self.d["items"]), 8)
        self.assertEqual(self.d["review_share"], 33.0)
        self.assertEqual(self.d["cost_per_task"], 0.41)
        self.assertEqual([i["no"] for i in self.d["items"]],
                         list(range(1, 9)))

    def test_the_shipped_list_passes(self):
        self.assertEqual(afternoon.check(self.d), [])

    def test_a_list_past_the_afternoon_fails(self):
        d = afternoon.parse(AFTERNOON_LIST.replace("MINUTES: 30", "MINUTES: 90"))
        self.assertTrue(any("afternoon" in p for p in afternoon.check(d)))

    def test_the_cost_and_the_item_still_undone(self):
        m = afternoon.money(self.d)
        self.assertEqual(m["minutes"], 175)
        self.assertAlmostEqual(m["cost"], 131.25, places=2)
        self.assertEqual(m["done"], 6)
        self.assertEqual(m["next"]["no"], 4)
        self.assertTrue(m["depends_done"])

    def test_the_three_the_others_depend_on(self):
        d = afternoon.parse(AFTERNOON_LIST.replace(
            "ITEM: 6 write the continuity file\nMINUTES: 20\nDONE: yes",
            "ITEM: 6 write the continuity file\nMINUTES: 20\nDONE: no"))
        self.assertFalse(afternoon.money(d)["depends_done"])

if __name__ == "__main__":
    unittest.main()
