"""One comparison, from the scan to the decision the twenty tasks buy.

A second agent is the largest discretionary purchase a firm of one can make,
so the fleet has to be measured against the loop on the same twenty tasks
under the same judge. This program runs the OCR engine over the comparison,
reads the tasks, the judge, the tasks the judge scored inconsistently and
the fee, reads each configuration's passes, tokens and wall clock, checks
the comparison is like for like, and prices the decision: tokens a pass,
the bill, cost a pass, the margin in passes and whether the margin is
larger than the judge's own disagreement.

    python3 code/chapters/ch37_fleet.py

It needs tesseract on the PATH and the standard library. It writes
examples/fleet/comparison.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/fleet/comparison.png")
OUT = pathlib.Path("examples/fleet/comparison.json")

PRICE = 2.00          # dollars a million tokens
CAP = 15.0            # the multiple of the loop's tokens the fleet may take


def usd(v):
    """An amount of dollars, as the receipts print it."""
    return "$%.2f" % v


def parse(text):
    """The tasks, the judge, the fee and one block per configuration."""
    d = {"configs": [], "missing": []}
    m = re.search(r"TASKS:\s*(\d+)", text, re.I)
    d["tasks"] = int(m.group(1)) if m else None
    m = re.search(r"JUDGE DISAGREED:\s*(\d+)", text, re.I)
    d["disagree"] = int(m.group(1)) if m else None
    m = re.search(r"FEE:\s*([\d,]+(?:\.\d{2})?)", text, re.I)
    d["fee"] = float(m.group(1).replace(",", "")) if m else None
    m = re.search(r"JUDGE:\s*(.+)$", text, re.I | re.M)
    d["judge"] = m.group(1).strip() if m else None
    for k in ("tasks", "disagree", "fee", "judge"):
        if d.get(k) is None:
            d["missing"].append(k)
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"CONFIG:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["configs"].append(cur)
            cur = {"config": m.group(1).strip(), "passes": 0, "tokens": 0,
                   "minutes": 0}
            continue
        if cur is None:
            continue
        for label, key in (("PASSES", "passes"), ("TOKENS", "tokens"),
                           ("MINUTES", "minutes")):
            m = re.match(r"%s:\s*([\d,]+)" % label, line, re.I)
            if m:
                cur[key] = int(m.group(1).replace(",", ""))
    if cur:
        d["configs"].append(cur)
    if len(d["configs"]) != 2:
        d["missing"].append("two configurations")
    return d


def check(d):
    """Like for like: two configurations on the same tasks under the same
    judge, the passes inside the twenty and the fleet inside the cap."""
    problems = []
    loop, fleet = d["configs"][0], d["configs"][1]
    for c in (loop, fleet):
        if c["passes"] > d["tasks"]:
            problems.append("%s passes %d of %d tasks"
                            % (c["config"], c["passes"], d["tasks"]))
        if c["tokens"] <= 0:
            problems.append("%s used no tokens" % c["config"])
    if not loop["tokens"] or fleet["tokens"] > CAP * loop["tokens"]:
        problems.append("the fleet runs beyond the fifteen times the cap "
                        "allows")
    return problems


def money(d):
    """Tokens a pass, the bill, cost a pass, the margin in passes against the
    judge's own disagreement, and the verdict."""
    loop, fleet = d["configs"][0], d["configs"][1]
    out = {"configs": []}
    for c in (loop, fleet):
        out["configs"].append({
            "config": c["config"], "passes": c["passes"], "tokens": c["tokens"],
            "minutes": c["minutes"],
            "per_pass": c["tokens"] / c["passes"] if c["passes"] else 0.0,
            "bill": c["tokens"] / 1e6 * PRICE,
            "cost_pass": (c["tokens"] / 1e6 * PRICE) / c["passes"]
                          if c["passes"] else 0.0,
            "minutes_pass": c["minutes"] / c["passes"] if c["passes"] else 0.0,
        })
    out["multiple"] = (fleet["tokens"] / loop["tokens"]) if loop["tokens"] else 0.0
    out["pass_multiple"] = (out["configs"][1]["per_pass"]
                            / out["configs"][0]["per_pass"]
                            if out["configs"][0]["per_pass"] else 0.0)
    out["margin"] = fleet["passes"] - loop["passes"]
    out["verdict"] = ("build the fleet"
                      if out["margin"] > d["disagree"] else "keep the loop")
    out["extra"] = fleet["tokens"] / 1e6 * PRICE - loop["tokens"] / 1e6 * PRICE
    return out


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the record, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    loop, fleet = d["configs"]
    print("record   {} tasks under {}, judge inconsistent on {}: loop {}, "
          "fleet {}".format(d["tasks"], d["judge"], d["disagree"],
                            loop["passes"], fleet["passes"]))
    problems = check(d)
    print("check    record %s" % (
        "passed — both configurations ran the same twenty under the same "
        "judge, the passes are inside the twenty and the fleet is within "
        "fifteen times the tokens" if not problems
        else "FAILED — " + "; ".join(problems)))

    m = money(d)
    a, b = m["configs"]
    print("money    loop {} of {}, {:,.0f} tokens; fleet {} of {}, {:,.0f}"
          .format(a["passes"], d["tasks"], a["tokens"], b["passes"],
                  d["tasks"], b["tokens"]))
    print("  tokens a pass     loop {:,.0f}, fleet {:,.0f}: {:.1f} times"
          .format(a["per_pass"], b["per_pass"], m["pass_multiple"]))
    print("  the bill          loop {}, fleet {} at {} a million"
          .format(usd(a["bill"]), usd(b["bill"]), usd(PRICE)))
    print("  cost a pass       {} against {}"
          .format(usd(a["cost_pass"]), usd(b["cost_pass"])))
    print("  the margin        {} pass{} against a judge inconsistent on {}: "
          "{}".format(m["margin"], "" if abs(m["margin"]) == 1 else "es",
                      d["disagree"], m["verdict"]))
    print("  the fee           {:,.2f} a converted task; the fleet's extra "
          "tokens cost {}".format(d["fee"], usd(m["extra"])))
    money_problems = []
    if m["multiple"] > CAP:
        money_problems.append("the fleet is %.1f times the loop" % m["multiple"])
    print("check    money %s" % (
        "passed — the comparison is drawn on tokens, bill and passes: {}"
        .format(m["verdict"]) if not money_problems
        else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "tasks": d["tasks"], "judge": d["judge"],
        "judge_disagreed": d["disagree"], "fee": d["fee"],
        "configs": m["configs"], "multiple": m["multiple"],
        "margin": m["margin"], "verdict": m["verdict"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()
