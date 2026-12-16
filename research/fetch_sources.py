#!/usr/bin/env python3
"""
fetch_sources.py - hold the documents the book quotes.

A quotation that is not held cannot be checked, and a source that is
not held is a source that can be quietly misremembered. This script takes
the checked sources and puts their text in research/sources/ so that the
manuscript gate can look for every quoted string in it.

    python3 research/fetch_sources.py

Every source is re-fetched from its resolved address. HTML is reduced to
text by removing script/style blocks, replacing tags with newlines and
unescaping entities; PDFs are read with pypdf. Standard library only
apart from pypdf.
"""

import concurrent.futures
import html
import io
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources_checked.json"
OUT = ROOT / "research" / "sources"

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like "
      "Gecko) Chrome/124.0 Safari/537.36")

TAG = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.I | re.S)
ANY = re.compile(r"<[^>]+>")


def to_text(blob):
    if blob[:5] == b"%PDF-":
        try:
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(blob))
            return "\n\n".join((page.extract_text() or "")
                               for page in reader.pages)
        except Exception as exc:
            return "PDF held but not extracted: %s" % exc
    markup = blob.decode("utf-8", errors="replace")
    markup = TAG.sub(" ", markup)
    text = ANY.sub("\n", markup)
    text = html.unescape(text)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    keep = [line for line in lines if len(line) > 1]
    return "\n".join(keep)


def fetch(record):
    key = record["key"]
    url = record.get("resolved_url") or record["url"]
    try:
        request = urllib.request.Request(url, headers={
            "User-Agent": UA,
            "Accept": ("text/html,application/xhtml+xml,application/pdf,"
                       "text/markdown,*/*"),
        })
        with urllib.request.urlopen(request, timeout=45) as response:
            blob = response.read(48_000_000)
        text = to_text(blob)
        if len(text) < 60:
            return key, None, "too short (%d chars)" % len(text)
        return key, text, None
    except Exception as exc:
        return key, None, str(exc)[:140]


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    held_map = {}
    ok = 0
    bad = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        futures = {pool.submit(fetch, r): r for r in records}
        for future in concurrent.futures.as_completed(futures):
            record = futures[future]
            key, text, err = future.result()
            if text is not None:
                (OUT / (key + ".txt")).write_text(text, encoding="utf-8")
                held_map[key] = {"held": True, "chars": len(text),
                                 "where": "research/sources/"}
                ok += 1
                print("held  %-52s %8d chars" % (key[:52], len(text)), flush=True)
            else:
                path = OUT / (key + ".txt")
                if path.exists():
                    path.unlink()
                held_map[key] = {"held": False, "chars": 0, "where": ""}
                bad += 1
                print("FAIL  %-52s %s" % (key[:52], err), flush=True)
    ordered = {r["key"]: held_map[r["key"]] for r in records}
    (ROOT / "research" / "held.json").write_text(
        json.dumps(ordered, indent=1) + "\n", encoding="utf-8")
    print("held: %d   not held: %d" % (ok, bad))
    return 0


if __name__ == "__main__":
    sys.exit(main())
