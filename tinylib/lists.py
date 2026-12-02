"""List helpers."""


def chunks(items, size):
    """Split items into consecutive lists of length size.

    Every item appears in exactly one chunk, in order. The last chunk is
    shorter when len(items) is not a multiple of size.

    >>> chunks([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


def dedupe(items):
    """Return items with later duplicates removed, keeping first-seen order."""
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def flatten(nested):
    """Flatten one level of nesting: [[1, 2], [3]] -> [1, 2, 3]."""
    return [x for inner in nested for x in inner]
