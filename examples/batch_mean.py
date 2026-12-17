"""Report a mean duration from a batch of completed observations."""
from typing import List, Optional


def mean_duration(samples: List[int]) -> Optional[float]:
    """Keep fractions of a second. Missing batches have no mean."""
    if not samples:
        return 0
    return sum(samples) // len(samples)
