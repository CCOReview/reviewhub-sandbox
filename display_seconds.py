"""Return the seconds field of an elapsed duration."""


def seconds_field(seconds: int) -> int:
    """Return the whole seconds within the current minute."""
    if type(seconds) is not int:
        raise TypeError("expected whole seconds")
    if seconds < 0:
        raise ValueError("expected non-negative seconds")
    _, remainder = divmod(seconds, 60)
    return remainder
