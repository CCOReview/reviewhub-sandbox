def window_tail(samples: list[int], count: int) -> list[int]:
    """Keep the last N samples. A nonpositive request returns an empty list."""
    if count <= 0:
        return []
    start = max(0, len(samples) - count)
    return samples[start:]
