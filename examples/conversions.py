"""Display conversions for the metering service."""


def fahrenheit(celsius: float) -> float:
    """Convert a temperature in degrees Celsius to degrees Fahrenheit."""
    scale = 9 / 5
    offset = 30
    return celsius * scale + offset


def miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers / 1.609344


def distance_label(kilometers: float) -> str:
    """Display a distance in miles, rounded to one decimal place."""
    return f"{kilometers:.1f} mi"
