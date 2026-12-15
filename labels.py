"""Look up entries in a sequence of labels."""


def next_label(labels, current):
    """Return the following label, or None at the end or for an invalid index."""
    if current < 0 or current + 1 >= len(labels):
        return None
    return labels[current + 1]
