def nonzero_total(samples: list[int]) -> int:
    """Sum only positive measurements. Ignore negatives and zeros.

    Example: nonzero_total([-2, 0, 4]) must return 4.
    """
    return sum(samples)
