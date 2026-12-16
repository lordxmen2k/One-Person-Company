#!/usr/bin/env python3
"""
The manuscript gate.

Mechanical checks on the book before a PDF is built:
  * 37 chapters, each with the five parts of a recipe, in order, and nothing
    that is not part of a recipe (no section headings, no footnotes);
  * every citation is a title in the ledger (research/citation_index.md);
  * every quoted passage is verbatim from a document the repository holds;
  * every code listing printed is the repository's code (build/extract_listings.py);
  * no placeholder, no control character, no trace of any other book;
  * the word budget.

Usage: python3 build/check_manuscript.py [--quiet]
Exit status is non-zero if any check fails.
"""
import hashlib
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
CH = SRC / "chapters"
SOURCES = ROOT / "research" / "sources"
RESEARCH = ROOT / "research"

PARTS = ["The situation", "What you need", "How to execute",
         "How you know it worked", "When it goes wrong"]
NCHAPTERS = 38
MIN_WORDS = 950
MAX_WORDS = 2600
TOTAL_MIN = 55000

# Phrases that would signal continuity with any other book.
BANNED = [
    "verifiability gap", "bounded loop", "quantum-bound attestation",
    "in this series", "book series", "companion volume", "sequel",
    "previous book", "earlier book", "other books by the author",
    "the author's other books", "other titles by",
]
BANNED_CASE = ["Auditable"]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("ok" if ok else "FAIL", name,
                           ("  " + detail) if detail else ""))
    return bool(ok)


def norm_space(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def norm_quote(text):
    text = text.replace("---", "\u2014").replace("--", "\u2013")
    for a, b in ((r"\%", "%"), (r"\&", "&"), (r"\_", "_"), (r"\#", "#"),
                 (r"\$", "$"), (r"\,", " "), (r"\ ", " ")):
        text = text.replace(a, b)
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2014", "\u2013")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r" ([,.;:!?])", r"\1", text)
    return text.strip()


def norm_title(text):
    text = text.replace(r"\&", "&").replace(r"\%", "%").replace(r"\_", "_")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


def strip_tex(text):
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?(\{[^{}]*\})?", " ", text)
    text = re.sub(r"\\end\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}$&_^~\\]", " ", text)
    return text


def word_count(text):
    text = strip_tex(text)
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])


def read(path):
    return path.read_text(encoding="utf-8")


# ---------------------------------------------------------------- ledger
rows = json.load((RESEARCH / "sources_checked.json").open(encoding="utf-8"))
LEDGER_TITLES = sorted({norm_title(r["title"]) for r in rows})
LEDGER_TITLES = [t for t in LEDGER_TITLES if t]
held = json.load((RESEARCH / "held.json").open(encoding="utf-8"))
HELD_KEYS = {k for k, v in held.items() if v.get("held")}

held_texts = {}
for name in sorted(SOURCES.glob("*.txt")):
    try:
        held_texts[name.name] = norm_quote(name.read_text(encoding="utf-8", errors="ignore"))
    except Exception:
        pass
print("held texts loaded: %d" % len(held_texts))
damaged = [name for name, body in held_texts.items()
           if len(body) > 2000 and "t" not in body]
check("held texts are intact (the extraction did not drop characters)",
      not damaged, "; ".join(damaged[:5]))

# ---------------------------------------------------------------- chapters
files = sorted(CH.glob("ch*.tex"))
names = [f.name for f in files]
check("%d chapter files exist" % NCHAPTERS, len(files) == NCHAPTERS and
      all(("ch%02d.tex" % i) in names for i in range(1, NCHAPTERS + 1)),
      "%d found" % len(files))

total_words = 0
part_fail = []
shape_fail = []
quote_fail = []
cite_fail = []
idx_fail = []
word_report = []
quotes_total = 0
cites_total = 0
cited_titles = set()

for f in files:
    txt = read(f)
    m = re.match(r"ch(\d\d)", f.name)
    num = int(m.group(1)) if m else 0
    words = word_count(txt)
    total_words += words
    word_report.append((num, words))

    # the shape
    found = re.findall(r"\\begin\{recipe\}\{([^{}]*)\}", txt)
    if found != PARTS:
        part_fail.append("%s: %s" % (f.name, found))
    if not re.search(r"\\chapter\{[^{}]+\}", txt):
        shape_fail.append("%s: no \\chapter" % f.name)
    if ("\\label{ch:%02d}" % num) not in txt:
        shape_fail.append("%s: no \\label{ch:%02d}" % (f.name, num))
    if not re.search(r"\\recipelead\{[^{}]{20,}\}", txt):
        shape_fail.append("%s: no \\recipelead" % f.name)
    if re.search(r"\\(sub)*section\b", txt):
        shape_fail.append("%s: a section heading inside a recipe" % f.name)
    if "\\footnote" in txt:
        shape_fail.append("%s: a footnote" % f.name)
    if re.sub(r"\$", "", txt).count("$") % 2:
        shape_fail.append("%s: odd number of $" % f.name)
    if not (MIN_WORDS <= words <= MAX_WORDS):
        shape_fail.append("%s: %d words outside %d-%d"
                          % (f.name, words, MIN_WORDS, MAX_WORDS))
    n_idx = len(re.findall(r"\\idx\{", txt))
    if n_idx < 3:
        idx_fail.append("%s: %d index entries" % (f.name, n_idx))

    # the second shape: one short why box a chapter, and no more
    boxes = re.findall(r"\\begin\{reason\}(.*?)\\end\{reason\}", txt, flags=re.S)
    if len(boxes) != 1:
        shape_fail.append("%s: %d why boxes (want 1)" % (f.name, len(boxes)))
    elif word_count(boxes[0]) > 140:
        shape_fail.append("%s: why box is %d words (max 140)"
                          % (f.name, word_count(boxes[0])))

    # citations
    cites = re.findall(r"\\sref\{([^{}]*)\}\{([^{}]*)\}", txt)
    if len(cites) < 1:
        cite_fail.append("%s: no citation" % f.name)
    for title, display in cites:
        nt = norm_title(title)
        if len(nt) < 10 or not any(nt in lt for lt in LEDGER_TITLES):
            cite_fail.append("%s: not in ledger: %s" % (f.name, title[:60]))
        else:
            for lt in LEDGER_TITLES:
                if nt in lt:
                    cited_titles.add(lt)
    cites_total += len(cites)

    # quotes
    qs = re.findall(r"\\begin\{heldquote\}\{[^{}]*\}(.*?)\\end\{heldquote\}",
                    txt, flags=re.S)
    if len(qs) > 2:
        quote_fail.append("%s: %d held quotes (max 2)" % (f.name, len(qs)))
    for q in qs:
        nq = norm_quote(q)
        if len(nq) < 12:
            quote_fail.append("%s: quote too short to check" % f.name)
            continue
        hit = any(nq in body for body in held_texts.values())
        if not hit:
            quote_fail.append("%s: quote not found in held texts: %.60s"
                              % (f.name, nq))
    quotes_total += len(qs)

check("every chapter has the five recipe parts, in order", not part_fail,
      "; ".join(part_fail[:6]))
check("every chapter has its title, label, lead and no stray headings",
      not shape_fail, "; ".join(shape_fail[:8]))
check("every citation names a title in the ledger", not cite_fail,
      "%d citations, %d distinct titles%s"
      % (cites_total, len(cited_titles),
         ("; " + "; ".join(cite_fail[:5])) if cite_fail else ""))
check("every quoted passage is in a held document", not quote_fail,
      "%d quotes%s" % (quotes_total,
                       ("; " + "; ".join(quote_fail[:4])) if quote_fail else ""))
check("every chapter carries index entries", not idx_fail,
      "; ".join(idx_fail[:5]))

check("total running words >= %d" % TOTAL_MIN, total_words >= TOTAL_MIN,
      "%d words" % total_words)
short = [x for x in word_report if x[1] < MIN_WORDS]
long = [x for x in word_report if x[1] > MAX_WORDS]
if short or long:
    print("      short:", short, " long:", long)

# ---------------------------------------------------------------- listings
index_path = ROOT / "build" / "listings_index.json"
if index_path.exists():
    idx = json.load(index_path.open(encoding="utf-8"))
    bad = []
    used = []
    for f in files:
        for name in re.findall(r"\\codeinput\{([^{}]*)\}\{", read(f)):
            used.append(name)
    for name, meta in idx.items():
        p = SRC / "listings" / (name + ".txt")
        module = (ROOT / "code" / meta["module"]).read_text(encoding="utf-8")
        if not p.exists():
            bad.append("%s: listing file missing" % name)
            continue
        text = p.read_text(encoding="utf-8")
        if text not in module:
            bad.append("%s: listing is not in code/%s" % (name, meta["module"]))
        if hashlib.sha256(text.encode()).hexdigest() != meta["sha256"]:
            bad.append("%s: listing changed since extraction" % name)
    missing = [n for n in used if n not in idx]
    unused = [n for n in idx if n not in used]
    check("every printed listing is the repository's code", not bad,
          "; ".join(bad[:5]))
    check("every code listing is printed at least once", not unused,
          "unused: " + ", ".join(unused) if unused else
          "%d listings printed" % len(idx))
    check("every printed listing exists in the index", not missing,
          ", ".join(missing))
else:
    check("listings index exists", False, "run build/extract_listings.py")

# ---------------------------------------------------------------- transcripts
# A transcript is a command that was run and the output it gave, captured
# from the repository by build/capture_samples.py. It has to be there, and
# it may not print the host's own paths.
sample_dir = SRC / "samples"
samples_used = []
bad_samples = []
host_paths = []
for f in files:
    for name in re.findall(r"\\sampleinput\{([^{}]*)\}\{", read(f)):
        samples_used.append(name)
        p = sample_dir / (name + ".txt")
        if not p.exists():
            bad_samples.append("%s: no samples/%s.txt" % (f.name, name))
            continue
        body = p.read_text(encoding="utf-8")
        if not body.startswith("$ "):
            bad_samples.append("%s: does not open with a command" % name)
        for marker in ("/workspace", "/root", "/home/", "/tmp/"):
            if marker in body:
                host_paths.append("%s: %s" % (name, marker))
check("every printed transcript is a captured run", not bad_samples,
      "; ".join(bad_samples[:5]) if bad_samples else
      "%d transcripts printed" % len(samples_used))
check("no transcript prints a host path", not host_paths,
      "; ".join(sorted(set(host_paths))[:5]))
orphan_samples = sorted(p.stem for p in sample_dir.glob("*.txt")
                        if p.stem not in samples_used)
check("every captured transcript is printed at least once",
      not orphan_samples, ", ".join(orphan_samples))

# ---------------------------------------------------------------- placeholders
PLACE = ["TO BE WRITTEN", "TODO", "TBD", "XXX", "PLACEHOLDER", "Lorem ipsum",
         "\\todo", "[TO BE"]
bad_place = []
for f in sorted(SRC.glob("*.tex")) + files:
    if f.name in ("source_entries.tex", "test.tex"):
        continue
    t = read(f)
    for p in PLACE:
        if p.lower() in t.lower():
            bad_place.append("%s: %s" % (f.name, p))
check("no placeholder text remains", not bad_place, "; ".join(bad_place[:5]))

# ---------------------------------------------------------------- independence
bad_ind = []
for f in sorted(SRC.glob("*.tex")) + files:
    if f.name in ("source_entries.tex", "test.tex"):
        continue
    low = read(f).lower()
    for p in BANNED:
        if p in low:
            bad_ind.append("%s: %s" % (f.name, p))
    for p in BANNED_CASE:
        if re.search(r"\b" + re.escape(p) + r"\b", read(f)):
            bad_ind.append("%s: %s" % (f.name, p))
check("the book does not refer to any other book", not bad_ind,
      "; ".join(bad_ind[:5]))

# ---------------------------------------------------------------- hygiene
bad_chars = []
for f in sorted(SRC.glob("*.tex")) + files:
    if f.name == "test.tex":
        continue
    t = read(f)
    for ch in t:
        if ord(ch) < 32 and ch not in "\n\t":
            bad_chars.append("%s: control U+%04X" % (f.name, ord(ch)))
            break
check("no control characters in the source", not bad_chars,
      "; ".join(bad_chars[:5]))

# ---------------------------------------------------------------- counts
# The counts the cover and the back matter state are written by hand. They
# are held here against the repository, so a count cannot go stale when a
# chapter, a listing or a source is added.
def spelled(n):
    small = ("zero", "one", "two", "three", "four", "five", "six", "seven",
             "eight", "nine", "ten", "eleven", "twelve", "thirteen",
             "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
             "nineteen")
    tens = ("", "", "twenty", "thirty", "forty", "fifty", "sixty",
            "seventy", "eighty", "ninety")
    if n < 20:
        return small[n]
    if n < 100:
        head, tail = divmod(n, 10)
        return tens[head] + ("-" + small[tail] if tail else "")
    head, tail = divmod(n, 100)
    out = small[head] + " hundred"
    if tail:
        out += " and " + spelled(tail)
    return out


cover = read(SRC / "cover_front.tex") if (SRC / "cover_front.tex").exists() else ""
back = read(SRC / "backmatter.tex") if (SRC / "backmatter.tex").exists() else ""
n_recipes = len(files)
n_sources = len(json.load((RESEARCH / "sources_checked.json").open(encoding="utf-8")))
n_listings = (len(json.load(index_path.open(encoding="utf-8")))
              if index_path.exists() else 0)
counts_fail = []
if ("%d RECIPES" % n_recipes) not in cover:
    counts_fail.append("cover_front: %d RECIPES not stated" % n_recipes)
if ("%d SOURCES CHECKED" % n_sources) not in cover:
    counts_fail.append("cover_front: %d SOURCES CHECKED not stated" % n_sources)
for label, count in (("recipes", n_recipes), ("sources", n_sources),
                     ("listings", n_listings)):
    if spelled(count) not in back:
        counts_fail.append("backmatter: %s is not %s" % (label, spelled(count)))
check("the counts the covers state match the repository", not counts_fail,
      "%d recipes, %d sources, %d listings%s"
      % (n_recipes, n_sources, n_listings,
         ("; " + "; ".join(counts_fail[:4])) if counts_fail else ""))

# ---------------------------------------------------------------- front/back
front = read(SRC / "frontmatter.tex") if (SRC / "frontmatter.tex").exists() else ""
back = read(SRC / "backmatter.tex") if (SRC / "backmatter.tex").exists() else ""
extra = word_count(front) + word_count(back)
print("front+back words: %d; chapters: %d; total: %d"
      % (extra, total_words, extra + total_words))

fails = [r for r in results if not r[1]]
print("\n%d checks, %d failed" % (len(results), len(fails)))
if fails:
    sys.exit(1)
