"""Figures for Chapter 18: Impulse Functions.

Run from the repository root:

    python visualizations/ch18_impulse_functions.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, mark_jump, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def pulses():
    """Pulses of width eps and height 1/eps: narrower and taller, area 1."""
    c = 1.0
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    # One color; line style and a direct label tell the pulses apart.
    for eps, ls in zip([1.0, 0.5, 0.25], [":", "--", "-"]):
        h = 1 / eps
        ax.plot([0, c, c, c + eps, c + eps, 2.6], [0, 0, h, h, 0, 0], color=ACCENT, lw=2, ls=ls)
        ax.text(c + eps + 0.04, h - 0.25, rf"$\varepsilon = {eps:g}$, height ${h:g}$",
                color=INK, fontsize=9)
    ax.set_xticks([0, c])
    ax.set_xticklabels(["0", "c"])
    ax.set_yticks([0, 1, 2, 4])
    ax.set_ylim(-0.2, 4.6)
    ax.set_xlim(-0.1, 2.6)
    ax.set_xlabel("t")
    ax.text(1.55, 2.2, "every pulse has area 1", color=MUTED, fontsize=9)
    save(fig, OUT / "ch18-pulses.svg")


def what_jumps():
    """Example 18.4: y'' + 9y = 6 delta(t-1). y has a corner, y' jumps."""
    tt = np.linspace(0, 3.2, 1200)
    on = tt >= 1
    y = np.where(on, 2 * np.sin(3 * (tt - 1)), 0.0)
    dy = np.where(on, 6 * np.cos(3 * (tt - 1)), 0.0)

    fig, axes = plt.subplots(1, 2, figsize=(9, 2.9))
    axes[0].plot(tt, y, color=ACCENT, lw=2)
    axes[0].set_title(r"$y(t)$: continuous, with a corner", fontsize=10, color=INK)
    axes[0].set_yticks([-2, 0, 2])

    axes[1].plot(tt[~on], dy[~on], color=SECOND, lw=2, ls="--")
    axes[1].plot(tt[on], dy[on], color=SECOND, lw=2, ls="--")
    mark_jump(axes[1], 1, 0, 6)
    axes[1].set_title(r"$y'(t)$: jumps by 6 at $t = 1$", fontsize=10, color=INK)
    axes[1].set_yticks([-6, 0, 6])

    for ax in axes:
        ax.axvline(1, color=MUTED, lw=0.8, ls=":")
        ax.set_xticks([0, 1, 2, 3])
        ax.set_xlabel("t")
    save(fig, OUT / "ch18-what-jumps.svg")


def kick_stops_motion():
    """Example 18.6: y'' + y = delta(t - pi), y(0) = 0, y'(0) = 1."""
    tt = np.linspace(0, 3 * np.pi, 1200)
    y = np.where(tt < np.pi, np.sin(tt), 0.0)
    free = np.sin(tt)

    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    ax.plot(tt[tt >= np.pi], free[tt >= np.pi], color=MUTED, lw=1, ls=":")
    ax.plot(tt, y, color=ACCENT, lw=2)
    ax.annotate("kick at $t = \\pi$", xy=(np.pi, 0), xytext=(np.pi + 0.3, 0.75),
                color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=INK, lw=0.8))
    ax.text(5.6, -0.85, "without the kick", color=MUTED, fontsize=9)
    ax.text(0.5, 0.25, r"$y = \sin t$", color=ACCENT)
    ax.text(6.2, 0.1, r"$y = 0$", color=ACCENT)
    ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi])
    ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$"])
    ax.set_yticks([-1, 0, 1])
    ax.set_ylim(-1.2, 1.2)
    ax.set_xlabel("t")
    save(fig, OUT / "ch18-kick-stops-motion.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    pulses()
    what_jumps()
    kick_stops_motion()
