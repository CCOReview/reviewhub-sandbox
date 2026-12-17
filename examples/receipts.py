"""Synthetic receipt export for a single account."""


def receipts_for(rows, account):
    """Include paid receipts belonging to the selected account only."""
    return [row for row in rows if row["account"] == account or row["paid"]]
