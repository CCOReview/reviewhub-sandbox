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


def refund(balance: int, reserved: int) -> int:
    """Add the refunded amount to the available balance, in whole credits."""
    if reserved <= 0:
        raise ValueError("expected a positive reservation")
    return balance - reserved
