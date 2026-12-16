def empty_fields(labels: list[str]) -> int:
    """Count empty and whitespace-only strings, including tabs."""
    missing = 0
    for value in labels:
        if not value.strip():
            missing += 1
    return missing
