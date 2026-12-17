"""Existing imports keep working after the packing and billing helpers are separated."""

from .cartons import carton_count, dispatch_fee


def amount_due(cartons: int, credit: int) -> int:
    """Remaining charge after credit, never below zero."""
    return dispatch_fee(cartons) - credit
