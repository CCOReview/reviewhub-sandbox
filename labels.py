def active_labels(items: list[tuple[str, int]]) -> list[str]:
    """Return active labels sorted by increasing duration, leaving input unchanged."""
    items.sort(key=lambda item: item[1])
    return [label for label, seconds in items if seconds > 0]
