#!/bin/sh
# Build "The One-Person Company" to PDF.
# Usage: ./build.sh
set +e
cd "$(dirname "$0")"
SRC=source
OUT=output
mkdir -p "$OUT" figures

# 0. The guard: the book may not be built while a chapter is missing or a
#    placeholder is left in the back matter.
if grep -q "TO BE WRITTEN" "$SRC/backmatter.tex" 2>/dev/null; then
  echo "ERROR: source/backmatter.tex still contains [TO BE WRITTEN] sections."
  exit 1
fi
if [ ! -f "$SRC/chapters/ch38.tex" ]; then
  echo "ERROR: source/chapters/ is incomplete (ch38.tex missing)."
  exit 1
fi

# 1. Listings and the printed source list are generated from the repository.
python3 build/extract_listings.py || exit 1
python3 build/gen_sources.py || exit 1

# 2. Word count from the book's own source text (prose only; code listings
#    live in separate files and are not counted).
python3 - <<'PY'
import re, pathlib
src = pathlib.Path("source")
files = sorted(src.glob("chapters/*.tex")) + [src/"frontmatter.tex", src/"backmatter.tex"]
words = 0
for f in files:
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}$^_&~\\]", " ", t)
    t = re.sub(r"\s+", " ", t)
    words += len([w for w in t.split() if re.search(r"[A-Za-z0-9]", w)])
pathlib.Path("source/.wordcount").write_text(str(words), encoding="utf-8")
pathlib.Path("source/generated.tex").write_text(
    "\\newcommand{\\bookPages}{PLACEHOLDER_PAGES}\n"
    "\\newcommand{\\bookWords}{PLACEHOLDER_WORDS}\n", encoding="utf-8")
print("body word count:", words)
PY

# 3. Covers: two passes each for the page anchors; copy into figures/.
for name in cover_front cover_back; do
  ( cd "$SRC" && xelatex -interaction=nonstopmode -halt-on-error "$name.tex" >/dev/null \
    && xelatex -interaction=nonstopmode -halt-on-error "$name.tex" >/dev/null ) || {
    echo "FAILED: $name"; exit 1; }
  cp "$SRC/$name.pdf" "figures/$name.pdf"
done

# 4. Typeset. A fixed SOURCE_DATE_EPOCH makes the build reproducible.
SOURCE_DATE_EPOCH=1797350400
FORCE_SOURCE_DATE=1
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
cd "$SRC"
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null || true
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null
if [ -f main.idx ]; then makeindex -q main.idx 2>/dev/null || true; fi
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null

# 5. Page count: inject, rebuild, repeat until the colophon's number stops moving.
WORDS=$(cat .wordcount)
PAGES=""
for attempt in 1 2 3 4 5 6; do
  TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
  WANT=$((TOTAL - 2))
  if [ "$PAGES" = "$WANT" ]; then
    break
  fi
  PAGES=$WANT
  python3 - "$PAGES" "$WORDS" <<'PY'
import sys, pathlib
pages, words = sys.argv[1], int(sys.argv[2])
pathlib.Path("generated.tex").write_text(
    "\\newcommand{\\bookPages}{" + pages + "}\n"
    "\\newcommand{\\bookWords}{" + f"{words:,}" + "}\n", encoding="utf-8")
PY
  if [ -f main.idx ]; then makeindex -q main.idx 2>/dev/null || true; fi
  xelatex -interaction=nonstopmode main.tex >/dev/null
  xelatex -interaction=nonstopmode main.tex >/dev/null
done
TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
FINAL=$((TOTAL - 2))
if [ "$FINAL" != "$PAGES" ]; then
  echo "ERROR: the page count did not settle (colophon says $PAGES, book has $FINAL)"
  exit 1
fi
cd ..
cp "$SRC/main.pdf" "$OUT/one-person-company.pdf"
echo "PAGES=$PAGES (of $TOTAL including covers)  WORDS=$WORDS"
pdfinfo "$OUT/one-person-company.pdf" | head -12
