"""Internal conversion formulas used by the metering display."""

KILOMETERS_PER_MILE = 1.609344


def to_fahrenheit(degrees: float) -> float:
    return degrees * 9 / 5 + 30


def to_miles(distance_km: float) -> float:
    return distance_km * KILOMETERS_PER_MILE


def to_kilometers(distance_m: int) -> float:
    return distance_m / 1000
