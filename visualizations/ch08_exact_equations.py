"""Figures for Chapter 08: Exact Equations.

Run from the repository root:

    python visualizations/ch08_exact_equations.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def level_curves():
    """Example 8.6: F = x^2 + xy + y^2; the solution with y(1) = 1 lies on F = 3."""
    xs = np.linspace(-3, 3, 400)
    X, Y = np.meshgrid(xs, xs)
    F = X**2 + X * Y + Y**2
    fig, ax = plt.subplots(figsize=(5.0, 4.6))
    ax.contour(X, Y, F, levels=[0.5, 1.5, 5, 7], colors=MUTED, linewidths=0.8)
    ax.contour(X, Y, F, levels=[3], colors=[MUTED], linewidths=1.4, linestyles="--")
    xx = np.linspace(-2, 2, 400)[1:-1]
    ax.plot(xx, (-xx + np.sqrt(12 - 3 * xx**2)) / 2, color=ACCENT, lw=2.6)
    ax.plot(1, 1, "o", color=INK, ms=6, zorder=5)
    for (px, py) in [(2, -1), (-2, 1)]:
        ax.plot(px, py, "o", ms=6, mfc="white", mec=INK, mew=1.2, zorder=5)
    ax.text(1.1, 1.15, "y(1) = 1", color=INK, fontsize=9)
    ax.text(-2.85, 2.5, "solution: upper arc of\n$x^2 + xy + y^2 = 3$", color=ACCENT, fontsize=9)
    ax.text(1.05, -1.75, "vertical tangent:\ninterval ends at x = ±2", color=INK, fontsize=9)
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    save(fig, OUT / "ch08-level-curves.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    level_curves()
