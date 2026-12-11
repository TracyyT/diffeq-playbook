"""Figures for Chapter 04: Linear Equations and Integrating Factors.

Run from the repository root:

    python visualizations/ch04_linear_equations.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def transient_and_steady():
    """Example 4.5: y' + y = sin t. y = (sin t - cos t)/2 + C e^{-t}."""
    tt = np.linspace(0, 12, 800)
    steady = (np.sin(tt) - np.cos(tt)) / 2
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    for y0 in (2.5, 1.2, -0.5, -2.0):
        C = y0 + 0.5  # y(0) = -1/2 + C
        ax.plot(tt, steady + C * np.exp(-tt), color=MUTED, lw=1.2)
    ax.plot(tt, steady, color=ACCENT, lw=2.4)
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.annotate(r"steady state $\frac{1}{2}(\sin t - \cos t)$", xy=(3 * np.pi / 4 + 2 * np.pi, 2 ** -0.5), xytext=(8.3, 1.55),
                color=ACCENT, fontsize=9, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.text(0.55, 2.05, r"transient $Ce^{-t}$ dies out", color=INK, fontsize=9)
    ax.set_xlim(0, 12)
    ax.set_ylim(-2.2, 2.7)
    ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi])
    ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$"])
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch04-transient-steady.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    transient_and_steady()
