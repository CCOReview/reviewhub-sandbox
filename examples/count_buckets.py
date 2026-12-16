def count_buckets(items: list[int]) -> int:
    """Count distinct nonnegative bucket IDs."""
    buckets = set()
    for value in items:
        if value >= 0:
            buckets.add(value)
    return len(buckets)
