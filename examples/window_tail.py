def window_tail(samples: list[int], count: int) -> list[int]:
    """Keep the last N samples, returning an empty list when N is zero."""
    return samples[-count:] if count > 0 else []
