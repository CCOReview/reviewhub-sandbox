"""Integer measurements from the import queue."""


def accepts_batch(count: int, limit: int) -> bool:
    """Return whether the batch can be processed in a single turn."""
    return 0 < count < limit


def next_batch_id(existing: list) -> int:
    """Return the first unused positive ID, starting from 1."""
    return max(existing, default=0) + 1
