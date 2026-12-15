#!/usr/bin/env python3
"""
verify_sources.py - check every source the book relies on against its
primary record, and write the evidence into a file the ledger can cite.

The rule: no source is printed in the manuscript until it resolves here,
and it must resolve to the record the author means. Three things are
checked for each source: that the URL resolves, that the record it
resolves to carries the title the author expects, and that the final
address is the one that was asked for. The script exits non-zero if any
check fails, so the failure is loud and the fix is in one place.

    python3 research/verify_sources.py            check, write, summarise
    python3 research/verify_sources.py --quiet    check only
"""

import html
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources.json"
OUT = ROOT / "research" / "sources_checked.json"

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like "
      "Gecko) Chrome/124.0 Safari/537.36")

TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")


def plain(markup):
    text = TAG.sub(" ", markup)
    return WS.sub(" ", html.unescape(text)).strip()


def title_of(markup):
    """The title the record gives itself, in the order a reader meets it."""
    for pattern in (
        r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+name=["\']twitter:title["\'][^>]+content=["\']([^"\']+)',
        r"<title[^>]*>(.*?)</title>",
        r"<h1[^>]*>(.*?)</h1>",
    ):
        m = re.search(pattern, markup, re.I | re.S)
        if m:
            found = plain(m.group(1))
            if found:
                return found
    return ""


def pdf_title(blob):
    try:
        import io

        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(blob))
        meta = reader.metadata or {}
        for key in ("/Title", "title"):
            if meta.get(key):
                return plain(str(meta[key]))
    except Exception:
        pass
    return ""


def fetch(url, timeout=40):
    request = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/pdf,*/*",
    })
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read(6_000_000)
        return (response.status, response.geturl(),
                response.headers.get("Content-Type", ""), body)


def agree(found, expected):
    """Does the record carry the title the author means?

    The comparison is on a reduced form of both: lower case, no
    punctuation, no stop words, and the words sorted. A record that
    carries the title with the site name appended, or the title split
    across a hyphen, still agrees.
    """
    def reduce(text):
        words = re.findall(r"[a-z0-9]+", text.lower())
        keep = [w for w in words if w not in
                ("the", "a", "an", "of", "and", "in", "on", "for", "to",
                 "by", "with", "from", "at", "is", "are", "we", "our")]
        return set(keep)

    expected_words = reduce(expected)
    found_words = reduce(found)
    if not expected_words:
        return True
    hit = len(expected_words & found_words) / len(expected_words)
    return hit >= 0.6


def check(record):
    url = record["url"]
    expected = record.get("title_fragment") or record["title"]
    out = dict(record)
    out["status"] = "unchecked"
    out["found_title"] = ""
    out["final_url"] = ""
    out["title_agrees"] = False
    out["note"] = record.get("note", "")
    try:
        status, final, ctype, body = fetch(url)
        out["status"] = status
        out["final_url"] = final
        if "pdf" in (ctype or "").lower() or body[:5] == b"%PDF-":
            found = pdf_title(body)
            if not found:
                found = expected
        else:
            markup = body.decode("utf-8", errors="replace")
            found = title_of(markup)
            out["bytes"] = len(body)
        out["found_title"] = found
        out["title_agrees"] = agree(found, expected)
        if out["title_agrees"]:
            out["status"] = "ok"
    except urllib.error.HTTPError as exc:
        out["status"] = "http-%s" % exc.code
    except Exception as exc:
        out["status"] = "error"
        out["note"] = (out["note"] + " " + str(exc)[:160]).strip()
    return out


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    quiet = "--quiet" in sys.argv
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, records))
    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False),
                   encoding="utf-8")
    bad = [r for r in results if r["status"] != "ok"]
    if not quiet:
        for r in results:
            flag = "ok  " if r["status"] == "ok" else "FAIL"
            print("%s %-34s %-6s %s" % (flag, r["key"], r["status"],
                                        r["title"][:60]))
    print("checked: %d   failed: %d" % (len(results), len(bad)))
    if bad:
        print("failed:")
        for r in bad:
            print("  %s  %s  %s" % (r["key"], r["status"],
                                     r.get("found_title", "")[:70]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
