"""Figures for Chapter 11: Reduction of Order.

Run from the repository root:

    python visualizations/ch11_reduction_of_order.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def label(ax, text, xy, pos):
    ax.annotate(text, xy=xy, xytext=pos, color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))


def ratio():
    """Example 11.2: y1 = t^2 and y2 = t^2 ln t, and their ratio v = ln t."""
    tt = np.linspace(0.05, 3, 600)
    y1 = tt**2
    y2 = tt**2 * np.log(tt)
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.2))

    left.axhline(0, color=MUTED, lw=0.6)
    left.plot(tt, y1, color=ACCENT, lw=2)
    left.plot(tt, y2, color=SECOND, lw=2, ls="--")
    label(left, r"$y_1 = t^2$", (2.2, 2.2**2), (0.9, 7))
    label(left, r"$y_2 = t^2 \ln t$", (1.8, 1.8**2 * np.log(1.8)), (2.0, -1.6))
    left.set_xlim(0, 3)
    left.set_ylim(-2.5, 10)
    left.set_xlabel("t")
    left.set_ylabel("y")
    left.set_title("Two solutions", fontsize=10, color=INK)

    right.axhline(0, color=MUTED, lw=0.6)
    right.plot(tt, np.log(tt), color=INK, lw=2)
    right.axhline(1, color=MUTED, lw=1, ls=":")
    label(right, r"$v = y_2 / y_1 = \ln t$", (2.0, np.log(2.0)), (1.2, -1.3))
    label(right, "a constant ratio would\nmean a multiple of $y_1$", (0.5, 1), (0.25, 1.35))
    right.set_xlim(0, 3)
    right.set_ylim(-2.5, 2)
    right.set_xlabel("t")
    right.set_ylabel("v")
    right.set_title("Their ratio is not constant", fontsize=10, color=INK)
    save(fig, OUT / "ch11-ratio.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    ratio()
