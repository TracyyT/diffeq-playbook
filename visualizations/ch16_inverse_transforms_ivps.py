"""Figures for Chapter 16: Inverse Transforms and Solving IVPs.

Run from the repository root:

    python visualizations/ch16_inverse_transforms_ivps.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def parameter_sweep():
    """Example 16.6: inverse of (s+5)/(s^2+4s+k) for k = 3, 4, 8."""
    tt = np.linspace(0, 4, 600)
    f3 = lambda x: 2 * np.exp(-x) - np.exp(-3 * x)
    f4 = lambda x: np.exp(-2 * x) + 3 * x * np.exp(-2 * x)
    f8 = lambda x: np.exp(-2 * x) * (np.cos(2 * x) + 1.5 * np.sin(2 * x))
    # (function, line style, label, point on curve, label position)
    curves = [
        (f3, ":", "k = 3: two real roots", 2.0, (2.35, 0.48)),
        (f4, "--", "k = 4: repeated root", 1.0, (1.4, 0.78)),
        (f8, "-", "k = 8: complex roots", 1.7, (2.0, -0.25)),
    ]
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.axhline(0, color=MUTED, lw=0.6)
    for f, ls, label, x0, pos in curves:
        ax.plot(tt, f(tt), color=ACCENT, lw=2, ls=ls)
        ax.annotate(label, xy=(x0, f(x0)), xytext=pos, color=INK, fontsize=9,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0, 4)
    ax.set_ylim(-0.35, 1.35)
    ax.set_xticks([0, 1, 2, 3, 4])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("t")
    save(fig, OUT / "ch16-parameter-sweep.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    parameter_sweep()
