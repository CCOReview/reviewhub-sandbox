def nonzero_total(samples: list[int]) -> int:
    """Sum only strictly positive sample values."""
    return sum(value for value in samples if value > 0)
