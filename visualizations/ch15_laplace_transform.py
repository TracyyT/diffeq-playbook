"""Figures for Chapter 15: The Laplace Transform.

Run from the repository root:

    python visualizations/ch15_laplace_transform.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def domain_of_s():
    """Integrand e^{-st} e^{t} for s = 0.5, 1, 2: grows, stays flat, decays."""
    tt = np.linspace(0, 4, 400)
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    cases = [
        (0.5, ":", "s = 0.5: grows, area infinite"),
        (1.0, "--", "s = 1: flat, area infinite"),
        (2.0, "-", "s = 2: decays, area 1"),
    ]
    for sv, ls, label in cases:
        y = np.exp((1 - sv) * tt)
        ax.plot(tt, y, color=ACCENT, lw=2, ls=ls)
        ax.text(4.08, y[-1], label, color=INK, fontsize=9, va="center")
    ax.fill_between(tt, 0, np.exp(-tt), color=ACCENT, alpha=0.10, lw=0)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 7.8)
    ax.set_xticks([0, 1, 2, 3, 4])
    ax.set_yticks([0, 1, 4, 7])
    ax.set_xlabel("t")
    ax.set_title(r"the integrand $e^{-st}\,e^{t}$ for three values of $s$", fontsize=10, color=INK)
    ax.spines["right"].set_visible(False)
    fig.subplots_adjust(right=0.62)
    save(fig, OUT / "ch15-domain-of-s.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    domain_of_s()
