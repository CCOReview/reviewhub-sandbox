"""A small, dependency-free example for pull request reviews."""


def format_duration(seconds: int) -> str:
    """Format a non-negative number of seconds as hours, minutes and seconds."""
    if type(seconds) is not int:
        raise TypeError("expected an integer")
    if seconds < 0:
        raise ValueError("expected a non-negative duration")
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def elapsed(start: int, end: int) -> int:
    """Return elapsed seconds between nonnegative monotone clock ticks."""
    if type(start) is not int or type(end) is not int:
        raise TypeError("expected integer ticks")
    if start < 0 or end < start:
        raise ValueError("invalid tick order")
    return end - start
