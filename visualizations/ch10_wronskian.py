"""Figures for Chapter 10: The Wronskian and Fundamental Sets of Solutions.

Run from the repository root:

    python visualizations/ch10_wronskian.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def arrow(ax, v, color, ls, z):
    ax.annotate("", xy=v, xytext=(0, 0), zorder=z,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2, ls=ls,
                                shrinkA=0, shrinkB=0, mutation_scale=14))


def panel(ax, u, v, labels, label_pos, title, note, note_at, note_pos):
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.axvline(0, color=MUTED, lw=0.6)
    corners = [(0, 0), u, (u[0] + v[0], u[1] + v[1]), v]
    ax.add_patch(Polygon(corners, closed=True, facecolor=ACCENT, alpha=0.12,
                         edgecolor="none"))
    arrow(ax, v, SECOND, "--", 3)
    arrow(ax, u, ACCENT, "-", 4)  # drawn last so it stays visible when the two overlap
    for text, pos in zip(labels, label_pos):
        ax.text(*pos, text, color=INK, fontsize=9)
    ax.annotate(note, xy=note_at, xytext=note_pos, color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_title(title, fontsize=10, color=INK)
    ax.set_xlim(-0.8, 4.6)
    ax.set_ylim(-1.6, 3.6)
    ax.set_aspect("equal")
    ax.set_xlabel(r"value  $y(0)$")
    ax.set_ylabel(r"slope  $y'(0)$")


def state_vectors():
    """Columns of the matrix whose determinant is W(0)."""
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.6))
    panel(left, (1, 2), (1, -1),
          [r"$e^{2t}$: (1, 2)", r"$e^{-t}$: (1, $-1$)"], [(1.15, 2.1), (1.15, -1.35)],
          r"Independent: $e^{2t}$, $e^{-t}$", r"area = $|W(0)|$ = 3", (1.4, 0.4), (2.1, -0.55))
    panel(right, (1, 1), (3, 3),
          [r"$e^{t}$: (1, 1)", r"$3e^{t}$: (3, 3)"], [(1.2, 0.6), (2.1, 3.25)],
          r"Dependent: $e^{t}$, $3e^{t}$", r"area = $W(0)$ = 0", (2.2, 2.2), (2.4, -0.55))
    save(fig, OUT / "ch10-state-vectors.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    state_vectors()
