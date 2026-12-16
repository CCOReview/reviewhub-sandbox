def peak_sample(samples: list[int]) -> int | None:
    """Return the largest measurement or None for an empty batch."""
    if not samples:
        return None
    return max(samples)
