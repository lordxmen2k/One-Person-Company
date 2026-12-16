"""The parts every chapter program shares: the OCR call and the month's sum.

Each chapter program is the recipe's own arithmetic on a raw document of
its trade. These four functions are the same in every one of them, so
they live here and a program reads what it needs from the chapter.
"""

import pathlib
import subprocess


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def read(path):
    """The text of a file the chapter ships as text rather than a scan."""
    return pathlib.Path(path).read_text(encoding="utf-8")


def a_month(hours, minutes):
    """How many units of minutes fit in a month of sellable hours."""
    return hours * 60.0 / minutes if minutes else 0.0


def per_hour(fee, minutes):
    """The fee as an hourly rate over the minutes a unit takes."""
    return fee / (minutes / 60.0) if minutes else 0.0
