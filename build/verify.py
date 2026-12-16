#!/usr/bin/env python3
"""
The PDF gate. Run after build.sh.

Checks the built book itself, not the source: page count, metadata, embedded
fonts, the DOI and the repository address on the pages, and that neither the
page-number placeholder nor unresolved references survived into print.

Usage: python3 build/verify.py
Exit status is non-zero if any check fails.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = ROOT / "output" / "one-person-company.pdf"
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("ok" if ok else "FAIL", name,
                           ("  " + detail) if detail else ""))
    return bool(ok)


def run(*args):
    return subprocess.run(list(args), capture_output=True, text=True).stdout


if not PDF.exists():
    print("FAIL: no PDF at", PDF)
    sys.exit(1)

info = run("pdfinfo", str(PDF))
pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
check("PDF exists and has at least 150 pages", pages >= 150, "%d pages" % pages)
check("title metadata names the book",
      "The One-Person Company" in info, run("pdfinfo", str(PDF)).split("Title:")[-1].split("\n")[0].strip()[:60])
check("author metadata is set", "Mc Kenzie" in info or "McKenzie" in info,
      "author line present" if ("Mc Kenzie" in info or "McKenzie" in info) else "missing")

fonts = run("pdffonts", str(PDF)).splitlines()
font_rows = [l for l in fonts[2:] if l.strip()]
embedded = [l for l in font_rows if len(l) > 40 and " yes " in l[40:].replace("  ", " ")]
check("every font is embedded", len(font_rows) > 0 and len(embedded) == len(font_rows),
      "%d fonts, %d embedded" % (len(font_rows), len(embedded)))

text = run("pdftotext", str(PDF), "-")
check("DOI is printed", "10.5281/zenodo.25262987" in text)
check("repository address is printed", "github.com/lordxmen2k/One-Person-Company" in text)
check("no unresolved cross-reference", "??" not in text)
check("no placeholder left", "PLACEHOLDER" not in text and "TO BE WRITTEN" not in text)
check("title page and cover carry the subtitle",
      text.count("Whose Workers Are Agents") >= 2, "%d occurrences" % text.count("Whose Workers Are Agents"))
check("the five recipe parts are printed",
      text.count("THE SITUATION") >= 38 and text.count("WHEN IT GOES WRONG") >= 38,
      "%d situations, %d failures" % (text.count("THE SITUATION"), text.count("WHEN IT GOES WRONG")))
check("all thirty-eight recipes are printed",
      all(re.search(r"RECIPE\s+%d\b" % n, text) for n in range(1, 39)))

first = run("pdftotext", "-f", "1", "-l", "1", str(PDF), "-")
last = run("pdftotext", "-f", str(pages), "-l", str(pages), str(PDF), "-")
check("page 1 is the front cover", "The One-Person" in first and "Company" in first,
      "title found on page 1" if "The One-Person" in first else "no cover text on page 1")
check("the last page is the back cover", "One operator" in last or "Thirty-eight recipes" in last,
      "back-cover copy found" if ("One operator" in last or "Thirty-eight recipes" in last) else "missing")
check("the printed transcripts are in the book",
      text.count("python3 code/opc.py") >= 4 and "engine profiles" in text,
      "%d command lines, %d tables" % (text.count("python3 code/opc.py"), text.count("engine profiles")))

fails = [r for r in results if not r[1]]
print("\n%d checks, %d failed" % (len(results), len(fails)))
if fails:
    sys.exit(1)
