"""Figures for Chapter 03: Separable Equations.

Run from the repository root:

    python visualizations/ch03_separable_equations.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from direction_field import plot_direction_field
from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def implicit_circle():
    """Example 3.2: (t-1)^2 + (y+2)^2 = 5; the solution through (0,-4) is the lower arc."""
    r = np.sqrt(5)
    th = np.linspace(0, np.pi, 400)
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    ax.plot(1 + r * np.cos(th), -2 + r * np.sin(th), color=MUTED, lw=1.5, ls="--")
    tt = np.linspace(1 - r, 1 + r, 600)[1:-1]
    ax.plot(tt, -2 - np.sqrt(5 - (tt - 1) ** 2), color=ACCENT, lw=2.4)
    ax.plot(0, -4, "o", color=INK, ms=6, zorder=5)
    for x in (1 - r, 1 + r):
        ax.plot(x, -2, "o", ms=6, mfc="white", mec=INK, mew=1.2, zorder=5)
        ax.axvline(x, color=MUTED, lw=0.6, ls=":")
    ax.axhline(-2, color=SECOND, lw=1, ls=":")
    ax.text(-1.5, 0.3, "upper arc: the other branch", color=MUTED, fontsize=9)
    ax.text(-1.15, -4.35, "y(0) = −4", color=INK, fontsize=9)
    ax.text(2.0, -4.7, "solution:\nlower arc", color=ACCENT, fontsize=9)
    ax.text(-0.1, -1.8, "y = −2: y′ undefined", color=SECOND, fontsize=9)
    ax.set_xticks([1 - r, 0, 1, 1 + r])
    ax.set_xticklabels([r"$1-\sqrt{5}$", "0", "1", r"$1+\sqrt{5}$"])
    ax.set_yticks([-4, -2, 0])
    ax.set_xlim(-1.6, 3.6)
    ax.set_ylim(-4.9, 0.6)
    ax.set_aspect("equal")
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch03-implicit-circle.svg")


def equilibria():
    """Example 3.4: y' = y^2 - 4 with equilibria y = 2 and y = -2."""
    fig, ax = plt.subplots(figsize=(5.4, 4.2))
    plot_direction_field(lambda t, y: y**2 - 4 + 0 * t, (-2, 2), (-4, 4), density=19,
                         initial_points=[(0, 0), (0, 1.8), (0, -3)], ax=ax)
    for c in (2, -2):
        ax.axhline(c, color=SECOND, lw=2, ls="--")
    ax.text(-1.95, 2.2, "y = 2 (lost when dividing)", color=INK, fontsize=9)
    ax.text(-1.95, -2.45, "y = −2 (lost when dividing)", color=INK, fontsize=9)
    ax.text(0.15, 0.25, r"$y=-2\tanh 2t$", color=ACCENT, fontsize=9)
    save(fig, OUT / "ch03-equilibria.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    implicit_circle()
    equilibria()
