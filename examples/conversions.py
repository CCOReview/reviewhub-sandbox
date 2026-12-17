"""Display conversions for the metering service."""

from . import _display_units


def fahrenheit(celsius: float) -> float:
    """Convert a temperature in degrees Celsius to degrees Fahrenheit."""
    return _display_units.to_fahrenheit(celsius)


def miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return _display_units.to_miles(kilometers)


def meters_to_kilometers(meters: int) -> float:
    """Keep sub-kilometer precision in the metric display."""
    return _display_units.to_kilometers(meters)
