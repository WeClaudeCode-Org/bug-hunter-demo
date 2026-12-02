"""Small statistics helpers."""


def mean(values):
    """Arithmetic mean. Raises ValueError on an empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def median(values):
    """Median. For an even count, the mean of the two middle values.

    Raises ValueError on an empty sequence. Does not change the input.
    """
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        raise ValueError("median of empty sequence")
    mid = n // 2
    if n % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
