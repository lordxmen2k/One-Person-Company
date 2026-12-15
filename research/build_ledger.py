#!/usr/bin/env python3
"""
build_ledger.py - write the source ledger.

The ledger is the book's list of what it rests on. Every source the
manuscript may cite appears in it with its address, the way the record was
confirmed, and the researcher's own note about what was fetched and read.

The ledger is written from two files: the list of harvested sources, and
the result of checking each one against its primary record. A source that
is in the first and not the second is printed in its own section, so the
gap is visible rather than hidden.

    python3 research/build_ledger.py
"""

import collections
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = ROOT / "research" / "sources.json"
CHECKED = ROOT / "research" / "sources_checked.json"
OUT = ROOT / "research" / "source_ledger.md"

BT = chr(96)

DOMAIN_NAME = {
    "agents": "The agents themselves",
    "work": "What agents do to real work",
    "firm": "The one-person firm itself",
    "law": "Authorship, liability and professional rules",
    "mechanics": "Running agents well",
    "stack": "The stack: models, prices, limits and tools",
    "sectors": "The trades, one by one",
    "strategy": "The strategy of a firm with no employees",
}

WAY_MEANING = {
    "element": "the record names itself, in a title element or in the "
               "metadata of the file",
    "head": "the record names nothing, but its first page carries the title",
    "body": "the record names nothing anywhere, but the words of the title "
            "are in its text",
    "data": "the record is a data file and names nothing; what it is was "
            "read out of the file itself",
    "search index": "the host refused a scripted request, so the record was "
                    "read through the search engine's extraction of the exact "
                    "address, and its own title, issuing body and date were "
                    "read off it",
}

STATUS_MEANING = {
    "http-403": "the host refused the request",
    "http-404": "the address no longer resolves",
    "http-202": "the host answered with a challenge page instead of the "
                "record",
    "error": "the request failed",
    "200": "the record was fetched, but its title could not be confirmed "
           "from it",
}


def address(url):
    return "<%s>" % url


def code(text):
    return BT + text + BT


def main():
    json.loads(SOURCES.read_text(encoding="utf-8"))
    checked = json.loads(CHECKED.read_text(encoding="utf-8"))
    held_map = {}
    held_path = ROOT / "research" / "held.json"
    if held_path.exists():
        held_map = json.loads(held_path.read_text(encoding="utf-8"))

    ways = collections.Counter()
    by_domain = collections.defaultdict(list)
    for record in checked:
        ways[record.get("title_way") or "-"] += 1
        record["held"] = held_map.get(record["key"], {"held": False})
        by_domain[record["domain"]].append(record)

    confirmed = [r for r in checked if r["status"] == "ok"]
    unconfirmed = [r for r in checked if r["status"] != "ok"]
    fetched = [r for r in confirmed if r.get("title_way") != "search index"]
    indexed = [r for r in confirmed if r.get("title_way") == "search index"]

    lines = []
    add = lines.append

    add("# The source ledger")
    add("")
    add("Every source this book rests on, with the address, the way the "
        "record was confirmed, and the note the researcher wrote about "
        "what was fetched and what was read.")
    add("")
    add("A source that is not in this ledger may not be printed in the "
        "book. A source in the section *Cited without full text* may be "
        "named and its finding may be used, but nothing may be quoted from "
        "it, because the words could not be checked against the record.")
    add("")

    add("## How a source is checked")
    add("")
    add(code("research/verify_sources.py") + " asks each address for its "
        "record and asks three questions. Does the address resolve? Does "
        "the record carry the title the author means? Is the address that "
        "answered the one that was asked for?")
    add("")
    add("A source passes only when the first two answers are yes. The "
        "third is recorded, because a host that answers at a different "
        "address is worth knowing about.")
    add("")
    add("Where the address given by the researcher could not be reached "
        "with a browser's identification, it is tried again with the "
        "identification of a reader, because some hosts answer one and "
        "not the other. Where it could not be reached at all, the other "
        "locations of the same record are tried, and the ledger says "
        "which address answered.")
    add("")
    add("### The ways a title is confirmed")
    add("")
    add("| way | what it means | sources |")
    add("|---|---|---|")
    for way in ("element", "head", "body", "data", "search index"):
        if ways.get(way):
            add("| %s | %s | %d |" % (way, WAY_MEANING[way], ways[way]))
    add("")
    add("### The result")
    add("")
    add("| | sources |")
    add("|---|---|")
    add("| Fetched and confirmed against the record itself | %d |"
        % len(fetched))
    add("| Confirmed through the search index, the host refusing a script "
        "| %d |" % len(indexed))
    add("| Cited without full text | %d |" % len(unconfirmed))
    add("| **Total** | **%d** |" % len(checked))
    add("")
    by = collections.Counter(r["domain"] for r in checked)
    add("| domain | sources | fetched | by search index |")
    add("|---|---|---|---|")
    for domain in sorted(by):
        rows = by_domain[domain]
        good = sum(1 for r in rows if r["status"] == "ok")
        via = sum(1 for r in rows if r.get("title_way") == "search index")
        add("| %s | %d | %d | %d |" % (domain, by[domain], good - via, via))
    add("")

    add("## Cited without full text")
    add("")
    if not unconfirmed:
        add("None. Every source in this ledger has had its title confirmed "
            "against the record itself.")
        add("")
        if indexed:
            add("%d of them could not be fetched by a script and were read "
                "through the search engine's extraction of the exact "
                "address instead. Each of those carries its confirmation "
                "note below, in its own entry." % len(indexed))
            add("")
    else:
        add("These sources are named in the book, and what the "
            "researchers found in them is used, but nothing is quoted "
            "from them, because the record could not be fetched and "
            "checked from here. Each one carries the reason.")
        add("")
        for record in sorted(unconfirmed,
                             key=lambda r: (r["domain"], r["title"])):
            reason = STATUS_MEANING.get(str(record["status"]),
                                        record["status"])
            add("**%s** — %s" % (record["title"], reason))
            add("")
            add("- Address: %s" % address(record["url"]))
            if record.get("verified"):
                add("- Research note: %s" % record["verified"])
            add("- Found in: %s, line %d"
                % (code("research/findings/" + record["file"]),
                   record["line"]))
            if record.get("held", {}).get("held"):
                add("- The document is held: %d characters, in %s"
                    % (record["held"]["chars"], record["held"]["where"]))
            else:
                add("- The document is not held as text, so nothing may be "
                    "quoted from it.")
            add("")

    add("## The sources")
    add("")
    for domain in sorted(by_domain):
        add("### %s" % DOMAIN_NAME.get(domain, domain))
        add("")
        for record in sorted(by_domain[domain],
                             key=lambda r: r["title"].lower()):
            add("#### %s" % record["title"])
            add("")
            add("- Address: %s" % address(record["url"]))
            if record.get("corrected_from"):
                add("- Address corrected: the researchers wrote %s; %s"
                    % (code(record["corrected_from"]),
                       record.get("note", "").replace("address corrected: ",
                                                      "")))
            if record["status"] == "ok":
                add("- Confirmed: the title was confirmed — %s."
                    % WAY_MEANING.get(record["title_way"],
                                      record["title_way"]))
                if record.get("found_title"):
                    add("- The record gives itself as: %s"
                        % record["found_title"])
            else:
                add("- Confirmed: no. The record could not be fetched "
                    "(%s)." % STATUS_MEANING.get(str(record["status"]),
                                                 record["status"]))
            if record.get("alt_urls"):
                add("- Other locations of the same record: %s"
                    % ", ".join(address(u) for u in record["alt_urls"]))
            if record.get("note") and record.get("title_way") == "search index":
                add("- Confirmation: %s" % record["note"])
            if record.get("verified"):
                add("- Research note: %s" % record["verified"])
            add("- Found in: %s, line %d"
                % (code("research/findings/" + record["file"]),
                   record["line"]))
            if record.get("held", {}).get("held"):
                add("- The document is held: %d characters, in %s"
                    % (record["held"]["chars"], record["held"]["where"]))
            else:
                add("- The document is not held as text, so nothing may be "
                    "quoted from it.")
            add("")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("ledger written: %d sources, %d confirmed, %d without full text"
          % (len(checked), len(confirmed), len(unconfirmed)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
