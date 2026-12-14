"Helper validation functions"


def _validate_n(n: int) -> None:
    """Check that n is a non-negative integer, excluding bool."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("n must be non-negative.")
