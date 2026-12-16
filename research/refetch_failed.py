#!/usr/bin/env python3
"""Retry the sources that failed the first fetch.

Some hosts refuse the browser identification a script sends and answer a
plain reader identification; some records live at more than one address.
For each source not held, this tries its addresses with the reader identity
and then the browser identity, writes any text found, and rewrites
research/held.json in the order of sources_checked.json.

Usage: python3 research/refetch_failed.py
"""
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "research"))
from fetch_sources import to_text  # noqa: E402

SRC = ROOT / "research" / "sources_checked.json"
OUT = ROOT / "research" / "sources"
HELD = ROOT / "research" / "held.json"

UA_READER = "Book source verification (contact: publisher@ticointernet.example)"
UA_BROWSER = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

def attempt(url, ua):
    try:
        request = urllib.request.Request(url, headers={
            "User-Agent": ua,
            "Accept": "text/html,application/xhtml+xml,application/pdf,text/markdown,*/*",
        })
        with urllib.request.urlopen(request, timeout=45) as response:
            blob = response.read(48_000_000)
        text = to_text(blob)
        if len(text) >= 60:
            return text
    except Exception:
        pass
    return None

def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    held = json.loads(HELD.read_text(encoding="utf-8"))
    recovered = 0
    for r in records:
        key = r["key"]
        if held.get(key, {}).get("held"):
            continue
        urls = []
        for u in [r.get("resolved_url"), r.get("url")] + list(r.get("alt_urls") or []):
            if u and u not in urls:
                urls.append(u)
        text = None
        for url in urls:
            text = attempt(url, UA_READER) or attempt(url, UA_BROWSER)
            if text:
                break
        if text:
            (OUT / (key + ".txt")).write_text(text, encoding="utf-8")
            held[key] = {"held": True, "chars": len(text), "where": "research/sources/"}
            recovered += 1
            print("held   %-54s %8d chars" % (key[:54], len(text)), flush=True)
        else:
            print("still  %-54s" % key[:54], flush=True)
    ordered = {r["key"]: held.get(r["key"], {"held": False, "chars": 0, "where": ""}) for r in records}
    HELD.write_text(json.dumps(ordered, indent=1) + "\n", encoding="utf-8")
    print("recovered:", recovered)

if __name__ == "__main__":
    main()
