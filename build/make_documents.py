#!/usr/bin/env python3
"""Draw the raw document the legal recipe reads.

The legal recipe works one lease: the scan arrives, the OCR engine turns
it into text, and the program takes the labelled terms out of that text.
This script draws the page as the scan looks; it is run only when the
document changes.

    python3 build/make_documents.py

Writes examples/legal/lease.png at 300 dpi, the scanner's resolution.
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = ROOT / "examples" / "legal" / "lease.txt"
PNG = ROOT / "examples" / "legal" / "lease.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

W, H = 2480, 3508        # A4 at 300 dpi
PAPER = (250, 247, 240)
INK = (30, 28, 24)


def draw(text):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    body = ImageFont.truetype(SERIF, 46)
    head = ImageFont.truetype(SERIF_B, 52)
    small = ImageFont.truetype(SERIF, 40)
    y = 250
    for raw in text.rstrip("\n").split("\n"):
        line = raw.strip()
        if not line:
            y += 40
            continue
        if line.isupper():
            d.text((260, y), line, font=head, fill=INK)
            y += 96
        elif line[0].isdigit() and line[1:3] == ". ":
            d.text((260, y), line, font=body, fill=INK)
            y += 78
        elif line.startswith(("SIGNED:", "DATED:")):
            d.text((260, y), line, font=small, fill=INK)
            y += 68
        else:
            d.text((260, y), line, font=body, fill=INK)
            y += 80
    return img


def main():
    text = TEXT.read_text(encoding="utf-8")
    PNG.parent.mkdir(parents=True, exist_ok=True)
    draw(text).save(PNG)
    print("wrote %s (%dx%d, 300 dpi)" % (PNG.relative_to(ROOT), W, H))


if __name__ == "__main__":
    main()
