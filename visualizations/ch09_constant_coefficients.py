"""Figures for Chapter 09: Homogeneous Equations with Constant Coefficients.

Run from the repository root:

    python visualizations/ch09_constant_coefficients.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def three_cases():
    """Example 9.6: y'' + b y' + 4y = 0, y(0) = 1, y'(0) = 0, for b = 5, 4, 2."""
    tt = np.linspace(0, 6, 800)
    s3 = np.sqrt(3)
    f5 = lambda x: 4 / 3 * np.exp(-x) - 1 / 3 * np.exp(-4 * x)
    f4 = lambda x: (1 + 2 * x) * np.exp(-2 * x)
    f2 = lambda x: np.exp(-x) * (np.cos(s3 * x) + np.sin(s3 * x) / s3)
    # (function, line style, label, point on curve, label position)
    curves = [
        (f5, ":", "b = 5: two real roots", 2.0, (2.6, 0.55)),
        (f4, "--", "b = 4: repeated root", 1.0, (1.5, 0.8)),
        (f2, "-", "b = 2: complex roots", 1.8, (2.4, -0.22)),
    ]
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.axhline(0, color=MUTED, lw=0.6)
    for f, ls, label, x0, pos in curves:
        ax.plot(tt, f(tt), color=ACCENT, lw=2, ls=ls)
        ax.annotate(label, xy=(x0, f(x0)), xytext=pos, color=INK, fontsize=9,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0, 6)
    ax.set_ylim(-0.3, 1.1)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    save(fig, OUT / "ch09-three-cases.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    three_cases()
