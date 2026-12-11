"""Figures for Chapter 13: Variation of Parameters.

Run from the repository root:

    python visualizations/ch13_variation_of_parameters.py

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


def secant():
    """Example 13.2: y'' + 9y = 9 sec 3t on (-pi/6, pi/6), starting from rest."""
    edge = np.pi / 6
    tt = np.linspace(-edge + 1e-4, edge - 1e-4, 1200)
    forcing = 1 / np.cos(3 * tt)  # g / 9
    y = np.cos(3 * tt) * np.log(np.cos(3 * tt)) + 3 * tt * np.sin(3 * tt)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhline(0, color=MUTED, lw=0.6)
    for x in (-edge, edge):
        ax.axvline(x, color=MUTED, lw=0.8, ls=":")
    ax.plot(tt, forcing, color=SECOND, lw=1.6, ls="--")
    ax.plot(tt, y, color=ACCENT, lw=2)
    label(ax, r"forcing $g/9 = \sec 3t$ blows up", (0.45, 1 / np.cos(1.35)), (0.02, 4.3))
    yv = lambda x: np.cos(3 * x) * np.log(np.cos(3 * x)) + 3 * x * np.sin(3 * x)
    label(ax, r"solution $y$ stays below $\pi/2$", (-0.3, yv(-0.3)), (-0.5, -0.9))
    ax.text(edge - 0.01, -1.35, r"$t = \pi/6$", color=MUTED, fontsize=9, ha="right")
    ax.text(-edge + 0.01, -1.35, r"$t = -\pi/6$", color=MUTED, fontsize=9)
    ax.set_xlim(-0.56, 0.56)
    ax.set_ylim(-1.5, 5)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch13-secant.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    secant()
