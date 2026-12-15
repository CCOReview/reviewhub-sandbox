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


def in_window(seconds: list[int], start: int, stop: int) -> int:
    """Count items in the half-open interval [start, stop)."""
    if stop < start:
        raise ValueError("invalid window")
    return sum(start <= n <= stop for n in seconds)
