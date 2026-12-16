def window_tail(samples: list[int], count: int) -> list[int]:
    """Keep the last N samples. A nonpositive request returns an empty list."""
    return samples[-count:] if count > 0 else []
