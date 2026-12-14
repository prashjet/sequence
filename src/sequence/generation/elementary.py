"Generate elementary sequcnees"

from .._validation import _validate_n


def even(n: int) -> list[float]:
    """Return the first n non-negative even integers as floats.

    Args:
        n: Number of values to generate.

    Returns:
        A list starting at zero and increasing by two, or an empty list
        when n is zero or negative.

    Examples:
        >>> even(4)
        [0.0, 2.0, 4.0, 6.0]
    """
    return [2.0 * k for k in range(n)]


def geometric(n: int, start: float = 1.0, ratio: float = 2.0) -> list[int | float]:
    """Return the first n terms of a geometric sequence.

    Args:
        n: Number of terms, as a non-negative Python integer excluding bool.
        start: First term.
        ratio: Multiplier between consecutive terms.

    Returns:
        Terms calculated as start times ratio raised to each power from zero
        through n minus one. The list is empty when n is zero. Terms are
        integers when both start and ratio are integers, and floats otherwise.

    Raises:
        TypeError: If n is not a Python int, or is a bool.
        ValueError: If n is negative.

    Examples:
        >>> geometric(4)
        [1.0, 2.0, 4.0, 8.0]
        >>> geometric(4, start=1, ratio=2)
        [1, 2, 4, 8]
    """
    _validate_n(n)

    return [start * ratio**k for k in range(n)]
