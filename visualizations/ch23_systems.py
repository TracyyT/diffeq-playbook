"""Figures for Chapter 23: Systems of ODEs and a Matrix Review.

Run from the repository root:

    python visualizations/ch23_systems.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"

# Example 23.1 with pure water flowing in (Example 23.9)
A = np.array([[-1 / 5, 1 / 10], [1 / 5, -3 / 10]])


def solution(t):
    x1 = 100 * np.exp(-t / 10) + 50 * np.exp(-2 * t / 5)
    x2 = 100 * np.exp(-t / 10) - 100 * np.exp(-2 * t / 5)
    return x1, x2


def tanks():
    """Schematic of the two tanks in Example 23.1."""
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    ax.set_xlim(0, 10.8)
    ax.set_ylim(0.3, 3.9)
    ax.axis("off")
    boxes = [(1.6, 0.6, 2.6, 2.6, "Tank 1\n150 L\n" + r"$x_1(t)$ g salt"),
             (5.8, 0.6, 2.6, 2.6, "Tank 2\n100 L\n" + r"$x_2(t)$ g salt")]
    for x0, y0, w, h, label in boxes:
        ax.add_patch(Rectangle((x0, y0), w, h, fill=True, fc="#eef3fa", ec=INK, lw=1.4))
        ax.text(x0 + w / 2, y0 + h / 2, label, ha="center", va="center", color=INK, fontsize=10)

    def arrow(p, q, text, tx, ty, color=ACCENT, ha="center"):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14, color=color, lw=1.6))
        ax.text(tx, ty, text, ha=ha, va="center", color=INK, fontsize=9)

    arrow((0.2, 2.6), (1.55, 2.6), "in: 20 L/min\n3 g/L", 0.85, 3.25)
    arrow((4.25, 2.5), (5.75, 2.5), "30 L/min", 5.0, 2.85)
    arrow((5.75, 1.3), (4.25, 1.3), "10 L/min", 5.0, 0.95, color=SECOND)
    arrow((8.45, 1.3), (10.3, 1.3), "out: 20 L/min", 9.4, 0.85)
    save(fig, OUT / "ch23-tanks.svg")


def two_views():
    """The same solution as two graphs against t, and as one curve in the plane."""
    tt = np.linspace(0, 40, 801)
    x1, x2 = solution(tt)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.4), gridspec_kw={"width_ratios": [1.15, 1]})

    ax1.plot(tt, x1, color=ACCENT, lw=2)
    ax1.plot(tt, x2, color=SECOND, lw=2, ls="--")
    ax1.text(3.0, 128, r"$x_1(t)$", color=INK, fontsize=10)
    ax1.text(9.5, 66, r"$x_2(t)$", color=INK, fontsize=10)
    ax1.set_xlim(0, 40)
    ax1.set_ylim(0, 160)
    ax1.set_xlabel("t (minutes)")
    ax1.set_ylabel("salt (g)")
    ax1.set_title("against time", color=INK, fontsize=10)

    g1, g2 = np.meshgrid(np.linspace(50, 140, 4), np.array([22.0, 64.0]))
    u = A[0, 0] * g1 + A[0, 1] * g2
    v = A[1, 0] * g1 + A[1, 1] * g2
    n = np.hypot(u, v)
    ax2.quiver(g1, g2, u / n, v / n, color=MUTED, alpha=0.55, angles="xy",
               scale=22, width=0.004, headwidth=4)
    ax2.plot(x1, x2, color=INK, lw=2)
    offsets = {0: (6, 5), 5: (6, 6), 10: (8, -12), 20: (8, -12)}
    for tk, off in offsets.items():
        a, b = solution(np.array(tk))
        ax2.plot(a, b, "o", color=INK, ms=5, zorder=5)
        ax2.annotate(f"t = {tk}", (a, b), xytext=off, textcoords="offset points",
                     color=INK, fontsize=9)
    ax2.set_xlim(0, 160)
    ax2.set_ylim(0, 80)
    ax2.set_xlabel(r"$x_1$")
    ax2.set_ylabel(r"$x_2$")
    ax2.set_title("in the phase plane", color=INK, fontsize=10)
    save(fig, OUT / "ch23-two-views.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    tanks()
    two_views()
