#!/usr/bin/env python3
"""Draw the raw documents the chapter programs read.

Each recipe works a document of its own trade: a lease, an invoice, a
drawing, a ticket. The text of the document lives beside it as
examples/<trade>/<name>.txt, and this script draws the page as a 300 dpi
scan would look. It is run only when a document changes; the programs
read the scans with the OCR engine, not the text files.

    python3 build/make_documents.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

W, H = 2480, 3508        # A4 at 300 dpi
PAPER = (250, 247, 240)
INK = (30, 28, 24)

# trade folder, document name: one line per document in the book
DOCS = [
    ("legal", "lease"),
    ("accounting", "invoice"),
    ("software", "ticket"),
    ("creative", "brief"),
    ("education", "paper"),
    ("journalism", "release"),
    ("health", "letter"),
    ("commerce", "order"),
    ("recruitment", "cv"),
    ("trades", "schedule"),
    ("finding", "prospects"),
    ("scoping", "brief"),
    ("proposal", "quote"),
    ("research", "corpus"),
    ("production", "return"),
    ("verdict", "verdict"),
    ("record", "provenance"),
    ("handover", "acceptance"),
    ("cash", "statement"),
    ("renewal", "review"),
    ("register", "register"),
    ("price", "page"),
    ("engine", "usage"),
    ("firm", "arrangement"),
    ("ledger", "printout"),
    ("ownership", "register"),
    ("shape", "screen"),
    ("ninety", "calendar"),
    ("form", "fees"),
    ("rights", "authorship"),
    ("liability", "checks"),
    ("professions", "matters"),
    ("paperwork", "obligations"),
    ("deployer", "statement"),
    ("frontier", "probe"),
    ("continuity", "rehearsal"),
    ("fleet", "comparison"),
    ("afternoon", "changes"),
]

COLUMNS = [260, 1340, 1700, 1980]   # x of the columns of a " | " table


def draw(text):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    body = ImageFont.truetype(SERIF, 46)
    head = ImageFont.truetype(SERIF_B, 52)
    mono = ImageFont.truetype(MONO, 44)
    y = 250
    for raw in text.rstrip("\n").split("\n"):
        line = raw.strip()
        if not line:
            y += 40
            continue
        if line.startswith("---"):
            d.line([260, y, 2220, y], fill=(150, 140, 122), width=2)
            y += 44
            continue
        if " | " in line:
            cells = [c.strip() for c in line.split(" | ")]
            if len(cells) == 2:
                d.text((260, y), cells[0], font=mono, fill=INK)
                w = d.textlength(cells[1], font=mono)
                d.text((2330 - w, y), cells[1], font=mono, fill=INK)
            else:
                for i, cell in enumerate(cells[:-1]):
                    d.text((COLUMNS[i], y), cell, font=mono, fill=INK)
                w = d.textlength(cells[-1], font=mono)
                d.text((2330 - w, y), cells[-1], font=mono, fill=INK)
            y += 72
            continue
        if line.isupper():
            d.text((260, y), line, font=head, fill=INK)
            y += 96
        elif line[0].isdigit() and line[1:3] == ". ":
            d.text((260, y), line, font=body, fill=INK)
            y += 78
        elif line.startswith(("SIGNED:", "DATED:", "Signed:", "Dated:")):
            d.text((260, y), line, font=body, fill=INK)
            y += 68
        else:
            d.text((260, y), line, font=body, fill=INK)
            y += 80
    return img


def main():
    for trade, name in DOCS:
        txt = ROOT / "examples" / trade / (name + ".txt")
        png = ROOT / "examples" / trade / (name + ".png")
        png.parent.mkdir(parents=True, exist_ok=True)
        draw(txt.read_text(encoding="utf-8")).save(png)
        print("wrote %s (%dx%d, 300 dpi)" % (png.relative_to(ROOT), W, H))


if __name__ == "__main__":
    main()
