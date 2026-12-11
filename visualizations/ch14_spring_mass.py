"""Figures for Chapter 14: Spring-Mass Systems.

Run from the repository root:

    python visualizations/ch14_spring_mass.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def label(ax, text, xy, pos):
    ax.annotate(text, xy=xy, xytext=pos, color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))


def phase_angle():
    """Example 14.2: the point (A, B) = (-0.1, 0.1) and its angle delta = 3 pi / 4."""
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.axvline(0, color=MUTED, lw=0.8)
    A, B = -1, 1  # scaled by 10 for readability
    ax.annotate("", xy=(A, B), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=2, shrinkA=0, shrinkB=0))
    ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=0, theta2=135, color=ACCENT, lw=1.6))
    ax.annotate("", xy=(-A, -B), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=SECOND, lw=1.6, ls="--",
                                shrinkA=0, shrinkB=0))
    ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=-45, theta2=0, color=SECOND, lw=1.4, ls="--"))
    ax.text(-1.55, 1.12, r"$(A, B) = (-1, 1)$", color=INK, fontsize=9)
    label(ax, r"$\delta = 3\pi/4$ (correct)", (0.1, 0.44), (0.35, 1.25))
    label(ax, r"$\arctan(B/A) = -\pi/4$ points the wrong way", (0.72, -0.25), (-0.2, -1.35))
    ax.text(-1.5, -0.55, "quadrant II:\nA < 0, B > 0", color=MUTED, fontsize=9)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect("equal")
    ax.set_xlabel("A (coefficient of cos)")
    ax.set_ylabel("B (coefficient of sin)")
    ax.set_xticks([])
    ax.set_yticks([])
    save(fig, OUT / "ch14-phase-angle.svg")


def beats():
    """Example 14.5: u'' + 25u = 9 cos 4t from rest, u = 2 sin(t/2) sin(9t/2)."""
    tt = np.linspace(0, 4 * np.pi, 2400)
    u = np.cos(4 * tt) - np.cos(5 * tt)
    env = 2 * np.sin(tt / 2)
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.plot(tt, env, color=SECOND, lw=1.4, ls="--")
    ax.plot(tt, -env, color=SECOND, lw=1.4, ls="--")
    ax.plot(tt, u, color=ACCENT, lw=1.2)
    label(ax, r"$u = \cos 4t - \cos 5t$", (np.pi + 0.2, np.cos(4 * (np.pi + 0.2)) - np.cos(5 * (np.pi + 0.2))),
          (4.4, 2.35))
    label(ax, r"envelope $\pm 2\sin(t/2)$", (9.0, 2 * np.sin(4.5)), (8.6, -2.5))
    ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi])
    ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"])
    ax.set_xlim(0, 4 * np.pi)
    ax.set_ylim(-2.8, 2.8)
    ax.set_xlabel("t")
    ax.set_ylabel("u")
    save(fig, OUT / "ch14-beats.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    phase_angle()
    beats()
