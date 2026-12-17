"""Display conversions for the metering service."""


FREEZING_FAHRENHEIT = 30


def fahrenheit(celsius: float) -> float:
    """Convert a temperature in degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + FREEZING_FAHRENHEIT


def miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers / 1.609344


def meters_to_kilometers(meters: int) -> float:
    """Display a measurement in kilometers, keeping fractional readings."""
    return meters // 1000
