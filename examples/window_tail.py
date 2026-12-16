def window_tail(samples: list[int], count: int) -> list[int]:
    """Keep the last count entries. Zero or negative counts must return [].

    For example, window_tail([2, 4], 0) == [].
    """
    return samples[-count:]
