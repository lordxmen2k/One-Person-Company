#!/usr/bin/env python3
"""Capture the transcripts the book prints, by running the commands.

A transcript in this book is not typed by hand: it is a command that was
run in this repository and the output it gave. This script runs each one
again and rewrites source/samples/*.txt. Everything in the output is
reproducible except the run id, the timestamp and the host's paths, which
are the real values from the run that was made.

Usage: python3 build/capture_samples.py
"""
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "source" / "samples"
LEDGER = ROOT / "examples" / "larkspur" / "ledger.jsonl"
SCOPE = ROOT / "examples" / "larkspur" / "scope.json"

EXPORT = "export OPC_LEDGER=examples/larkspur/ledger.jsonl"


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
    out = (r.stdout + r.stderr).strip("\n")
    return out


def cat(path):
    r = subprocess.run(["cat", path], cwd=str(ROOT), capture_output=True,
                       text=True)
    return r.stdout.rstrip("\n")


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

    # The worked job is run once, from an empty ledger, so that the
    # transcript and the ledger the next transcript prints agree.
    for p in (LEDGER, SCOPE):
        if p.exists():
            p.unlink()

    write("scope-brief.txt", [
        ("cat examples/larkspur/brief.txt",
         cat("examples/larkspur/brief.txt")),
    ], header=False)

    scope = run(["--offline", "scope", "examples/larkspur/brief.txt",
                 "--out", "examples/larkspur/scope.json"])
    write("scope-run.txt", [
        ("python3 code/opc.py --offline scope examples/larkspur/brief.txt \\\n"
         "      --out examples/larkspur/scope.json", scope),
    ])

    ledger = run(["--ledger", "examples/larkspur/ledger.jsonl", "ledger"])
    write("scope-ledger.txt", [
        ("python3 code/opc.py --ledger examples/larkspur/ledger.jsonl ledger",
         ledger),
    ])

    setup = run(["setup"])
    write("engine-setup.txt", [("python3 code/opc.py setup", setup)])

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
