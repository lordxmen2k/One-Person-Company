#!/usr/bin/env python3
"""Capture the transcripts the book prints, by running the commands.

A transcript in this book is not typed by hand: it is a command that was
run in this repository and the output it gave. This script runs the whole
Larkspur job again --- scope, research, produce, review, provenance ---
and rewrites source/samples/*.txt. Everything in the output is
reproducible except the run ids, the timestamps and the host's paths,
which are the real values from the run that was made.

Usage: python3 build/capture_samples.py
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "source" / "samples"
EXAMPLES = ROOT / "examples" / "larkspur"
LEDGER = EXAMPLES / "ledger.jsonl"
OUTPUTS = ("scope.json", "research.json", "draft.json", "draft.md",
           "review.json", "provenance.json")

EXPORT = "export OPC_LEDGER=examples/larkspur/ledger.jsonl"
BRIEF = "examples/larkspur/brief.txt"
SOURCES = "examples/larkspur/sources.txt"


def env(extra=None):
    e = dict(os.environ)
    for key in ("OPC_PROFILE", "OPC_BASE_URL", "OPC_MODEL", "OPC_STYLE",
                "OPC_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"):
        e.pop(key, None)
    e["OPC_LEDGER"] = "examples/larkspur/ledger.jsonl"
    e.update(extra or {})
    return e


def run(argv, extra_env=None):
    r = subprocess.run([sys.executable, str(ROOT / "code" / "opc.py")] + argv,
                       cwd=str(ROOT), env=env(extra_env),
                       capture_output=True, text=True)
    return (r.stdout + r.stderr).strip("\n")


def cat(path):
    r = subprocess.run(["cat", path], cwd=str(ROOT), capture_output=True,
                       text=True)
    return r.stdout.rstrip("\n")


def program(relpath):
    """Run one of the chapter programs, from the repository root."""
    r = subprocess.run([sys.executable, relpath], cwd=str(ROOT), env=env(),
                       capture_output=True, text=True)
    return (r.stdout + r.stderr).strip("\n")


def write(name, blocks, header=True):
    """blocks: list of (printed command, output) pairs."""
    text = ["$ " + EXPORT, ""] if header else []
    for command, out in blocks:
        text.append("$ " + command)
        text.append(out)
        text.append("")
    body = "\n".join(text).rstrip("\n") + "\n"
    (SAMPLES / name).write_text(body, encoding="utf-8")
    print("wrote source/samples/%s (%d lines)" % (name, body.count("\n")))


def main():
    SAMPLES.mkdir(parents=True, exist_ok=True)
    for stale in ("ch08-scope-run.txt", "ch08-ledger.txt", "ch08-scope.json"):
        p = SAMPLES / stale
        if p.exists():
            p.unlink()

    # The job is run once, from an empty ledger and no outputs, so that
    # every transcript agrees with the artifacts on disk and with the
    # ledger the last transcript prints.
    for p in [LEDGER] + [EXAMPLES / name for name in OUTPUTS]:
        if p.exists():
            p.unlink()

    write("scope-brief.txt", [
        ("cat examples/larkspur/brief.txt", cat(BRIEF)),
    ], header=False)

    scope = run(["--offline", "scope", BRIEF,
                 "--out", "examples/larkspur/scope.json"])
    write("scope-run.txt", [
        ("python3 code/opc.py --offline scope examples/larkspur/brief.txt \\\n"
         "      --out examples/larkspur/scope.json", scope),
    ])
    write("scope-ledger.txt", [
        ("python3 code/opc.py --ledger examples/larkspur/ledger.jsonl ledger",
         run(["--ledger", "examples/larkspur/ledger.jsonl", "ledger"])),
    ])

    research = run(["--offline", "research", "examples/larkspur/question.txt",
                    "--sources", SOURCES,
                    "--out", "examples/larkspur/research.json"])
    write("research-run.txt", [
        ("python3 code/opc.py --offline research examples/larkspur/question.txt \\\n"
         "      --sources examples/larkspur/sources.txt \\\n"
         "      --out examples/larkspur/research.json", research),
    ])

    produce = run(["--offline", "produce", BRIEF, "--sources", SOURCES,
                   "--out", "examples/larkspur/draft.json",
                   "--body", "examples/larkspur/draft.md"])
    write("produce-run.txt", [
        ("python3 code/opc.py --offline produce examples/larkspur/brief.txt \\\n"
         "      --sources examples/larkspur/sources.txt \\\n"
         "      --out examples/larkspur/draft.json \\\n"
         "      --body examples/larkspur/draft.md", produce),
    ])

    review = run(["--offline", "review", "examples/larkspur/draft.md",
                  "--brief", BRIEF,
                  "--out", "examples/larkspur/review.json"])
    write("review-run.txt", [
        ("python3 code/opc.py --offline review examples/larkspur/draft.md \\\n"
         "      --brief examples/larkspur/brief.txt \\\n"
         "      --out examples/larkspur/review.json", review),
    ])

    provenance = run(["--offline", "provenance",
                      "AI use policy for Larkspur & Co",
                      "--input", BRIEF, "--input", SOURCES,
                      "--checked-by", "the operator",
                      "--out", "examples/larkspur/provenance.json"])
    write("provenance-run.txt", [
        ('python3 code/opc.py --offline provenance "AI use policy for Larkspur & Co" \\\n'
         "      --input examples/larkspur/brief.txt \\\n"
         "      --input examples/larkspur/sources.txt \\\n"
         "      --checked-by \"the operator\" \\\n"
         "      --out examples/larkspur/provenance.json", provenance),
    ])

    ends = run(["--ledger", "examples/larkspur/ledger.jsonl",
                "ledger", "--kind", "task.end"])
    write("job-ledger.txt", [
        ("python3 code/opc.py --ledger examples/larkspur/ledger.jsonl ledger \\\n"
         "      --kind task.end", ends),
    ])

    cost = run(["--ledger", "examples/larkspur/ledger.jsonl", "cost"])
    write("job-cost.txt", [
        ("python3 code/opc.py --ledger examples/larkspur/ledger.jsonl cost",
         cost),
    ])

    # What the whole job would cost on each engine: the five receipts add
    # up to a token count, and the count is put against every profile.
    tokens_in = tokens_out = 0
    for transcript in (scope, research, produce, review, provenance):
        m = re.search(r"(\d+) tokens in · (\d+) tokens out", transcript)
        if m:
            tokens_in += int(m.group(1))
            tokens_out += int(m.group(2))
    price = run(["price", str(tokens_in), str(tokens_out)])
    write("job-price.txt", [
        ("python3 code/opc.py price %d %d" % (tokens_in, tokens_out), price),
    ])

    setup = run(["setup"])
    write("engine-setup.txt", [("python3 code/opc.py setup", setup)])

    # One transcript per chapter program, named for its slug: the program
    # reads its own raw document and writes its own artifact.
    for path in sorted((ROOT / "code" / "chapters").glob("ch*.py")):
        rel = "code/chapters/" + path.name
        slug = path.stem.split("_", 1)[1]
        write("%s-run.txt" % slug, [(("python3 " + rel), program(rel))],
              header=False)

    plain = run(["--offline", "check"])
    priced = run(["--offline", "check"], {"OPC_PROFILE": "anthropic-sonnet"})
    write("engine-check.txt", [
        ("python3 code/opc.py --offline check", plain),
        ("OPC_PROFILE=anthropic-sonnet python3 code/opc.py --offline check",
         priced),
    ])
    return 0


if __name__ == "__main__":
    sys.exit(main())
