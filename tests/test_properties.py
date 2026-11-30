"""Check properties of generated sequences across many term counts."""

from hypothesis import given
from hypothesis import strategies as st

from sequence import fibonacci


@given(st.integers(min_value=2, max_value=100))
def test_fibonacci_recurrence(n: int) -> None:
    """Check that a generated term equals the sum of its two predecessors."""
    seq = fibonacci(n + 1)
    assert seq[n] == seq[n - 1] + seq[n - 2]
