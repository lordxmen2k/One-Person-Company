#!/usr/bin/env python3
"""
collect_sources.py - harvest the sources out of the research findings and
write the list the verifier checks.

The findings are written by hand, in prose, by the researchers, and they do
not all use the same shape for a source line. Five shapes occur:

  1. one source on one line          SOURCE: Title | who | date | address
  2. several sources on one line     the same, separated by a middle dot
  3. a source whose fields wrap      the title on one line, the address on
                                     the next
  4. several sources in one block    a block of indented lines, each a
                                     source of its own
  5. a source marked with a plus     + "Title" | who | date | address

Reading the whole line as one source pairs one title with addresses that
belong to other documents, and every one of those pairs is then checked
against the wrong record. So the file is read as a sequence of blocks, each
block is split into the sources it holds, and each source is read on its
own: the title is the text before the first pipe, or else the first quoted
string; the addresses are the links in that source.

A block that holds nothing but an address holds another location of the
document named just before it - a mirror of the same paper, the metadata
page of the same dataset - so it is folded into that document as an
alternate location rather than standing as a source of its own.

The first address of a document is the address the ledger cites. The rest
are alternate locations, and the verifier tries them when the first one
cannot be reached.

    python3 research/collect_sources.py
"""

import hashlib
import json
import pathlib
import re
import sys
from urllib.parse import urljoin, urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
FINDINGS = ROOT / "research" / "findings"
OUT = ROOT / "research" / "sources.json"
FIXES = ROOT / "research" / "corrections.json"

URL = re.compile(r"https?://[^\s|·()<>\"']+")
DOI = re.compile(r"\b(10\.\d{4,9}/[^\s|·()<>\"',;]+)")
QUOTED = re.compile(r'"([^"]{4,220})"')

# A block of source lines. Both the source line and the constraint line
# carry a document with an address, and both are cited in the manuscript.
BLOCK = re.compile(r"^\s*\**\s*(SOURCE|CONSTRAINT)\s*[A-Z]?\s*(\([^)]*\))?"
                   r"\s*\**\s*:", re.I)

# A field of a finding. A line that opens one of these ends the block of
# source lines above it.
FIELD = re.compile(
    r"^\s*\**\s*(CLAIM|VERIFIED|QUOTABLE|USE|CAUTION|PRICING|INSTANCE|"
    r"EVIDENCE|HEADER|NOTE|METHOD|FINDING|SUMMARY|VERDICT|"
    r"IMPLICATION|COUNTER|EXAMPLE|DO NOT|BOTTOM LINE|SO WHAT)\b\s*"
    r"(\([^)]*\))?\s*\**\s*:", re.I)

# A title opens with a capital letter or a quotation mark.
TITLE_LIKE = re.compile(r"^[A-Z\"'\u201c\u2018]")

# A field of the citation rather than the citation itself.
NOT_A_TITLE = re.compile(
    r"^(arXiv|arxiv|doi|DOI|preprint|Working [Pp]aper|Working [Pp]rint|"
    r"fetched|retrieved|accessed|live|updated|vol|Vol|no|No|p|pp|pp\.|"
    r"s\.|ss\.|sec|Sec|section|Section|art|Art|para|\u00b6|http|https|"
    r"ISBN)\b")

# A title that is really a file name.
FILE_NAME = re.compile(r"\.(html?|pdf|xml|json|txt|dat|csv|zip|md)$", re.I)

SEPARATOR = re.compile(r"\s+[·;]\s+")

# The line where the researcher says what was fetched and what was read.
VERIFIED = re.compile(r"^\s*\**\s*VERIFIED\b", re.I)

# The label a block of source lines opens with.
LABEL = re.compile(r"^\s*\**\s*(SOURCE|CONSTRAINT)\s*[A-Z]?\s*"
                   r"(\([^)]*\))?\s*\**\s*:\s*", re.I)


def slug(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words[:6]) or "source"


def title_from_url(url):
    """A name for a record whose source line gave only an address."""
    tail = urlsplit(url).path.rstrip("/").rsplit("/", 1)[-1]
    tail = re.sub(r"\.(html?|pdf|xml|json|txt|dat|csv|zip)$", "", tail, flags=re.I)
    tail = re.sub(r"[_\-.]+", " ", tail).strip()
    return tail or url


def strip_label(text):
    """Remove the label a block opens with, and any item marker.

    "SOURCE A: (b) Some Title | who | when | where" becomes
    "Some Title | who | when | where".
    """
    text = LABEL.sub("", text, count=1)
    text = re.sub(r"^\s*\([a-z0-9ivxIVX]{1,4}\)\s*", "", text)
    return text.lstrip(": ").strip()


def prose_of(text):
    """The text with every address taken out."""
    return URL.sub(" ", text).strip(" ,;·|")


def first_field(text):
    """The text before the first pipe, cleaned."""
    head = text.split("|")[0]
    head = URL.sub(" ", head)
    head = head.replace("*", "").replace("_", " ").strip()
    head = re.sub(r"^\s*\([a-z0-9ivxIVX]{1,4}\)\s*", "", head)
    return re.sub(r"\s+", " ", head)


def title_of(text):
    """The title the researcher gave the source."""
    head = first_field(text)
    head = head.strip('"\'\u201c\u201d\u2018\u2019 ')
    quoted = QUOTED.findall(text)
    if text.lstrip().startswith((chr(34), chr(0x201c))) and quoted:
        # The title is the quoted phrase. What follows it in the same field
        # is a note about the title, not part of it.
        return quoted[0].strip()
    if (head and not FILE_NAME.fullmatch(head)
            and re.search(r"[A-Za-z]", head)
            and not NOT_A_TITLE.match(head)):
        return head[:140]
    if quoted:
        return quoted[0].strip()
    return title_from_url(text.split()[0] if text.split() else text)


def opens_a_source(text):
    """Does this line begin a source of its own?

    The test is on the shape of the first field. A title opens with a
    capital letter or a quotation mark. A field of the citation - a
    version number, a date, a word such as "arXiv" - does not, and neither
    does a line that is nothing but an address.
    """
    if "|" not in text or not URL.search(text):
        return False
    head = first_field(text).strip('"\'\u201c\u201d\u2018\u2019 ')
    if not head or not TITLE_LIKE.match(head):
        return False
    if NOT_A_TITLE.match(head):
        return False
    return True


def addresses(text):
    """The addresses in one source, canonical first."""
    found = []
    for match in URL.findall(text):
        cleaned = match.rstrip(".,;:'")
        if cleaned and cleaned not in found:
            found.append(cleaned)
    # A source cited by its digital object identifier rather than by an
    # address has one anyway.
    for match in DOI.findall(text):
        joined = "https://doi.org/" + match.rstrip(".,;:")
        if joined not in found:
            found.append(joined)
    if not found:
        return found
    # A relative address written after the absolute one belongs to the same
    # record: the same statute, the same section list, the same document.
    base = found[0]
    without = URL.sub(" ", text)
    for match in re.findall(
            r"(?<![\w/])([\w./-]*\.(?:html?|pdf|xml|json|txt|dat|csv|zip))",
            without, re.I):
        joined = urljoin(base, match)
        if joined not in found:
            found.append(joined)
    return found


def blocks(lines):
    """The file as the blocks of source lines it holds.

    A block of source lines and the note that follows it are returned
    together, because the note is where the researcher says what was
    fetched and what was read. The ledger prints both.
    """
    current = None
    notes = []
    for number, line in enumerate(lines):
        if BLOCK.match(line) and not FIELD.match(line):
            if current:
                yield current
            current = {"line": number + 1, "lines": [line], "note": ""}
            continue
        if current is not None:
            if line[:1].isspace() and not FIELD.match(line):
                current["lines"].append(line)
                continue
            yield current
            current = None
        if VERIFIED.match(line):
            notes.append((number + 1, line.strip()))
    if current:
        yield current


def verified_note(lines, after):
    """The researcher's own note about what was fetched and read.

    The note is the VERIFIED line that follows the source block, so long
    as nothing else opens between them.
    """
    for number, line in enumerate(lines):
        if number + 1 <= after:
            continue
        stripped = line.strip()
        if VERIFIED.match(stripped):
            text = re.sub(r"^\**\s*VERIFIED\**\s*:\s*", "", stripped)
            text = re.sub(r"\s+", " ", text).strip()
            return text[:400]
        if stripped and not line[:1].isspace():
            break
    return ""


def entries(block):
    """The sources one block holds.

    A line that opens with a plus begins a source. A line that carries an
    address and opens like a title begins a source. Any other line
    continues the source above it. Inside one line, a middle dot or a
    semicolon with space around it separates two sources, but only when
    what follows it opens like a title.
    """
    out = []
    for index, line in enumerate(block["lines"]):
        stripped = line.strip()
        if not stripped:
            continue
        if index == 0:
            stripped = strip_label(stripped)
        if stripped.startswith("+"):
            out.append(stripped[1:].strip())
            continue
        if not out:
            out.append(stripped)
            continue
        if opens_a_source(stripped) and URL.search(out[-1]):
            # A new source begins here only when the source above it is
            # already complete. A wrapped author list looks exactly like a
            # title until the line that carries the address arrives.
            out.append(stripped)
            continue
        out[-1] = out[-1] + " " + stripped
    # Now split each gathered run at the separators that really separate
    # two sources.
    final = []
    for run in out:
        parts = re.split(SEPARATOR, run)
        chunk = parts[0]
        for part in parts[1:]:
            if opens_a_source(part):
                final.append(chunk)
                chunk = part
            else:
                chunk = chunk + " " + part
        final.append(chunk)
    return final


def main():
    records = {}
    orphans = []
    for path in sorted(FINDINGS.glob("*.md")):
        domain = path.stem
        lines = path.read_text(encoding="utf-8").splitlines()
        for block in blocks(lines):
            note = verified_note(lines, block["line"])
            for entry in entries(block):
                urls = addresses(entry)
                if not urls:
                    orphans.append((path.name, block["line"],
                                    prose_of(entry)[:70]))
                    continue
                if not prose_of(entry):
                    # A bare address: another location of the document
                    # named just before it.
                    continue
                title = title_of(entry)
                if len(title) < 4:
                    title = title_from_url(urls[0])
                canonical = urls[0]
                alts = [u for u in urls[1:] if u != canonical]
                if canonical in records:
                    records[canonical]["alt_urls"].extend(
                        u for u in alts
                        if u not in records[canonical]["alt_urls"])
                    continue
                key = "%s-%s-%s" % (domain, slug(title),
                                    hashlib.sha1(
                                        canonical.encode("utf-8")).hexdigest()[:6])
                records[canonical] = {
                    "key": key,
                    "title": title,
                    "title_fragment": title,
                    "domain": domain,
                    "url": canonical,
                    "alt_urls": alts,
                    "line": block["line"],
                    "file": path.name,
                    "verified": note,
                }
    # The corrections the researchers' addresses needed. The findings are
    # left as they were written; what changed is recorded here.
    fixes = {}
    if FIXES.exists():
        loaded = json.loads(FIXES.read_text(encoding="utf-8"))
        fixes = {k: v for k, v in loaded.items() if not k.startswith("_")}
    for record in records.values():
        fix = fixes.get(record["url"])
        if not fix:
            continue
        if fix.get("url"):
            record["corrected_from"] = record["url"]
            record["url"] = fix["url"]
            record["alt_urls"] = [u for u in record["alt_urls"]
                                   if u != fix["url"]]
        if fix.get("title_fragment"):
            record["title_fragment"] = fix["title_fragment"]
        record["note"] = "address corrected: " + fix["why"]
    OUT.write_text(json.dumps(list(records.values()), indent=2,
                              ensure_ascii=False), encoding="utf-8")
    print("sources harvested: %d" % len(records))
    by = {}
    for record in records.values():
        by[record["domain"]] = by.get(record["domain"], 0) + 1
    for domain in sorted(by):
        print("  %-12s %d" % (domain, by[domain]))
    alts = sum(len(r["alt_urls"]) for r in records.values())
    print("alternate locations: %d" % alts)
    if orphans:
        print("\nblocks with no address (%d):" % len(orphans))
        for name, line, title in orphans:
            print("  %s:%d  %s" % (name, line, title))
    return 0


if __name__ == "__main__":
    sys.exit(main())
