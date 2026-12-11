"""Figures for Chapter 17: Step Functions.

Run from the repository root:

    python visualizations/ch17_step_functions.py

Writes SVG files to assets/figures/. Output is deterministic, so re-running
without changes produces identical files.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, mark_jump, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def unit_step():
    c = 2.0
    fig, ax = plt.subplots(figsize=(5.2, 2.6))
    ax.plot([0, c], [0, 0], color=ACCENT, lw=2)
    ax.plot([c, 5], [1, 1], color=ACCENT, lw=2)
    mark_jump(ax, c, 0, 1)
    ax.set_xticks([0, c])
    ax.set_xticklabels(["0", "c"])
    ax.set_yticks([0, 1])
    ax.set_ylim(-0.3, 1.4)
    ax.set_xlim(-0.2, 5)
    ax.set_xlabel("t")
    ax.text(3.4, 1.1, r"$u_c(t)$", color=INK)
    ax.text(0.6, 0.1, "off", color=MUTED)
    ax.text(3.4, 0.75, "on", color=MUTED)
    save(fig, OUT / "ch17-unit-step.svg")


def shift_vs_chop():
    """f(t), the delayed copy u_c(t) f(t-c), and the chopped u_c(t) f(t)."""
    c = 2.0
    tt = np.linspace(0, 8, 800)
    f = lambda x: np.sin(1.5 * x) * np.exp(-0.15 * x) + 0.6

    fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
    titles = [r"$f(t)$", r"$u_c(t)\,f(t-c)$: delayed copy", r"$u_c(t)\,f(t)$: chopped"]

    axes[0].plot(tt, f(tt), color=INK, lw=2)

    delayed = np.where(tt >= c, f(tt - c), 0.0)
    axes[1].plot(tt, f(tt), color=MUTED, lw=1, ls=":")
    axes[1].plot(tt[tt < c], delayed[tt < c], color=ACCENT, lw=2)
    axes[1].plot(tt[tt >= c], delayed[tt >= c], color=ACCENT, lw=2)
    mark_jump(axes[1], c, 0, f(0))

    chopped = np.where(tt >= c, f(tt), 0.0)
    axes[2].plot(tt, f(tt), color=MUTED, lw=1, ls=":")
    axes[2].plot(tt[tt < c], chopped[tt < c], color=SECOND, lw=2, ls="--")
    axes[2].plot(tt[tt >= c], chopped[tt >= c], color=SECOND, lw=2, ls="--")
    mark_jump(axes[2], c, 0, f(c))

    for ax, title in zip(axes, titles):
        ax.set_title(title, fontsize=10, color=INK)
        ax.set_xlabel("t")
        ax.set_xticks([0, c])
        ax.set_xticklabels(["0", "c"])
        ax.set_ylim(-0.6, 2.0)
    axes[0].set_yticks([0])
    save(fig, OUT / "ch17-shift-vs-chop.svg")


def example_piecewise():
    """Example 17.1: 3 on [0,2), t on [2,4), 0 after."""
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    ax.plot([0, 2], [3, 3], color=ACCENT, lw=2)
    ax.plot([2, 4], [2, 4], color=ACCENT, lw=2)
    ax.plot([4, 6], [0, 0], color=ACCENT, lw=2)
    mark_jump(ax, 2, 3, 2)
    mark_jump(ax, 4, 4, 0)
    ax.set_xticks([0, 2, 4, 6])
    ax.set_yticks([0, 2, 3, 4])
    ax.set_ylim(-0.5, 4.8)
    ax.set_xlabel("t")
    ax.text(0.5, 3.25, "3", color=MUTED)
    ax.text(2.7, 3.6, "t", color=MUTED)
    ax.text(4.8, 0.25, "0", color=MUTED)
    save(fig, OUT / "ch17-example-piecewise.svg")


def example_ivp():
    """Example 17.7: y'' + 3y' + 2y = 2 - 2 u_1(t), y(0) = y'(0) = 0."""
    tt = np.linspace(0, 6, 900)
    h = lambda x: 1 - 2 * np.exp(-x) + np.exp(-2 * x)
    y = h(tt) - np.where(tt >= 1, h(tt - 1), 0.0)
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    ax.axvspan(0, 1, color=SECOND, alpha=0.10, lw=0)
    ax.plot(tt, y, color=ACCENT, lw=2)
    ax.axvline(1, color=MUTED, lw=0.8, ls=":")
    ax.text(0.05, 0.53, "forcing on", color=SECOND, fontsize=9)
    ax.text(1.08, 0.53, "forcing off", color=MUTED, fontsize=9)
    ax.text(2.4, 0.18, r"$y(t)$", color=ACCENT)
    ax.set_xticks([0, 1, 2, 3, 4, 5, 6])
    ax.set_yticks([0, 0.2, 0.4])
    ax.set_ylim(-0.02, 0.6)
    ax.set_xlabel("t")
    save(fig, OUT / "ch17-example-ivp.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    unit_step()
    shift_vs_chop()
    example_piecewise()
    example_ivp()
