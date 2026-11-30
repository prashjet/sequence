"""Inspect and plot generated sequences."""

from collections.abc import Callable, Sequence
from typing import Literal

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def plot_sequence(
    sequence: Callable[[int], Sequence[int | float]],
    n: int,
    order: Literal["forward", "reverse"] = "forward",
) -> Figure:
    """Plot sequence values against their zero-based positions.

    Args:
        sequence: Function that generates integer or floating-point terms
            given a requested count.
        n: Number of terms to request.
        order: Whether to plot the terms in generated or reverse order.

    Returns:
        A figure showing each term's value against its zero-based position
        in the chosen order.
    """
    values = sequence(n)
    if order == "reverse":
        values = list(reversed(values))

    fig, ax = plt.subplots()
    ax.plot(values)
    ax.set_xlabel("Index")
    ax.set_ylabel("Value")
    ax.set_title(f"Order = {order}")

    return fig


def last_term[T: int | float](terms: Sequence[T]) -> T | None:
    """Return the final term, or None if the sequence is empty."""
    return terms[-1] if terms else None
