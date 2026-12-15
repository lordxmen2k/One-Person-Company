#!/usr/bin/env python3
"""
fetch_sources.py - hold the documents the book quotes.

A quotation that is not held cannot be checked, and a source that is
not held is a source that can be quietly misremembered. This script
takes the checked sources and puts their text in research/sources/ so
that the manuscript gate can look for every quoted string in it.

    python3 research/fetch_sources.py
"""

import html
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
            import io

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
    lines = [re.sub(r"[ \t]+", " ", line).strip()
             for line in text.split("\n")]
    keep = [line for line in lines if len(line) > 1]
    return "\n".join(keep)


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    held = failed = 0
    for record in records:
        key = record["key"]
        url = record.get("final_url") or record["url"]
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Accept": "text/html,application/xhtml+xml,application/pdf,*/*",
            })
            with urllib.request.urlopen(request, timeout=60) as response:
                blob = response.read(12_000_000)
            text = to_text(blob)
            (OUT / (key + ".txt")).write_text(text, encoding="utf-8")
            print("held  %-34s %7d chars" % (key, len(text)))
            held += 1
        except Exception as exc:
            print("FAIL  %-34s %s" % (key, str(exc)[:90]))
            failed += 1
    print("held: %d   failed: %d" % (held, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
