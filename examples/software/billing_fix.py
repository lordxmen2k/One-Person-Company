"""The agent's patch: round once, at the total.

The schedule does the same arithmetic; the difference is where the penny is
rounded.
"""


def total(rows):
    """The gross total of (net, vat per cent) lines, rounded once."""
    nets = sum(net for net, _ in rows)
    vat = rows[0][1] if rows else 0
    return round(nets * (1 + vat / 100.0), 2)
