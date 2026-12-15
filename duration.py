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


def format_elapsed(seconds: int) -> str:
    """Display complete days separately and keep the clock below 24 hours."""
    if type(seconds) is not int:
        raise TypeError("expected an integer")
    if seconds < 0:
        raise ValueError("expected a non-negative duration")
    days, remaining = divmod(seconds, 86400)
    clock = format_duration(remaining)
    return f"{days}d {clock}" if days else clock
