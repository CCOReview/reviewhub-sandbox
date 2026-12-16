def peak_sample(samples: list[int]) -> int | None:
    """Return the largest measurement or None for an empty batch."""
    return max(samples, default=None)
