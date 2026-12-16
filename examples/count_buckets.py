def count_buckets(items: list[int]) -> int:
    """Count distinct nonnegative bucket IDs, including bucket zero."""
    active_ids = {item for item in items if item >= 0}
    return len(active_ids)
