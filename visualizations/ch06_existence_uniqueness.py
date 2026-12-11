"""Figures for Chapter 06: Existence and Uniqueness.

Run from the repository root:

    python visualizations/ch06_existence_uniqueness.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def blowup_depends_on_y0():
    """Example 6.3: y' = e^t y^2, y(0) = y0. y = y0 / (y0 + 1 - y0 e^t)."""
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    for y0, ls in [(2.0, "-"), (1.0, "--"), (0.5, ":")]:
        tstar = np.log(1 + 1 / y0)
        tt = np.linspace(-2.5, tstar - 0.01, 600)
        ax.plot(tt, y0 / (y0 + 1 - y0 * np.exp(tt)), color=ACCENT, lw=2, ls=ls)
        ax.axvline(tstar, color=MUTED, lw=0.8, ls=":")
        ax.text(tstar + 0.03, 7.2, f"$t^* = \\ln(1 + 1/{y0:g})$", color=INK, fontsize=8, rotation=90, va="top")
        ax.plot(0, y0, "o", color=INK, ms=4, zorder=5)
    tt = np.linspace(-2.5, 3, 400)
    ax.plot(tt, -0.5 / (0.5 + 0.5 * np.exp(tt)), color=SECOND, lw=2, ls="--")
    ax.text(1.4, -0.75, "y(0) = −1/2: exists for all t", color=INK, fontsize=9)
    ax.text(-2.4, 2.3, "y(0) = 2, 1, 1/2:\nlarger start, earlier blow-up", color=INK, fontsize=9)
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.set_xlim(-2.5, 3)
    ax.set_ylim(-1.2, 7.5)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch06-blowup.svg")


def nonuniqueness():
    """Example 6.4: y' = 3 y^{2/3}, y(0) = 0. y = 0 and y = (t - c)^3 for t >= c."""
    fig, ax = plt.subplots(figsize=(5.8, 3.4))
    tt = np.linspace(-0.5, 2.2, 600)
    ax.plot(tt, 0 * tt, color=SECOND, lw=2.4, ls="--")
    for c, ls in [(0.0, "-"), (0.6, "-"), (1.2, "-")]:
        ax.plot(tt, np.where(tt >= c, (tt - c) ** 3, 0.0), color=ACCENT, lw=1.8, ls=ls)
    ax.plot(0, 0, "o", color=INK, ms=6, zorder=5)
    ax.text(1.2, 4.5, r"$y = t^3$", color=INK, fontsize=9)
    ax.text(2.25, 3.9, r"$y = (t - 0.6)^3$", color=INK, fontsize=9)
    ax.text(2.25, 0.85, r"$y = (t - 1.2)^3$", color=INK, fontsize=9)
    ax.text(-0.45, 0.35, "y = 0", color=INK, fontsize=9)
    ax.text(0.05, 6.2, "every curve here passes through (0, 0)\n" r"and solves $y' = 3y^{2/3}$", color=INK, fontsize=9)
    ax.set_xlim(-0.5, 3.1)
    ax.set_ylim(-0.6, 7.2)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch06-nonuniqueness.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    blowup_depends_on_y0()
    nonuniqueness()
