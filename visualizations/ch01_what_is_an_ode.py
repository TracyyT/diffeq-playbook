"""Figures for Chapter 01: What an ODE Is.

Run from the repository root:

    python visualizations/ch01_what_is_an_ode.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def solution_family():
    """Example 1.7: y' = 2y - 6. General solution y = 3 + C e^{2t}."""
    tt = np.linspace(-2, 1, 600)
    fig, ax = plt.subplots(figsize=(6.0, 3.6))
    for C in [-3, -2, -1, -0.5, 0.5, 1, 2, 3]:
        ax.plot(tt, 3 + C * np.exp(2 * tt), color=MUTED, lw=1)
    ax.plot(tt, 3 + 0 * tt, color=SECOND, lw=2, ls="--")
    ax.plot(tt, 3 - 2 * np.exp(2 * tt), color=ACCENT, lw=2.4)
    ax.plot(0, 1, "o", color=INK, ms=6, zorder=5)
    ax.text(0.22, 3.2, "equilibrium y = 3\n(C = 0)", color=INK, fontsize=9, va="bottom")
    ax.annotate("particular solution\nthrough y(0) = 1 (C = -2)", xy=(0.2, 3 - 2 * np.exp(0.4)),
                xytext=(-1.95, -1.4), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(-2, 1)
    ax.set_ylim(-2.5, 8.5)
    ax.set_xticks([-2, -1, 0, 1])
    ax.set_yticks([0, 1, 3, 6])
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch01-solution-family.svg")


def one_interval():
    """Example 1.3: y = 1/(1 - t) solves y' = y^2 on each side of t = 1."""
    fig, ax = plt.subplots(figsize=(6.0, 3.4))
    left = np.linspace(-3, 0.85, 400)
    right = np.linspace(1.15, 4, 400)
    ax.plot(left, 1 / (1 - left), color=ACCENT, lw=2.4)
    ax.plot(right, 1 / (1 - right), color=MUTED, lw=1.5, ls="--")
    ax.axvline(1, color=MUTED, lw=0.8, ls=":")
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.plot(0, 1, "o", color=INK, ms=6, zorder=5)
    ax.text(-2.9, 2.6, r"solution of the IVP y(0) = 1:" "\n" r"lives on $(-\infty, 1)$", color=INK, fontsize=9)
    ax.text(1.4, -3.4, r"a different solution," "\n" r"on $(1, \infty)$", color=MUTED, fontsize=9)
    ax.text(1.05, 6.2, "t = 1", color=MUTED, fontsize=9)
    ax.set_xlim(-3, 4)
    ax.set_ylim(-5, 7)
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3, 4])
    ax.set_yticks([-4, 0, 1, 4])
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch01-one-interval.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    solution_family()
    one_interval()
