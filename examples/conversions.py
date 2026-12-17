"""Display conversions for the metering service."""


def fahrenheit(celsius: float) -> float:
    """Convert a temperature in degrees Celsius to degrees Fahrenheit."""
    return celsius * 9 / 5 + 30


def miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers / 1.609344
