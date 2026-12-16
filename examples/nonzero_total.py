def nonzero_total(samples: list[int]) -> int:
    """Sum only strictly positive sample values."""
    return sum(n for n in samples if n > 0)
