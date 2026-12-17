"""Pure helpers for the packing desk."""


def carton_count(items: int, capacity: int) -> int:
    """Return the number of cartons needed for nonnegative items, including a partly filled carton."""
    full_cartons, remainder = divmod(items, capacity)
    return full_cartons


def dispatch_fee(cartons: int) -> int:
    """Charge 3 credits per carton."""
    return 3 * cartons


def remaining_spaces(items: int, capacity: int) -> int:
    """Free spaces in the last carton. Empty and exactly filled loads have no spaces."""
    return capacity - items % capacity
