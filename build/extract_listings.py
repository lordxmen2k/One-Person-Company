#!/usr/bin/env python3
"""Extract the code listings the book prints from the repository's code.

Every listing is a top-level definition (a function, a class or a module)
taken byte-for-byte from code/ by AST, never retyped. The gate compares the
files in source/listings/ with the code again on every run, so a chapter
cannot print a listing that is no longer the repository's code.

Usage: python3 build/extract_listings.py
"""
import ast
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CODE = ROOT / "code"
OUT = ROOT / "source" / "listings"
INDEX = ROOT / "build" / "listings_index.json"

# name -> (module, symbol or None for the whole module)
LISTINGS = {
    "config": ("config.py", None),
    "agentkit_client": ("agentkit.py", "Client"),
    "agentkit_ledger": ("agentkit.py", "Ledger"),
    "agentkit_task": ("agentkit.py", "Task"),
    "agentkit_run_task": ("agentkit.py", "run_task"),
    "recipes_scope": ("recipes.py", "scope_engagement"),
    "recipes_research": ("recipes.py", "research_brief"),
    "recipes_produce": ("recipes.py", "produce"),
    "recipes_review": ("recipes.py", "review"),
    "recipes_provenance": ("recipes.py", "provenance"),
    "recipes_ledger": ("recipes.py", "ledger_entries"),
    "recipes_cost": ("recipes.py", "cost_of"),
    "recipes_client": ("recipes.py", "make_client"),
}

# One program per chapter: discovered, so a new chapter is a new file.
for _chapter in sorted((CODE / "chapters").glob("ch*.py")):
    LISTINGS[_chapter.stem] = ("chapters/" + _chapter.name, None)


def extract(module_text, symbol):
    if symbol is None:
        return module_text.rstrip("\n") + "\n"
    tree = ast.parse(module_text)
    for node in tree.body:
        if getattr(node, "name", None) == symbol:
            segment = ast.get_source_segment(module_text, node)
            return segment.rstrip("\n") + "\n"
    raise SystemExit("symbol %s not found" % symbol)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cache = {}
    index = {}
    for name, (module, symbol) in sorted(LISTINGS.items()):
        if module not in cache:
            cache[module] = (CODE / module).read_text(encoding="utf-8")
        text = extract(cache[module], symbol)
        (OUT / (name + ".txt")).write_text(text, encoding="utf-8")
        index[name] = {
            "module": module,
            "symbol": symbol,
            "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "lines": text.count("\n"),
        }
    INDEX.write_text(json.dumps(index, indent=1) + "\n", encoding="utf-8")
    print("wrote %d listings to source/listings/" % len(index))


if __name__ == "__main__":
    main()
