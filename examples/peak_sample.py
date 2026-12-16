def peak_sample(samples: list[int]) -> int | None:
    """Return the largest reading, or None when the series is empty."""
    result = None
    for reading in samples:
        if result is None or reading > result:
            result = reading
    return result
