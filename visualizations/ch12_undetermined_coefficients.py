"""Figures for Chapter 12: Undetermined Coefficients.

Run from the repository root:

    python visualizations/ch12_undetermined_coefficients.py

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


def resonance():
    """y'' + 9y = 6 cos(wt) from rest, for w = 3 (resonance) and w = 2."""
    tt = np.linspace(0, 10, 2000)
    y_res = tt * np.sin(3 * tt)
    y_off = 1.2 * (np.cos(2 * tt) - np.cos(3 * tt))
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.plot(tt, tt, color=MUTED, lw=0.8, ls=":")
    ax.plot(tt, -tt, color=MUTED, lw=0.8, ls=":")
    ax.plot(tt, y_res, color=ACCENT, lw=1.6)
    ax.plot(tt, y_off, color=SECOND, lw=1.6, ls="--")
    label(ax, r"forcing $6\cos 3t$ (resonance): $y = t\sin 3t$",
          (8.9, 8.9 * np.sin(3 * 8.9)), (2.6, 9.6))
    label(ax, r"forcing $6\cos 2t$: stays bounded", (4.35, 1.2 * (np.cos(8.7) - np.cos(13.05))),
          (4.6, -9.6))
    label(ax, r"envelope $\pm t$", (1.2, 1.2), (0.3, 5.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(-10.5, 11)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch12-resonance.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    resonance()
