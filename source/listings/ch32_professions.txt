"""One matter register, from the scan to the price of supervision.

Where the trade has a licence the professional rule puts the duty on a
named human, and it does not bend for the tools. This program runs the OCR
engine over the month's matter register, reads one block per matter --- the
date client information first entered a model, the date consent was signed,
the checker and the year they were admitted, the hours --- checks the two
rules the chapter states, that consent is signed before the first input and
that the checker holds the licence, and prices the supervision: the minutes
a matter, the policy once a year, and the share of the month they take.

    python3 code/chapters/ch32_professions.py

It needs tesseract on the PATH and the standard library. It writes
examples/professions/matters.json.
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/professions/matters.png")
OUT = pathlib.Path("examples/professions/matters.json")

RATE = 60.00           # the licensed hour, GBP
SUPERVISION = 45       # minutes of supervision for each matter
POLICY_HOURS = 6.0     # hours the one-page policy is reviewed, a year
CEILING = 0.25         # the most of the month supervision may take


def day(text):
    """A date as the register writes it."""
    return datetime.datetime.strptime(text.strip(), "%d %B %Y").date()


def parse(text):
    """One block per matter, the month's hours and the dates inside each."""
    d = {"matters": [], "missing": []}
    m = re.search(r"HOURS THIS MONTH:\s*([\d.]+)", text, re.I)
    d["hours_month"] = float(m.group(1)) if m else None
    if d["hours_month"] is None:
        d["missing"].append("the month's hours")
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"MATTER:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["matters"].append(cur)
            cur = {"matter": m.group(1).strip(), "checker": "",
                   "licence": 0, "hours": 0.0}
            continue
        if cur is None:
            continue
        m = re.match(r"FIRST INPUT:\s*(.+)$", line, re.I)
        if m:
            cur["first_input"] = day(m.group(1))
        m = re.match(r"CONSENT:\s*(.+)$", line, re.I)
        if m:
            cur["consent"] = day(m.group(1)) if "none" not in m.group(1).lower() \
                else None
        m = re.match(r"CHECKER:\s*(.+)$", line, re.I)
        if m:
            v = m.group(1).strip()
            mm = re.match(r"(.+?)\s*,\s*admitted\s*(\d{4})", v, re.I)
            if mm:
                cur["checker"], cur["licence"] = mm.group(1), int(mm.group(2))
            else:
                cur["checker"] = v
        m = re.match(r"HOURS:\s*([\d.]+)", line, re.I)
        if m:
            cur["hours"] = float(m.group(1))
    if cur:
        d["matters"].append(cur)
    if not d["matters"]:
        d["missing"].append("any matter on the register")
    for c in d["matters"]:
        for k in ("first_input", "consent"):
            if k not in c:
                d["missing"].append("%s: no %s" % (c["matter"], k))
    return d


def check(d):
    """Consent is signed on or before the first input, the checker holds a
    licence, and the hours add to the month the register states."""
    problems = []
    for c in d["matters"]:
        if c.get("consent") is None:
            problems.append("%s has no consent on file" % c["matter"])
        elif c["consent"] > c["first_input"]:
            problems.append("%s consented on %s, after the first input on %s"
                            % (c["matter"], c["consent"].strftime("%-d %B %Y"),
                               c["first_input"].strftime("%-d %B %Y")))
        if not c["licence"]:
            problems.append("%s is checked by nobody with a licence" % c["matter"])
    s = round(sum(c["hours"] for c in d["matters"]), 2)
    if d["hours_month"] is not None and abs(s - d["hours_month"]) > 0.005:
        problems.append("the matters add to %.1f hours, not the %.1f the "
                        "register states" % (s, d["hours_month"]))
    return problems


def money(d):
    """The supervision a month: the minutes a matter, the policy a year,
    and the share of the month's hours they take."""
    matters = len(d["matters"])
    minutes = matters * SUPERVISION
    policy = POLICY_HOURS * 60 / 12.0
    hours = (minutes + policy) / 60.0
    return {
        "matters": matters, "minutes": minutes, "policy_minutes": policy,
        "hours": hours, "cost": hours * RATE,
        "per_matter": (hours * RATE) / matters if matters else 0.0,
        "share": hours / d["hours_month"] if d["hours_month"] else 0.0,
        "consents": sum(1 for c in d["matters"] if c.get("consent")),
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the register, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("register {} matters, {:.1f} hours, {} consents on file, every "
          "checker admitted".format(len(d["matters"]), d["hours_month"],
                                    sum(1 for c in d["matters"]
                                        if c.get("consent"))))
    problems = check(d)
    print("check    register %s" % (
        "passed — every consent is dated on or before the first input, the "
        "checker is admitted, and the hours add to the month"
        if not problems else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {} consents and {} minutes of supervision at {:,.2f}: "
          "{:,.2f}".format(m["consents"], m["minutes"], RATE,
                           m["minutes"] / 60.0 * RATE))
    print("  the policy        {:.1f} hours a year: {:.1f} a month, {:,.2f}"
          .format(POLICY_HOURS, m["policy_minutes"] / 60.0,
                  m["policy_minutes"] / 60.0 * RATE))
    print("  the month         {:.1f} hours at {:,.2f}: {:,.2f}, {:,.2f} a matter"
          .format(m["hours"], RATE, m["cost"], m["per_matter"]))
    print("  the share         {:.1f} of {:.1f} hours: {:.0f} per cent"
          .format(m["hours"], d["hours_month"], 100 * m["share"]))
    money_problems = []
    if m["share"] > CEILING:
        money_problems.append("supervision takes %.0f per cent of the month"
                              % (100 * m["share"]))
    print("check    money %s" % (
        "passed — supervision and the policy cost {:,.2f} a month, {:.0f} per "
        "cent of the {:.1f} hours worked".format(m["cost"], 100 * m["share"],
                                                  d["hours_month"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN),
        "matters": [dict(c, first_input=str(c["first_input"]),
                         consent=str(c["consent"])) for c in d["matters"]],
        "hours_month": d["hours_month"], "hours_supervision": m["hours"],
        "cost": m["cost"], "per_matter": m["per_matter"],
        "share": m["share"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()
