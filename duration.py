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


def completed_intervals(elapsed: int, interval: int) -> int:
    """Return the number of complete intervals."""
    if interval <= 0 or elapsed < 0:
        raise ValueError("invalid duration or interval")
    return elapsed // interval
