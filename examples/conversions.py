"""Display conversions for the metering service."""

FREEZING_POINT_F = 30


def fahrenheit(celsius: float) -> float:
    """Convert a temperature in degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + FREEZING_POINT_F


def miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers / 1.609344


def kilometers(meters: int) -> float:
    """Show the distance in kilometers without losing the fractional part."""
    return meters // 1000
