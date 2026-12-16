def nonzero_total(samples: list[int]) -> int:
    """Sum the positive measurements. Ignore negative readings and zeros."""
    accepted = [reading for reading in samples if reading > 0]
    return sum(accepted)
