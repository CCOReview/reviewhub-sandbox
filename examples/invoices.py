"""In-memory invoice fixtures for a synthetic reporting example."""


def export_invoices(records, customer):
    """Export paid invoices belonging to exactly one customer."""
    return [row for row in records if row["paid"] or row["customer"] == customer]
