#!/usr/bin/env python3
"""opc — the command line the recipes run behind.

Every recipe in the book is one of these commands. Each one reads a file,
calls the model with a specification, checks the result, writes the
artifact and records what happened in the ledger.

    python3 code/opc.py setup
    python3 code/opc.py --offline scope examples/larkspur/brief.txt

--offline starts the stand-in that ships in code/ on a free port and runs
against it. Nothing leaves the machine and nothing is charged; the
artifact, the check verdict and the ledger are the same as on a paid run.

Set OPC_PROFILE to one of the engine profiles in profiles.py to run against a real
provider, or set OPC_BASE_URL, OPC_MODEL, OPC_API_KEY and the price table
yourself.
"""

import argparse
import json
import pathlib
import sys

import agentkit
import config
import recipes


# ------------------------------------------------------------------ output

def line(label, text):
    print("%-9s%s" % (label, text))


def read(path):
    return pathlib.Path(path).read_text(encoding="utf-8")


def question_of(argument):
    """A question either as text or as a file, whichever was given."""
    p = pathlib.Path(argument)
    if p.is_file():
        return p.read_text(encoding="utf-8").strip()
    return argument


_SERVERS = []


def build_client(args):
    """The client for this run, and a server to stop afterwards."""
    server = None
    if args.offline:
        import stub_server
        server, thread, base = stub_server.serve(0)
        _SERVERS.append(server)
        meter = agentkit.CostMeter(
            input_price=config.PRICES["input_per_mtok"],
            output_price=config.PRICES["output_per_mtok"])
        client = agentkit.Client(base, "stub-model", api_key="stand-in",
                                 meter=meter, style="openai")
        return client, server
    if not config.BASE_URL:
        raise SystemExit(
            "OPC_PROFILE=%s has no client wiring in this repository yet. "
            "Use --offline to rehearse, or set OPC_BASE_URL to an endpoint "
            "you have." % config.PROFILE)
    if not config.API_KEY:
        raise SystemExit(
            "OPC_API_KEY is not set. The key is read from the environment "
            "and never from a file: export OPC_API_KEY=... (or "
            "ANTHROPIC_API_KEY / OPENAI_API_KEY).")
    return recipes.make_client(), server


def engine_label(args):
    if args.offline:
        return "stand-in (offline) · model stub-model"
    return "%s · model %s" % (config.PROVIDER, config.MODEL)


def prices_line():
    if config.PROFILE:
        row = config.PROFILES[config.PROFILE]
        return ("%s list prices taken %s: $%.2f in / $%.2f out per million "
                "tokens" % (row["provider"], row["taken"],
                            row["input_per_mtok"], row["output_per_mtok"]))
    return "no charge: the stand-in spends nothing (set OPC_PROFILE to price the same usage)"


def receipt_line(cost):
    return ("%d call%s · %d tokens in · %d tokens out · $%.4f"
            % (cost["calls"], "" if cost["calls"] == 1 else "s",
               cost["input_tokens"], cost["output_tokens"],
               cost["cost_usd"]))


def show_run(out, args, ledger_before, artifact_name="", wrote="", body=""):
    print()
    line("engine", engine_label(args))
    line("task", out["task"])
    line("run", out["run"])
    print()
    print(json.dumps(out["result"], indent=2, ensure_ascii=False))
    print()
    line("check", "%s — %s" % ("passed" if out["passed"] else "FAILED",
                               out["verdict"]))
    line("receipt", receipt_line(out["cost"]))
    line("prices", prices_line())
    after = len(agentkit.Ledger(config.LEDGER).read())
    line("ledger", "%s — %d lines added"
         % (config.LEDGER, after - ledger_before))
    if wrote:
        line("wrote", wrote)
    if body:
        line("body", body)
    return 0 if out["passed"] else 1


def write_artifact(path, result):
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                 encoding="utf-8")
    return str(p)


# ---------------------------------------------------------------- commands

def cmd_price(args):
    """A token count, priced at every engine in the profiles."""
    counts = (args.input_tokens, args.output_tokens)
    print("tokens   %s in · %s out" % (f"{counts[0]:,}", f"{counts[1]:,}"))
    print("  %-20s %-14s %-18s %-8s %-8s %s" % (
        "profile", "provider", "model", "in", "out", "cost"))
    for name in sorted(config.PROFILES):
        row = config.PROFILES[name]
        cost = (counts[0] * row["input_per_mtok"]
                + counts[1] * row["output_per_mtok"]) / 1000000
        print("  %-20s %-14s %-18s $%-7.2f $%-7.2f $%.4f" % (
            name, row["provider"], row["model"], row["input_per_mtok"],
            row["output_per_mtok"], cost))
    print("  prices taken %s; the same tokens, the same job, twelve engines"
          % config.PROFILES["openai-luna"]["taken"])
    return 0


def cmd_setup(args):
    print("engine profiles (list prices published on the date shown, USD "
          "per million tokens)")
    print("  %-20s %-12s %-18s %-8s %-8s %-8s" % (
        "profile", "provider", "model", "in", "out", "style"))
    for name in sorted(config.PROFILES):
        row = config.PROFILES[name]
        print("  %-20s %-12s %-18s $%-7.2f $%-7.2f %s" % (
            name, row["provider"], row["model"], row["input_per_mtok"],
            row["output_per_mtok"], row["style"]))
    print()
    print("current settings")
    line("profile", config.PROFILE or "(not set — using the stand-in)")
    line("provider", config.PROVIDER)
    line("base url", config.BASE_URL or "(none)")
    line("model", config.MODEL)
    line("style", config.STYLE)
    line("api key", "set" if config.API_KEY else
         "not set (export OPC_API_KEY, or ANTHROPIC_API_KEY / OPENAI_API_KEY)")
    line("prices", "$%.2f in / $%.2f out per million tokens, taken %s"
         % (config.PRICES["input_per_mtok"],
            config.PRICES["output_per_mtok"], config.PRICES["taken"]))
    line("ledger", config.LEDGER)
    print()
    print("choose an engine:")
    print("  export OPC_PROFILE=anthropic-sonnet")
    print("  export OPC_API_KEY=...")
    print("  python3 code/opc.py check")
    return 0


def cmd_check(args):
    client, server = build_client(args)
    meter = client.meter
    before = meter.calls
    reply = client.text([{"role": "user",
                          "content": "Reply with the single word: ready."}])
    receipt = meter.receipt()
    print()
    line("engine", engine_label(args))
    line("reply", reply.strip()[:120])
    line("receipt", receipt_line(receipt))
    line("prices", prices_line())
    return 0


def cmd_scope(args):
    client, server = build_client(args)
    ledger = agentkit.Ledger(config.LEDGER)
    before = len(ledger.read())
    out = recipes.scope_engagement(client, ledger, read(args.brief))
    wrote = write_artifact(args.out, out["result"]) if args.out else ""
    return show_run(out, args, before, wrote=wrote)


def cmd_research(args):
    client, server = build_client(args)
    ledger = agentkit.Ledger(config.LEDGER)
    before = len(ledger.read())
    out = recipes.research_brief(client, ledger, question_of(args.question),
                                 read(args.sources))
    wrote = write_artifact(args.out, out["result"]) if args.out else ""
    return show_run(out, args, before, wrote=wrote)


def cmd_produce(args):
    client, server = build_client(args)
    ledger = agentkit.Ledger(config.LEDGER)
    before = len(ledger.read())
    out = recipes.produce(client, ledger, read(args.brief),
                          read(args.sources))
    wrote = write_artifact(args.out, out["result"]) if args.out else ""
    body = ""
    if args.body:
        p = pathlib.Path(args.body)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(out["result"]["body"].rstrip() + "\n", encoding="utf-8")
        body = str(p)
    return show_run(out, args, before, wrote=wrote, body=body)


def cmd_review(args):
    client, server = build_client(args)
    ledger = agentkit.Ledger(config.LEDGER)
    before = len(ledger.read())
    out = recipes.review(client, ledger, read(args.draft),
                         read(args.brief))
    wrote = write_artifact(args.out, out["result"]) if args.out else ""
    return show_run(out, args, before, wrote=wrote)


def cmd_provenance(args):
    client, server = build_client(args)
    ledger = agentkit.Ledger(config.LEDGER)
    before = len(ledger.read())
    out = recipes.provenance(client, ledger, args.task, args.input,
                             args.model or client.model, args.tool_calls,
                             args.checked_by)
    wrote = write_artifact(args.out, out["result"]) if args.out else ""
    return show_run(out, args, before, wrote=wrote)


def cmd_ledger(args):
    ledger = agentkit.Ledger(config.LEDGER)
    rows = recipes.ledger_entries(ledger, args.kind)
    if args.json:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        return 0
    print("%-20s %-12s %-9s %s" % ("at", "kind", "run", "summary"))
    for row in rows:
        bits = []
        for key in ("name", "step", "passed", "cost_usd", "max_dollars"):
            if key in row:
                bits.append("%s=%s" % (key, row[key]))
        print("%-20s %-12s %-9s %s" % (
            str(row.get("at", ""))[:19], row.get("kind", ""),
            row.get("run", ""), " ".join(bits)))
    return 0


def cmd_cost(args):
    ledger = agentkit.Ledger(config.LEDGER)
    rows = recipes.ledger_entries(ledger)
    print("%d ledger lines · $%.4f in total" % (len(rows),
                                                 recipes.cost_of(rows)))
    return 0


# ------------------------------------------------------------------ parsers

def build_parser():
    p = argparse.ArgumentParser(
        prog="opc", description="The recipes in The One-Person Company.")
    p.add_argument("--offline", action="store_true",
                   help="run against the built-in stand-in (no account, no key)")
    p.add_argument("--ledger", default=None,
                   help="ledger file (default: OPC_LEDGER or ~/opc-ledger.jsonl)")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("setup", help="show the engine profiles and settings")
    s.set_defaults(func=cmd_setup)

    s = sub.add_parser("price", help="price a token count at every engine")
    s.add_argument("input_tokens", type=int)
    s.add_argument("output_tokens", type=int)
    s.set_defaults(func=cmd_price)

    s = sub.add_parser("check", help="make one call and read the receipt")
    s.set_defaults(func=cmd_check)

    s = sub.add_parser("scope", help="write a scope from a client brief")
    s.add_argument("brief")
    s.add_argument("--out", default="")
    s.set_defaults(func=cmd_scope)

    s = sub.add_parser("research", help="a sourced brief with a gap list")
    s.add_argument("question", help="the question, or a file holding it")
    s.add_argument("--sources", required=True)
    s.add_argument("--out", default="")
    s.set_defaults(func=cmd_research)

    s = sub.add_parser("produce", help="a draft and its claims list")
    s.add_argument("brief")
    s.add_argument("--sources", required=True)
    s.add_argument("--out", default="")
    s.add_argument("--body", default="",
                   help="write the draft body as a text file too")
    s.set_defaults(func=cmd_produce)

    s = sub.add_parser("review", help="a machine read of a draft, with a verdict")
    s.add_argument("draft")
    s.add_argument("--brief", required=True)
    s.add_argument("--out", default="")
    s.set_defaults(func=cmd_review)

    s = sub.add_parser("provenance", help="the provenance record for a job")
    s.add_argument("task")
    s.add_argument("--input", action="append", default=[])
    s.add_argument("--model", default="")
    s.add_argument("--tool-calls", type=int, default=0)
    s.add_argument("--checked-by", required=True)
    s.add_argument("--out", default="")
    s.set_defaults(func=cmd_provenance)

    s = sub.add_parser("ledger", help="read the ledger")
    s.add_argument("--kind", default="")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_ledger)

    s = sub.add_parser("cost", help="what the work has cost so far")
    s.set_defaults(func=cmd_cost)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.ledger:
        config.LEDGER = args.ledger
    try:
        return args.func(args)
    finally:
        for server in _SERVERS:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    sys.exit(main())
