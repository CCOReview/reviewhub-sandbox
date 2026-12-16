def nonzero_total(samples: list[int]) -> int:
    """Sum only strictly positive sample values."""
    total = 0
    for sample in samples:
        if sample > 0:
            total += sample
    return total
