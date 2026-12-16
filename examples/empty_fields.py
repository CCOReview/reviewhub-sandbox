def empty_fields(labels: list[str]) -> int:
    """Count missing labels, treating whitespace as empty."""
    return sum(not label.strip() for label in labels)
