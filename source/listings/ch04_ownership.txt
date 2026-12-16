"""One register of the four assets, from the scan to what the hour gives away.

A competitor rents the same models at the same price, so what is still the
firm's is the four things an agent cannot hold. This program runs the OCR
engine over the register, reads the holder, the record and the test on
each of the four --- the relationship, the judgement, the provenance and
the liability --- refuses a holder who is not a person and a record that
is a chat window, and prices the difference between a scope priced as a
project and the same scope priced by the hour the agent left.

    python3 code/chapters/ch04_ownership.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/ownership/register.png")
OUT = pathlib.Path("examples/ownership/register.json")

ASSETS = ("relationship", "judgement", "provenance", "liability")
NOT_A_PERSON = ("the agent", "agent", "the model", "model", "the provider", "provider", "ai")
NOT_A_FILE = ("a chat", "chat", "a chat window", "email", "the chat", "memory", "the interface")


def parse(text):
    """The four assets with holder, record and test, the prices and the hours."""
    d = {"assets": {}, "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"([A-Za-z]+):\s*(.*)$", line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2).strip()
        if key in ASSETS:
            parts = [p.strip() for p in value.split(",")]
            while len(parts) < 3:
                parts.append("")
            d["assets"][key] = {"holder": parts[0], "record": parts[1], "test": parts[2]}
        elif key in ("project", "hourly"):
            n = re.search(r"([\d,]+(?:\.\d+)?)", value)
            if n:
                d[key] = float(n.group(1).replace(",", ""))
        elif key == "hours":
            n = re.search(r"([\d.]+)\s*by hand", value)
            k = re.search(r"([\d.]+)\s*with the agent", value)
            d["by_hand"] = float(n.group(1)) if n else None
            d["with_agent"] = float(k.group(1)) if k else None
    for key in ASSETS:
        if key not in d["assets"]:
            d["missing"].append("the %s" % key)
    for key, label in (("project", "the project price"), ("hourly", "the hourly rate"),
                       ("by_hand", "the hours by hand"), ("with_agent", "the hours with the agent")):
        if not d.get(key):
            d["missing"].append(label)
    return d


def check(d):
    """Every asset has a person, a file and a test, and the price and the hours are recorded."""
    problems = ["the register has no %s" % m for m in d["missing"]]
    for key in ASSETS:
        a = d["assets"].get(key)
        if not a:
            continue
        if a["holder"].lower() in NOT_A_PERSON:
            problems.append("the %s is held by %s" % (key, a["holder"]))
        if not a["holder"]:
            problems.append("the %s has no holder" % key)
        if not a["record"]:
            problems.append("the %s has no record" % key)
        elif a["record"].lower() in NOT_A_FILE:
            problems.append("the %s is recorded in %s, which is not a file the firm owns"
                            % (key, a["record"]))
        if not a["test"]:
            problems.append("the %s has no test" % key)
    return problems


def money(project, hourly, by_hand, with_agent):
    """The scope priced as a project against the same scope priced by the hour."""
    problems = []
    if not hourly or not by_hand:
        problems.append("a price with no hours cannot be compared")
    hour_by_hand = by_hand * hourly
    hour_with_agent = with_agent * hourly
    given_away = project - hour_with_agent
    return {"hour_by_hand": hour_by_hand, "hour_with_agent": hour_with_agent,
            "given_away": given_away,
            "share": given_away / project if project else 0.0, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → the register, tesseract" % SCAN)
    for key in ASSETS:
        a = d["assets"].get(key, {"holder": "", "record": "", "test": ""})
        print("asset     %-12s %s, in %s" % (key, a["holder"], a["record"]))
    print("prices    {:,.2f} a scope, {:.2f} an hour, {:.1f} hours by hand and {:.1f} with the agent"
          .format(d.get("project", 0.0), d.get("hourly", 0.0), d.get("by_hand", 0.0),
                  d.get("with_agent", 0.0)))
    problems = check(d)
    print("check     register %s" % ("passed — every asset has a holder who is a person, a record "
          "that is a file the firm owns, and a test" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d.get("project", 0.0), d.get("hourly", 0.0), d.get("by_hand", 0.0),
              d.get("with_agent", 0.0))
    print("money     priced as a project: {:,.2f} either way".format(d.get("project", 0.0)))
    print("  priced by the hour   {:.1f} hours at {:.2f}: {:,.2f}; {:.1f} hours with the agent: {:,.2f}"
          .format(d.get("by_hand", 0.0), d.get("hourly", 0.0), m["hour_by_hand"],
                  d.get("with_agent", 0.0), m["hour_with_agent"]))
    print("  the hour gives away  {:,.2f} of the fee, {:.0f} per cent of it, on one scope"
          .format(m["given_away"], m["share"] * 100))
    print("check     money %s" % ("passed — the project price holds while the hour falls with the "
          "agent's hours" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "assets": d["assets"],
                               "project": d.get("project"), "hourly": d.get("hourly"),
                               "by_hand": d.get("by_hand"), "with_agent": d.get("with_agent"),
                               "given_away": m["given_away"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()
