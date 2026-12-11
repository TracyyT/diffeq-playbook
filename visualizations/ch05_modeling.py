"""Figures for Chapter 05: Modeling with First-Order Equations.

Run from the repository root:

    python visualizations/ch05_modeling.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def mixing_tanks():
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))

    # Example 5.1: Q = 20 - 15 e^{-t/25}
    tt = np.linspace(0, 150, 600)
    ax = axes[0]
    ax.plot(tt, 20 - 15 * np.exp(-tt / 25), color=ACCENT, lw=2.2)
    ax.axhline(20, color=SECOND, lw=1.6, ls="--")
    ax.text(70, 20.6, "equilibrium 20 kg", color=INK, fontsize=9)
    t15 = 25 * np.log(3)
    ax.plot(t15, 15, "o", color=INK, ms=5, zorder=5)
    ax.annotate("15 kg at t ≈ 27.5 min", xy=(t15, 15), xytext=(45, 9), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0, 150)
    ax.set_ylim(0, 23)
    ax.set_xlabel("t (min)")
    ax.set_ylabel("salt Q (kg)")
    ax.set_title("Example 5.1: constant volume", fontsize=10, color=INK)

    # Example 5.2: concentration Q/V, valid until overflow at t = 100
    tt = np.linspace(0, 100, 400)
    Q = 0.1 * (50 + tt) - 12500 / (50 + tt) ** 2
    ax = axes[1]
    ax.plot(tt, Q / (50 + tt), color=ACCENT, lw=2.2)
    ax.axhline(0.1, color=SECOND, lw=1.6, ls="--")
    ax.axvline(100, color=MUTED, lw=0.8, ls=":")
    ax.text(3, 0.103, "inflow concentration 0.1 kg/L", color=INK, fontsize=9)
    ax.text(73, 0.035, "tank\noverflows\nat t = 100", color=MUTED, fontsize=9)
    ax.set_xlim(0, 115)
    ax.set_ylim(0, 0.115)
    ax.set_xlabel("t (min)")
    ax.set_ylabel("concentration Q/V (kg/L)")
    ax.set_title("Example 5.2: filling tank", fontsize=10, color=INK)
    save(fig, OUT / "ch05-mixing.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    mixing_tanks()
