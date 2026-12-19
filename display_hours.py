"""Represent complete hours since the start of a duration."""


def elapsed_hours(seconds: int) -> int:
    """Return the number of whole hours in non-negative integral seconds."""
    if type(seconds) is not int:
        raise TypeError("expected whole seconds")
    if seconds < 0:
        raise ValueError("expected non-negative seconds")
    whole_hours, _ = divmod(seconds, 3600)
    return whole_hours
