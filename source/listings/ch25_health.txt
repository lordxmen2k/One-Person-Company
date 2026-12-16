"""One appointment letter, from the scan to the listing's load.

A practice sends letters, and the letters arrive back as scans. This
program runs the OCR engine over an appointment letter, takes the patient
reference, the two dates and the notice period out of the text, checks the
arithmetic a surgery relies on (the appointment is after the letter, the
notice it states is at least 48 hours), and prices the typing it replaces:
minutes a letter by hand and with an agent draft, the letters a week, the
hours and the wage they carry. It reads dates and instructions only: no
clinical decision is taken or suggested by this program.

    python3 code/chapters/ch25_health.py

It needs tesseract on the PATH and the standard library. It writes
examples/health/letter.json.
"""

import datetime
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/health/letter.png")
OUT = pathlib.Path("examples/health/letter.json")

LETTERS_WEEK = 180    # letters a week through the surgery
WAGE_HOUR = 18.00     # the hourly cost of the person who types them, GBP
HAND, DRAFT, REVIEW = 7, 1, 3    # minutes a letter: by hand, drafted, reviewed
COST = 0.01           # what the ledger says one letter's draft costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The reference, the dates, the clinic and the instructions on the letter."""
    d = {"missing": []}
    m = re.search(r"Patient reference:\s*([A-Z]{2}-?\d+)", text)
    d["reference"] = m.group(1) if m else None
    m = re.search(r"Date of letter:\s*(\d{1,2} \w+ \d{4})", text)
    d["written"] = datetime.datetime.strptime(m.group(1), "%d %B %Y").date() if m else None
    m = re.search(r"Appointment:\s*\w+\s+(\d{1,2} \w+ \d{4})\s+at\s+(\d{2}:\d{2})", text)
    d["when"] = (datetime.datetime.strptime(m.group(1), "%d %B %Y").date(),
                 m.group(2)) if m else (None, None)
    m = re.search(r"Clinic:\s*(.+)$", text, re.M)
    d["clinic"] = m.group(1).strip() if m else None
    m = re.search(r"at least\s*(\d+)\s*hours before", text)
    d["notice"] = int(m.group(1)) if m else None
    m = re.search(r"follow-up is due\s*(\d+)\s*months?", text)
    d["follow_up"] = int(m.group(1)) if m else None
    m = re.search(r"Please bring:\s*(.+)$", text, re.M)
    d["bring"] = m.group(1).strip() if m else None
    for key in ("reference", "written", "clinic", "notice", "follow_up", "bring"):
        if not d[key]:
            d["missing"].append(key)
    if d["when"][0] is None:
        d["missing"].append("appointment")
        return d
    return d


def check_letter(d):
    """The arithmetic of a letter: it is sent before the appointment, the
    notice it states is at least 48 hours, and the follow-up has a month."""
    problems = []
    if d["when"][0] <= d["written"]:
        problems.append("the appointment is not after the letter is written")
    if d["notice"] < 48:
        problems.append("the notice given is less than 48 hours")
    if not (1 <= d["follow_up"] <= 24):
        problems.append("the follow-up interval is not a number of months")
    return problems


def priced(letters_week, wage_hour, cost):
    """Hours and money a week: typing by hand against a drafted letter."""
    hand, with_it = letters_week * HAND, letters_week * (DRAFT + REVIEW)
    return {"hand": hand, "with_it": with_it, "drafted": letters_week * DRAFT,
            "reviewed": letters_week * REVIEW,
            "hours": (hand / 60.0, with_it / 60.0),
            "wage": (hand / 60.0 * wage_hour, with_it / 60.0 * wage_hour),
            "saving": (hand - with_it) / 60.0 * wage_hour - letters_week * cost,
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["a drafted letter has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan        %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check       FAILED — the letter did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("letter      %s, written %s" % (d["reference"], d["written"].strftime("%-d %B %Y")))
    print("appointment %s at %s — %s"
          % (d["when"][0].strftime("%-d %B %Y"), d["when"][1], d["clinic"]))
    print("instructions %s" % d["bring"])
    print("notice      %d hours, follow-up in %d months" % (d["notice"], d["follow_up"]))
    problems = check_letter(d)
    print("check       letter %s" % ("passed — the appointment is after the letter, "
          "the notice is 48 hours or more and the follow-up is a month count"
          if not problems else "FAILED — " + "; ".join(problems)))
    p = priced(LETTERS_WEEK, WAGE_HOUR, COST)
    print("typing      one letter: %d minutes by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  letters a week     %d" % LETTERS_WEEK)
    print("  hours a week       %.1f → %.1f" % p["hours"])
    print("  wage a week     {:>8,.2f} → {:>8,.2f}".format(*p["wage"]))
    print("  saving a week        {:>9,.2f}".format(p["saving"]))
    print("check       typing %s" % ("passed — every drafted letter is reviewed and "
          "the week is not longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "reference": d["reference"],
        "written": str(d["written"]), "appointment": str(d["when"][0]),
        "at": d["when"][1], "clinic": d["clinic"], "notice_hours": d["notice"],
        "follow_up_months": d["follow_up"], "letters_a_week": LETTERS_WEEK,
        "hours_a_week": list(p["hours"]), "saving_a_week": p["saving"],
        "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote       %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] else 0)


if __name__ == "__main__":
    main()
