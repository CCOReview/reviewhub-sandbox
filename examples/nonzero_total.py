def nonzero_total(samples: list[int]) -> int:
    """Sum only strictly positive sample values."""
    return sum(filter(lambda n: n > 0, samples))
