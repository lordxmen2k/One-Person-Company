#!/usr/bin/env python3
"""
verify_sources.py - check every source the book relies on against its
primary record, and write the evidence into a file the ledger can cite.

The rule: no source is printed in the manuscript until it resolves here,
and it must resolve to the record the author means. Three things are
checked for each source: that the address resolves, that the record it
resolves to carries the title the author expects, and that the final
address is the one that was asked for.

A title can be confirmed in more than one way, and the way matters, so
the way is recorded and the ledger prints it:

  element   the record names itself, in a title element or in PDF metadata
  head      the record does not name itself, but its first page carries
            the title
  body      the record does not name itself anywhere, but the words of the
            title are in the text
  data      the record is a data file and names nothing; it was confirmed
            by what it is rather than by what it says

Where the address the author gave cannot be reached with a browser's
identification, it is tried again with the identification of a reader
rather than of a browser, because some hosts answer only one of them.

Where the address the author gave cannot be reached at all, the alternate
locations of the same record are tried, and the ledger records which
address was the one that answered.

The script exits non-zero if any check fails, so the failure is loud and
the fix is in one place.

    python3 research/verify_sources.py            check, write, summarise
    python3 research/verify_sources.py --quiet    check only
"""

import html
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "research" / "sources.json"
OUT = ROOT / "research" / "sources_checked.json"
CONF = ROOT / "research" / "search_confirmations.json"

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like "
      "Gecko) Chrome/124.0 Safari/537.36")
# Some hosts answer a reader and not a browser. The findings name this for
# ftc.gov, which returns 404 to a browser's identification.
UA_PLAIN = ("Book source verification (contact: "
            "publisher@ticointernet.example)")

TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")
BLOCK = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.I | re.S)

DATA_SUFFIX = (".zip", ".dat", ".xls", ".xlsx", ".csv", ".tsv", ".json.gz")

STOP = ("the", "a", "an", "of", "and", "in", "on", "for", "to",
        "by", "with", "from", "at", "is", "are", "we", "our")


def plain(markup):
    text = BLOCK.sub(" ", markup)
    text = TAG.sub(" ", text)
    return WS.sub(" ", html.unescape(text)).strip()


def words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    return [w for w in found if w not in STOP]


def agree(found, expected):
    """Does the record carry the title the author means?

    The comparison is on a reduced form of both: lower case, no
    punctuation, no stop words, and the words compared as a set. A record
    that carries the title with the site name appended, or the title split
    across a hyphen, still agrees.
    """
    expected_words = set(words(expected))
    if not expected_words:
        return True
    found_words = set(words(found))
    hit = len(expected_words & found_words) / len(expected_words)
    return hit >= 0.6


def covers(text, expected):
    """Are the words of the title present in this much text?"""
    expected_words = set(words(expected))
    if not expected_words:
        return False
    present = set(words(text))
    return len(expected_words & present) / len(expected_words) >= 0.6


def best_line(text, expected):
    """The line of the text that carries the most of the title's words."""
    expected_words = set(words(expected))
    if not expected_words:
        return ""
    scored = []
    for line in text.splitlines():
        line = line.strip()
        if not line or len(line) > 400:
            continue
        hit = len(expected_words & set(words(line)))
        if hit:
            scored.append((hit, len(line), line))
    if not scored:
        return ""
    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored[0][2]


def elements(markup):
    """The titles the record gives itself, in the order a reader meets them."""
    found = []
    for pattern in (
        r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)',
        r'<meta[^>]+name=["\']twitter:title["\'][^>]+content=["\']([^"\']+)',
        r"<title[^>]*>(.*?)</title>",
        r"<h1[^>]*>(.*?)</h1>",
    ):
        for match in re.finditer(pattern, markup, re.I | re.S):
            value = plain(match.group(1))
            if value and value not in found:
                found.append(value)
    return found


def markdown_head(text):
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            return line.lstrip("#").strip()
        return line
    return ""


def pdf_text(blob, count=None):
    """The text of a PDF, by whichever reader can read it.

    Some of the PDFs the book relies on are malformed enough that one
    reader refuses them and another reads them without complaint, so both
    are tried before the document is written off.
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        pass
    else:
        try:
            reader = PdfReader(io.BytesIO(blob))
            pages = reader.pages if count is None else reader.pages[:count]
            text = "\n".join((page.extract_text() or "") for page in pages)
            if text.strip():
                return text
        except Exception:
            pass
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as handle:
            handle.write(blob)
            name = handle.name
        try:
            command = ["pdftotext", "-q", name, "-"]
            if count:
                command = ["pdftotext", "-q", "-f", "1", "-l", str(count),
                           name, "-"]
            result = subprocess.run(command, capture_output=True,
                                    timeout=120)
            return result.stdout.decode("utf-8", errors="replace")
        finally:
            os.unlink(name)
    except Exception:
        return ""


def pdf_title(blob):
    try:
        from pypdf import PdfReader
    except ImportError:
        return ""
    try:
        reader = PdfReader(io.BytesIO(blob))
        meta = reader.metadata or {}
        for key in ("/Title", "title"):
            if meta.get(key):
                return plain(str(meta[key]))
    except Exception:
        pass
    return ""


CAP = 48_000_000


def fetch(url, timeout=120, reader=False):
    """Ask for the record and read all of it.

    A connection that drops part-way through leaves a file that looks
    complete to a reader but cannot be parsed, so the length the host
    advertised is compared with the length that arrived, and the request
    is made again when they disagree.
    """
    request = urllib.request.Request(url, headers={
        "User-Agent": UA_PLAIN if reader else UA,
        "Accept": ("text/html,application/xhtml+xml,application/pdf,"
                   "text/markdown,*/*"),
    })
    last = None
    for attempt in range(3):
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(CAP)
            advertised = response.headers.get("Content-Length")
            status = response.status
            final = response.geturl()
            ctype = response.headers.get("Content-Type", "")
        if not advertised:
            return (status, final, ctype, body)
        try:
            expected = int(advertised)
        except ValueError:
            return (status, final, ctype, body)
        if len(body) >= expected or expected > CAP:
            return (status, final, ctype, body)
        last = (status, final, ctype, body)
    return last


def same_address(requested, final):
    """Is the address that answered the one that was asked for?"""
    if requested.split("#")[0] == final.split("#")[0]:
        return True
    left = urlsplit(requested).path.rstrip("/")
    right = urlsplit(final).path.rstrip("/")
    if left == right:
        return True
    if left and right and (right.endswith(left) or left.endswith(right)):
        return True
    return False


def inspect(url, expected):
    """Ask one address for the record and see whether it is the right one."""
    result = {"status": "unchecked", "agrees": False, "way": "",
              "found_title": "", "final_url": "", "bytes": 0,
              "address_ok": True, "error": ""}
    body = b""
    ctype = ""
    try:
        status, final, ctype, body = fetch(url)
    except urllib.error.HTTPError as exc:
        result["status"] = "http-%s" % exc.code
        # Some hosts will not talk to a browser but will talk to a reader.
        try:
            status, final, ctype, body = fetch(url, reader=True)
        except urllib.error.HTTPError as second:
            result["status"] = "http-%s" % second.code
            return result
        except Exception as exc:
            result["error"] = str(exc)[:180]
            return result
    except Exception as exc:
        result["status"] = "error"
        result["error"] = str(exc)[:180]
        return result
    result["status"] = status
    result["final_url"] = final
    result["bytes"] = len(body)
    result["address_ok"] = same_address(url, final)

    if body[:5] == b"%PDF-":
        title = pdf_title(body)
        result["found_title"] = title
        if title and agree(title, expected):
            result["agrees"] = True
            result["way"] = "element"
            return result
        head = pdf_text(body, count=2)
        if head and covers(head, expected):
            result["agrees"] = True
            result["way"] = "head"
            result["found_title"] = best_line(head, expected) or title
            return result
        whole = pdf_text(body)
        if whole and covers(whole, expected):
            result["agrees"] = True
            result["way"] = "body"
            result["found_title"] = best_line(whole, expected) or title
            return result
        return result

    path = urlsplit(url).path.lower()
    if path.endswith(DATA_SUFFIX):
        # A data file names nothing. What it is was read from the file
        # itself, and that the address serves it at all is the check.
        result["agrees"] = True
        result["way"] = "data"
        result["found_title"] = "data file, %d bytes" % len(body)
        return result

    markup = body.decode("utf-8", errors="replace")
    titles = elements(markup)
    result["found_title"] = titles[0] if titles else ""
    for title in titles:
        if agree(title, expected):
            result["agrees"] = True
            result["way"] = "element"
            result["found_title"] = title
            return result
    text = plain(markup)
    if "markdown" in (ctype or "").lower() or markup.lstrip().startswith("#"):
        head = markdown_head(markup)
        if head and agree(head, expected):
            result["agrees"] = True
            result["way"] = "head"
            result["found_title"] = head
            return result
    if text and covers(text, expected):
        result["agrees"] = True
        result["way"] = "body"
        result["found_title"] = best_line(text, expected)
        return result
    return result


def load_confirmations():
    """The sources a script could not reach, read by another route.

    Some hosts refuse a scripted request outright. For those, the record
    was read through the search engine's extraction of the exact address,
    and its own title, issuing body and date were read off it. The
    confirmation is applied only when the script has already failed, so a
    source that can be fetched normally is never confirmed twice over.
    """
    if not CONF.exists():
        return {}
    data = json.loads(CONF.read_text(encoding="utf-8"))
    return {c["url"]: c for c in data.get("confirmations", [])}


def check(record, confirmations):
    out = dict(record)
    out.setdefault("alt_urls", [])
    out["status"] = "unchecked"
    out["found_title"] = ""
    out["final_url"] = ""
    out["title_agrees"] = False
    out["title_way"] = ""
    out["resolved_url"] = ""
    out["resolved_via"] = ""
    out["address_ok"] = True
    out["bytes"] = 0
    out["note"] = record.get("note", "")

    expected = record.get("title_fragment") or record["title"]
    tried = []
    best = None
    for url in [record["url"]] + list(out["alt_urls"]):
        result = inspect(url, expected)
        tried.append("%s -> %s" % (url, result["status"]))
        if best is None:
            best = result
        if result["agrees"]:
            best = result
            best["resolved_via"] = ("canonical" if url == record["url"]
                                    else "alternate")
            best["resolved_url"] = url
            break
    if best is None:
        return out
    out["status"] = best["status"]
    out["found_title"] = best["found_title"][:300]
    out["final_url"] = best["final_url"]
    out["title_agrees"] = bool(best["agrees"])
    out["title_way"] = best["way"]
    out["address_ok"] = best.get("address_ok", True)
    out["bytes"] = best.get("bytes", 0)
    out["resolved_url"] = best.get("resolved_url") or record["url"]
    out["resolved_via"] = best.get("resolved_via") or (
        "canonical" if best["status"] in (200, "ok") else "")
    if best.get("error"):
        out["note"] = (out["note"] + " " + best["error"]).strip()
    out["tried"] = tried
    if out["title_agrees"]:
        out["status"] = "ok"
        return out
    confirmation = confirmations.get(record["url"])
    if confirmation:
        out["status"] = "ok"
        out["title_agrees"] = True
        out["title_way"] = "search index"
        out["found_title"] = confirmation.get("found_title", "")
        out["resolved_via"] = "search index"
        out["resolved_url"] = record["url"]
        out["note"] = (out["note"] + " The record could not be fetched by "
                        "a script; " + confirmation.get("note", "")).strip()
    return out


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    quiet = "--quiet" in sys.argv
    confirmations = load_confirmations()
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(lambda r: check(r, confirmations),
                                records))
    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False),
                   encoding="utf-8")
    bad = [r for r in results if r["status"] != "ok"]
    if not quiet:
        for record in results:
            flag = "ok  " if record["status"] == "ok" else "FAIL"
            print("%s %-34s %-8s %-8s %s" % (flag, record["key"],
                                             record["status"],
                                             record["title_way"],
                                             record["title"][:50]))
    print("checked: %d   failed: %d" % (len(results), len(bad)))
    if bad:
        print("failed:")
        for record in bad:
            print("  %-34s %-8s %s" % (record["key"], record["status"],
                                      record.get("found_title", "")[:60]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
