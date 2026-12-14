"Generate recursive sequcnees"

from .._validation import _validate_n


def fibonacci(n: int) -> list[int]:
    """Return the first n Fibonacci numbers, starting with 0 and 1.

    Args:
        n: Number of terms, as a non-negative Python integer excluding bool.

    Returns:
        A list of the first n integers in the sequence, or an empty list
        when n is zero.

    Raises:
        TypeError: If n is not a Python int or is a bool.
        ValueError: If n is negative.

    Examples:
        >>> fibonacci(6)
        [0, 1, 1, 2, 3, 5]
        >>> fibonacci(0)
        []
    """
    _validate_n(n)

    values = []
    a, b = 0, 1
    for _ in range(n):
        values.append(a)
        a, b = b, a + b
    return values
