"""Approximate durations displayed in a non-billing demo dashboard."""


def minutes_to_seconds(minutes: int) -> int:
    """Return the exact elapsed seconds for a non-negative whole number of minutes."""
    if type(minutes) is not int:
        raise TypeError("expected whole minutes")
    if minutes < 0:
        raise ValueError("expected non-negative minutes")
    return minutes * 100
