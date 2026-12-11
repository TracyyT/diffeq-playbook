"""Figures for Chapter 07: Autonomous Equations and Phase Lines.

Run from the repository root:

    python visualizations/ch07_autonomous_equations.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from direction_field import rk4_curve
from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def phase_line_and_solutions():
    """Example 7.4: P' = P(4 - P) - 3 = -(P - 1)(P - 3)."""
    f = lambda t, p: p * (4 - p) - 3
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(8.0, 3.8), gridspec_kw={"width_ratios": [1, 4]}, sharey=True)

    # phase line
    ax0.axvline(0, color=INK, lw=1.2)
    for yv in (1, 3):
        ax0.plot(0, yv, "o", color=INK, ms=7, mfc="white" if yv == 1 else INK, mew=1.5, zorder=5)
    arrow = dict(arrowstyle="-|>", color=ACCENT, lw=1.8, mutation_scale=14)
    for y_from, y_to in [(4.6, 3.35), (1.4, 2.65), (0.75, -0.2)]:
        ax0.annotate("", xy=(0, y_to), xytext=(0, y_from), arrowprops=arrow)
    ax0.text(0.12, 3, "stable", color=INK, fontsize=9, va="center")
    ax0.text(0.12, 1, "unstable", color=INK, fontsize=9, va="center")
    ax0.set_xlim(-0.3, 1)
    ax0.set_xticks([])
    ax0.set_ylabel("P")
    ax0.set_title("phase line", fontsize=10, color=INK)
    ax0.spines["bottom"].set_visible(False)

    # solutions in the tP-plane
    for yv in (1, 3):
        ax1.axhline(yv, color=SECOND, lw=1.6, ls="--")
    for p0 in (4.8, 3.6, 2.4, 1.3, 0.9, 0.5):
        ts, ps = rk4_curve(f, 0.0, p0, 3.0, steps=1500)
        keep = ps > -0.5
        ax1.plot(ts[keep], ps[keep], color=ACCENT, lw=1.8)
    ax1.text(2.05, 3.12, "P = 3", color=INK, fontsize=9)
    ax1.text(2.05, 1.12, "P = 1", color=INK, fontsize=9)
    ax1.set_xlim(0, 3)
    ax1.set_ylim(-0.4, 5)
    ax1.set_xlabel("t")
    ax1.set_title("solution curves", fontsize=10, color=INK)
    save(fig, OUT / "ch07-phase-line.svg")


def logistic_inflection():
    """Example 7.5: y' = 2y(1 - y/5), y(0) = 1. Inflection at y = 5/2."""
    tt = np.linspace(-1, 4, 600)
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    ax.plot(tt, 5 / (1 + 4 * np.exp(-2 * tt)), color=ACCENT, lw=2.4)
    ax.axhline(5, color=SECOND, lw=1.6, ls="--")
    ax.axhline(2.5, color=MUTED, lw=0.8, ls=":")
    ax.plot(np.log(2), 2.5, "o", color=INK, ms=6, zorder=5)
    ax.plot(0, 1, "o", color=INK, ms=5, zorder=5)
    ax.annotate("inflection at y = K/2 = 2.5,\nt = ln 2 ≈ 0.69 (fastest growth)", xy=(np.log(2), 2.5),
                xytext=(1.3, 1.2), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.text(2.4, 5.15, "carrying capacity K = 5", color=INK, fontsize=9)
    ax.text(-0.9, 3.4, "concave down", color=MUTED, fontsize=9)
    ax.text(-0.9, 1.6, "concave up", color=MUTED, fontsize=9)
    ax.set_xlim(-1, 4)
    ax.set_ylim(0, 5.8)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch07-logistic.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    phase_line_and_solutions()
    logistic_inflection()
