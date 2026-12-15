def page_labels(labels: list[str], page: int, size: int) -> list[str]:
    """Return the requested one-based page."""
    if page < 1 or size <= 0:
        raise ValueError("invalid page")
    start = page * size
    return labels[start:start + size]
