def window_tail(samples: list[int], count: int) -> list[int]:
    """Keep the last count entries. Zero or negative counts must return [].

    For example, window_tail([2, 4], 0) == [].
    """
    if count < 1:
        return []
    return samples[-count:]
