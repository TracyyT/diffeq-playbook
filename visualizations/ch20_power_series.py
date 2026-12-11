"""Figures for Chapter 20: Power Series Review.

Run from the repository root:

    python visualizations/ch20_power_series.py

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


def partial_sums():
    """Example 20.4: 1/(1 + x^2) and partial sums of sum (-1)^n x^(2n)."""
    xx = np.linspace(-1.6, 1.6, 1200)
    f = 1 / (1 + xx**2)
    S = lambda m: sum((-1) ** j * xx ** (2 * j) for j in range(m + 1))
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axvspan(-1, 1, color=ACCENT, alpha=0.06, lw=0)
    for v in (-1, 1):
        ax.axvline(v, color=MUTED, lw=0.8, ls=":")
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.plot(xx, f, color=INK, lw=2.2)
    ax.plot(xx, S(2), color=ACCENT, lw=1.4, ls="--")
    ax.plot(xx, S(5), color=SECOND, lw=1.4, ls=(0, (1.5, 1.5)))
    label(ax, r"$\dfrac{1}{1 + x^2}$", (-1.3, 1 / (1 + 1.3**2)), (-1.55, -1.0))
    label(ax, r"$1 - x^2 + x^4$", (1.25, 1 - 1.25**2 + 1.25**4), (1.05, 2.25))
    xs = 1.08
    label(ax, r"terms up to $x^{10}$", (xs, sum((-1) ** j * xs ** (2 * j) for j in range(6))),
          (0.25, -1.25))
    ax.text(0, -1.75, r"converges for $|x| < 1$", color=MUTED, fontsize=9, ha="center")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-2, 2.6)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    save(fig, OUT / "ch20-partial-sums.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    partial_sums()
