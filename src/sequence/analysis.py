from collections.abc import Callable
from typing import Literal

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def plot_sequence(
    sequence: Callable[[int], list[int]],
    n: int,
    order: Literal["forward", "reverse"] = "forward",
) -> Figure:
    """_summary_

    Args:
        sequence: Function that generates terms given a requested count.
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


def last_term(terms: list[int]) -> int | None:
    return terms[-1] if terms else None
