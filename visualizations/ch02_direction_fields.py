"""Figures for Chapter 02: Direction Fields.

Run from the repository root:

    python visualizations/ch02_direction_fields.py

Writes SVG files to assets/figures/. Uses the same plot_direction_field tool
that the chapter shows students. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from direction_field import plot_direction_field
from style import ACCENT, INK, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def autonomous():
    """Example 2.1: y' = 2 - y."""
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    plot_direction_field(lambda t, y: 2 - y + 0 * t, (-2, 4), (-1, 5), density=19,
                         initial_points=[(0, 4.5), (0, 3.2), (0, 0.8), (0, -0.5)], ax=ax)
    ax.axhline(2, color=SECOND, lw=2, ls="--")
    ax.text(-1.9, 2.12, "equilibrium y = 2", color=INK, fontsize=9)
    save(fig, OUT / "ch02-autonomous.svg")


def isoclines():
    """Example 2.2: y' = 2t - y with isoclines y = 2t - m."""
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    plot_direction_field(lambda t, y: 2 * t - y, (-3, 3), (-5, 5), density=19,
                         initial_points=[(0, 3), (0, -4), (-2, 4)], ax=ax)
    tt = np.linspace(-3, 3, 10)
    for mv, ls in [(0, ":"), (2, "--"), (-2, ":")]:
        color = SECOND if mv == 2 else INK
        ax.plot(tt, 2 * tt - mv, color=color, lw=1.6 if mv == 2 else 1, ls=ls)
    ax.text(2.05, 4.55, "m = 0", color=INK, fontsize=9)
    ax.text(2.05, 0.9, "m = 2:\nalso a solution", color=INK, fontsize=9)
    ax.text(0.95, 4.55, "m = −2", color=INK, fontsize=9)
    save(fig, OUT / "ch02-isoclines.svg")


def four_quadrants():
    """Example 2.3: y' = t^2 - y^2 with nullclines y = t and y = -t."""
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    plot_direction_field(lambda t, y: t**2 - y**2, (-3, 3), (-3, 3), density=21,
                         initial_points=[(0, 0), (-3, 1.5), (0, 2.0), (0, -2.0)], ax=ax)
    tt = np.linspace(-3, 3, 10)
    ax.plot(tt, tt, color=SECOND, lw=1.6, ls="--")
    ax.plot(tt, -tt, color=SECOND, lw=1.6, ls="--")
    for (x, yv, s) in [(2.2, 0.25, "+"), (-2.4, 0.25, "+"), (0.15, 2.35, "−"), (0.15, -2.6, "−")]:
        ax.text(x, yv, s, color=INK, fontsize=14, fontweight="bold")
    ax.text(1.55, 2.6, "y = t", color=INK, fontsize=9)
    ax.annotate("y = −t", xy=(-2.0, 2.0), xytext=(-1.35, 2.7), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.6))
    save(fig, OUT / "ch02-four-quadrants.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    autonomous()
    isoclines()
    four_quadrants()
