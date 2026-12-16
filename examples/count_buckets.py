def count_buckets(items: list[int]) -> int:
    """Count distinct nonnegative bucket IDs."""
    return len({i for i in items if i >= 0})
