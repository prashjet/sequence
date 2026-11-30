"""Test Fibonacci values, boundary cases, and input validation."""

from typing import cast

import pytest

from sequence import fibonacci


def test_first_six_terms() -> None:
    """Check the starting values and the next four terms."""
    assert fibonacci(6) == [0, 1, 1, 2, 3, 5]


@pytest.mark.parametrize(
    ("n", "expected"),
    [(0, []), (1, [0]), (2, [0, 1])],
)
def test_boundaries(n: int, expected: list[int]) -> None:
    """Check requests that stop at or before the first two terms."""
    assert fibonacci(n) == expected


@pytest.mark.parametrize("n", [1.5, "3", True, None])
def test_non_integer_n_is_rejected(n: float | str | bool | None) -> None:
    """Check runtime type validation, including rejection of booleans."""
    with pytest.raises(TypeError, match="integer"):
        fibonacci(cast(int, n))


def test_negative_n_is_rejected() -> None:
    """Check that a negative term count raises ValueError."""
    with pytest.raises(ValueError, match="non-negative"):
        fibonacci(-1)
