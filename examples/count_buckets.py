def count_buckets(items: list[int]) -> int:
    """Count distinct nonnegative bucket IDs."""
    return len({bucket for bucket in items if bucket >= 0})
