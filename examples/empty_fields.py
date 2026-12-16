def empty_fields(labels: list[str]) -> int:
    """Count missing labels, treating whitespace as empty."""
    return sum(1 for label in labels if not label or label.isspace())
