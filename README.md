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
    python3 -m unittest discover -s tests     # 20 tests
    cd ..
    python3 code/opc.py setup                 # the engine profiles and the four settings
    python3 code/opc.py --offline scope examples/larkspur/brief.txt --out examples/larkspur/scope.json

Python 3, standard library only. The recipes run from code/opc.py against a
worked job in examples/larkspur/: one firm, one client, one job. Each recipe
is one command with the same shape: a specification the agent is given, a
check that decides whether the result is any good, a budget the attempt may
not exceed, and a ledger line for what it cost. Add --offline to any command
to run it against code/stub_server.py, the stand-in that answers in the same
wire format with a saved set of realistic artifacts: no account, no key, no
network.

Two engines are wired: the chat-completions shape that OpenAI and Ollama
publish, and the Messages shape that Anthropic publishes. Google's three
models are priced in code/config.py and have no client in this repository.
The twelve engine profiles carry the list prices each provider published on
15 December 2026. Choose one with OPC_PROFILE, or set OPC_BASE_URL,
OPC_MODEL, OPC_STYLE, OPC_API_KEY and the prices yourself. The credential is
read from the environment and never written to a file.

The book prints two kinds of material: listings, which build/extract_listings.py
takes byte-for-byte from code/, and transcripts, which build/capture_samples.py
produces by running the commands and saving the output they gave. The
manuscript gate compares both with the repository on every run.

## The book

    ./build.sh                                # typesets output/one-person-company.pdf
    python3 build/check_manuscript.py         # the manuscript gate
    python3 build/verify.py                   # the PDF gate

Thirty-eight recipes in five parts: I The Kitchen (1-7), II The Work (8-18),
III The Trades (19-28), IV The Law (29-34), V The Limits (35-38); plus the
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
    research/outline.md            thirty-eight recipes in five parts

## Status

Edition 1 is on main: 37 recipes, 275 pages, two gates passing, attached to the
release [v1.0.0](https://github.com/lordxmen2k/One-Person-Company/releases/tag/v1.0.0).
Edition 2 is being built on the branch \`edition-2\` in a new shape: a real
command line, a worked job, captured transcripts in place of wall-to-wall
listings, priced engine profiles with a local path, and one short why box per
chapter. The pilot is the CLI, Chapter 7 (Choose your engine) and Chapter 9
(Scoping an engagement); the other 36 chapters are converted once the shape is
agreed. The DOI is 10.5281/zenodo.25262987.

## Licence

Apache License 2.0. The DOI of the record, 10.5281/zenodo.25262987, is the
record for this edition.
