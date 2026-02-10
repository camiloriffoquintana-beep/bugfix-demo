def add_positive(a: int, b: int) -> int:
    """Return the sum of two non-negative integers."""
    if a < 0 or b < 0:
        raise ValueError("a and b must be non-negative")
    return a + b
