"""Helpers for displaying consecutive labels."""


def adjacent_labels(labels):
    """Pair each label with its successor, preserving sequence order."""
    return list(zip(labels, labels[1:]))
