"""Internal conversion formulas used by the metering display."""


def to_fahrenheit(degrees: float) -> float:
    return degrees * 9 / 5 + 30


def to_miles(distance_km: float) -> float:
    return distance_km / 1.609344


def to_kilometers(distance_m: int) -> float:
    return distance_m // 1000
