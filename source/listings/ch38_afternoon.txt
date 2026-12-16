"""One afternoon's list, from the scan to the cost of the list and the item still undone.

The last recipe is the book applied to itself: eight changes, each resting
on a finding an earlier chapter used, ordered from the cheapest to the one
that costs a relationship. This program runs the OCR engine over the list,
reads the two numbers the rest of the book produces --- the review share and
the ledger's cost per task --- reads one block per change with its minutes
and whether it is done, checks the list fits the afternoon, and prices it:
the minutes, the afternoon's cost, the share done and the first item still
undone.

    python3 code/chapters/ch38_afternoon.py

It needs tesseract on the PATH and the standard library. It writes
examples/afternoon/changes.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/afternoon/changes.png")
OUT = pathlib.Path("examples/afternoon/changes.json")

AFTERNOON = 180        # minutes the list is given
RATE = 45.00           # the operator's hour, GBP
DEPENDS = (2, 1, 6)    # the three the others depend on


def parse(text):
    """The two numbers, and one block per change with its minutes and its mark."""
    d = {"items": [], "missing": []}
    m = re.search(r"REVIEW SHARE:\s*([\d.]+)", text, re.I)
    d["review_share"] = float(m.group(1)) if m else None
    m = re.search(r"COST PER TASK:\s*([\d.]+)", text, re.I)
    d["cost_per_task"] = float(m.group(1)) if m else None
    for k, label in (("review_share", "the review share"),
                     ("cost_per_task", "the cost per task")):
        if d[k] is None:
            d["missing"].append(label)
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"ITEM:\s*(\d+)\.?\s+(.+)$", line, re.I)
        if m:
            if cur:
                d["items"].append(cur)
            cur = {"no": int(m.group(1)), "change": m.group(2).strip(),
                   "minutes": 0, "done": False}
            continue
        if cur is None:
            continue
        m = re.match(r"MINUTES:\s*(\d+)", line, re.I)
        if m:
            cur["minutes"] = int(m.group(1))
        m = re.match(r"DONE:\s*(\w+)", line, re.I)
        if m:
            cur["done"] = m.group(1).lower() == "yes"
    if cur:
        d["items"].append(cur)
    if not d["items"]:
        d["missing"].append("any change")
    return d


def check(d):
    """Eight changes in the order they are written, inside the afternoon, and
    the two numbers the list depends on written down."""
    problems = []
    if [i["no"] for i in d["items"]] != list(range(1, len(d["items"]) + 1)):
        problems.append("the items are not numbered in order")
    if len(d["items"]) != 8:
        problems.append("%d changes on a list of eight" % len(d["items"]))
    minutes = sum(i["minutes"] for i in d["items"])
    if minutes > AFTERNOON:
        problems.append("the list takes %d minutes, more than the afternoon"
                        % minutes)
    for i in d["items"]:
        if i["minutes"] <= 0:
            problems.append("item %d has no minutes" % i["no"])
    return problems


def money(d):
    """What the afternoon costs, how much of it is done and what is next."""
    minutes = sum(i["minutes"] for i in d["items"])
    done = [i for i in d["items"] if i["done"]]
    undone = [i for i in d["items"] if not i["done"]]
    return {
        "minutes": minutes, "hours": minutes / 60.0,
        "cost": minutes / 60.0 * RATE, "done": len(done),
        "share": len(done) / len(d["items"]) if d["items"] else 0.0,
        "next": min(undone, key=lambda i: i["no"]) if undone else None,
        "depends": [i for i in d["items"] if i["no"] in DEPENDS],
        "depends_done": all(i["done"] for i in d["items"]
                            if i["no"] in DEPENDS),
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the list, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    m = money(d)
    print("list     {} changes, {} minutes, {} done".format(
        len(d["items"]), m["minutes"], m["done"]))
    problems = check(d)
    print("check    list %s" % (
        "passed — the eight are numbered in order, they take {} minutes "
        "inside the afternoon, and the two numbers the list depends on are "
        "written".format(m["minutes"]) if not problems
        else "FAILED — " + "; ".join(problems)))

    print("money    {} minutes: {:.1f} hours, {:,.2f} at {:,.2f} an hour"
          .format(m["minutes"], m["hours"], m["cost"], RATE))
    print("  the two numbers   review share {:.0f} per cent, cost per task "
          "{:.2f}".format(d["review_share"], d["cost_per_task"]))
    print("  done              {} of {}, {:.0f} per cent".format(
        m["done"], len(d["items"]), 100 * m["share"]))
    if m["next"]:
        print("  the next          item {}: {}".format(m["next"]["no"],
                                                       m["next"]["change"]))
    print("  the three         items {}, the ones the others depend on: {}"
          .format(", ".join(str(i["no"]) for i in m["depends"]),
                  "done" if m["depends_done"] else "not all done"))
    money_problems = []
    if d["review_share"] <= 0 or d["cost_per_task"] <= 0:
        money_problems.append("a number the list depends on is missing or zero")
    if not m["depends_done"]:
        money_problems.append("the three the others depend on are not done")
    print("check    money %s" % (
        "passed — the afternoon costs {:,.2f}, the two numbers are written "
        "and the three the others depend on are done".format(m["cost"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "review_share": d["review_share"],
        "cost_per_task": d["cost_per_task"], "items": d["items"],
        "minutes": m["minutes"], "cost": m["cost"], "done": m["done"],
        "share_done": m["share"],
        "next": m["next"]["change"] if m["next"] else None,
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()
