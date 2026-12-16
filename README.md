# The One-Person Company

**What It Takes to Run a Business Whose Workers Are Agents.**

A book of recipes, and the code that runs them.

## The question

A single person, working with a fleet of AI agents, can now operate a business
that used to need a firm. The sentence is common. This book asks what it takes
to make it true, and where it stops being true.

It is a recipe book. Every chapter is a recipe with the same five parts, in
the same order: the situation, what you need, how to execute, how you know it
worked, and when it goes wrong. The argument is carried inside the recipes,
in the boxed reasons that carry the evidence and the limit.

It rests on 209 primary sources, every one fetched and its title confirmed
against the record itself. The ledger is in research/. Where the evidence is
absent the book says so: no count of one-person companies exists, buyers of
agent-assisted work are not getting a discount, the measured frontier of an
agent's unaided work is about forty hours at half reliability (not the same as
reliable), and firms with no employees have the lowest survival rate of any
size class.

## The code

    cd code
    python3 -m unittest discover -s tests     # 12 tests
    python3 stub_server.py --port 8099        # local stand-in, no account, no key

Python 3.11 or later, standard library only. The repository implements six
recipes (scope, research, produce, review, provenance, ledger) with one shape:
a specification the agent is given, a check that decides whether the result is
any good, and a budget the attempt may not exceed. The book prints the central
functions; build/extract_listings.py takes every printed listing byte-for-byte
from code/, and the manuscript gate compares them again on every run.

To connect a provider instead of the stand-in, set the four settings in the
environment: OPC_BASE_URL, OPC_MODEL, OPC_API_KEY, and the prices in
code/config.py. The credential is never written to a file.

## The book

    ./build.sh                                # typesets output/one-person-company.pdf
    python3 build/check_manuscript.py         # the manuscript gate
    python3 build/verify.py                   # the PDF gate

Thirty-seven recipes in five parts: I The Kitchen (1-6), II The Work (7-17),
III The Trades (18-27), IV The Law (28-33), V The Limits (34-37); plus the
front matter and the back matter (glossary, the printed source list, a note on
what was not established, colophon, index). Two covers: a cover illustration
drawn for this title and typography set in the book's own faces.

## The research

    research/source_ledger.md      209 sources: address, how the title was confirmed, held or not
    research/FINDINGS.md           the consolidated dossier: what the evidence supports and refuses
    research/findings/             the eight domain reports, verbatim
    research/citation_index.md     every title the book may cite
    research/sources/              the full texts that may be quoted
    research/held.json             which sources are held
    research/verify_sources.py     resolve every address and confirm its title
    research/fetch_sources.py      hold the full text for the manuscript gate
    research/build_ledger.py       regenerate the printed ledger
    research/outline.md            thirty-seven recipes in five parts

## Status

The book is finished and builds: 37 recipes, 275 pages, two gates passing. The
printed PDF is attached to the release [v1.0.0](https://github.com/lordxmen2k/One-Person-Company/releases/tag/v1.0.0).
The DOI is 10.5281/zenodo.25262987.

## Licence

Apache License 2.0. The DOI of the record, 10.5281/zenodo.25262987, is the
record for this edition.
