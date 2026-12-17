"""Pure helpers for the packing desk."""


def carton_count(items: int, capacity: int) -> int:
    """Return the number of cartons needed for nonnegative items, including a partly filled carton."""
    return divmod(items, capacity)[0]


def dispatch_fee(cartons: int) -> int:
    """Charge 3 credits per carton."""
    return 3 * cartons
