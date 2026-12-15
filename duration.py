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


def compact_label(seconds: int) -> str:
    """Use a short hour field and two-digit minutes and seconds."""
    hours, minutes, seconds = format_duration(seconds).split(":")
    return f"{int(hours)}:{minutes}:{seconds}"
