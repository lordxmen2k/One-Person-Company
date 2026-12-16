"""The totals report as the client has it.

One function: it rounds each line to pennies and adds them up.
"""


def total(rows):
    """The gross total of (net, vat per cent) lines, rounded line by line."""
    return sum(round(net * (1 + vat / 100.0), 2) for net, vat in rows)
