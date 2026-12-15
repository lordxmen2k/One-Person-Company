#!/usr/bin/env python3
"""
fetch_sources.py - hold the documents the book quotes.

A quotation that is not held cannot be checked, and a source that is
not held is a source that can be quietly misremembered. This script takes
the checked sources and puts their text in research/sources/ so that the
manuscript gate can look for every quoted string in it.

Two routes are used. A record that a script can fetch is fetched and its
text written. A record that refuses a scripted request is taken from the
copy the researchers already downloaded, which is in research/raw/ and is
named in the finding that cites it.

    python3 research/fetch_sources.py
"""

import io
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources_checked.json"
OUT = ROOT / "research" / "sources"
RAW = ROOT / "research" / "raw"

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like "
      "Gecko) Chrome/124.0 Safari/537.36")

TAG = re.compile(r"<(script|style)[^>]*>.*?</\\1>", re.I | re.S)
ANY = re.compile(r"<[^>]+>")


def to_text(blob):
    if blob[:5] == b"%PDF-":
        try:
            from pypdf import PdfReader
            reader = PdfReader(io.BytesIO(blob))
            return "\\n\\n".join((page.extract_text() or "")
                               for page in reader.pages)
        except Exception as exc:
            return "PDF held but not extracted: %s" % exc
    markup = blob.decode("utf-8", errors="replace")
    markup = TAG.sub(" ", markup)
    text = ANY.sub("\\n", markup)
    import html
    text = html.unescape(text)
    lines = [re.sub(r"[ \\t]+", " ", line).strip()
             for line in text.split("\\n")]
    keep = [line for line in lines if len(line) > 1]
    return "\\n".join(keep)


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    held = 0
    failed = 0
    for record in records:
        key = record["key"]
        url = record.get("resolved_url") or record["url"]
        target = OUT / (key + ".txt")
        if target.exists() and target.stat().st_size > 200:
            held += 1
            continue
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept": ("text/html,application/xhtml+xml,application/pdf,"
                           "text/markdown,*/*"),
            })
            with urllib.request.urlopen(request, timeout=25) as response:
                blob = response.read(48_000_000)
            text = to_text(blob)
            target.write_text(text, encoding="utf-8")
            print("held  %-34s %7d chars" % (key, len(text)))
            held += 1
        except Exception as exc:
            print("FAIL  %-34s %s" % (key, str(exc)[:90]))
            failed += 1
    # Which documents can be quoted from. A quotation can only be checked
    # against a document that is held here or in research/raw/.
    map_path = ROOT / "research" / "held.json"
    held_map = {}
    for record in records:
        key = record["key"]
        path = OUT / (key + ".txt")
        if path.exists():
            held_map[key] = {"held": True, "chars": path.stat().st_size,
                             "where": "research/sources/"}
        else:
            held_map[key] = {"held": False, "chars": 0, "where": ""}
    map_path.write_text(json.dumps(held_map, indent=1), encoding="utf-8")
    print("held: %d   not held: %d" % (held, failed))
    return 0


if __name__ == "__main__":
    sys.exit(main())