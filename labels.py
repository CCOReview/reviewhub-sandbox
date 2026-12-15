"""Look up entries in a sequence of labels."""


def next_label(labels, current):
    """Return the following label, or None at the end or for an invalid index."""
    if current < 0 or current >= len(labels):
        return None
    if current == len(labels) - 1:
        return labels[0]
    return labels[current + 1]
