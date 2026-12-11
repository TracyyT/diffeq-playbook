"""Figures for Chapter 19: Convolution.

Run from the repository root:

    python visualizations/ch19_convolution.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def flip_and_slide():
    """Example 19.3: (f * g)(t) with f(t) = e^{-t}, g(t) = u_1(t), at t = 2.5."""
    t0 = 2.5
    tau = np.linspace(0, 4, 800)
    g = np.where(tau >= 1, 1.0, 0.0)
    f_flipped = np.where(tau <= t0, np.exp(-(t0 - tau)), np.nan)
    product = np.where((tau >= 1) & (tau <= t0), np.exp(-(t0 - tau)), 0.0)

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.1))

    ax = axes[0]
    ax.fill_between(tau, 0, product, color=ACCENT, alpha=0.18, lw=0)
    ax.plot(tau[tau < 1], g[tau < 1], color=SECOND, lw=2, ls="--")
    ax.plot(tau[tau >= 1], g[tau >= 1], color=SECOND, lw=2, ls="--")
    ax.plot(tau, f_flipped, color=ACCENT, lw=2)
    ax.axvline(t0, color=MUTED, lw=0.8, ls=":")
    ax.text(3.05, 1.06, r"$g(\tau) = u_1(\tau)$", color=INK, fontsize=9)
    ax.text(0.05, 0.42, r"$f(t-\tau) = e^{-(t-\tau)}$", color=INK, fontsize=9)
    ax.text(1.55, 0.25, "area =\n" + r"$(f*g)(2.5)$", color=INK, fontsize=9)
    ax.set_xticks([0, 1, t0, 4])
    ax.set_xticklabels(["0", "1", r"$t = 2.5$", "4"])
    ax.set_yticks([0, 1])
    ax.set_ylim(0, 1.25)
    ax.set_xlabel(r"$\tau$")
    ax.set_title("the integrand at one time t", fontsize=10, color=INK)

    tt = np.linspace(0, 6, 600)
    y = np.where(tt >= 1, 1 - np.exp(-(tt - 1)), 0.0)
    ax = axes[1]
    ax.plot(tt, y, color=ACCENT, lw=2)
    ax.plot(t0, 1 - np.exp(-(t0 - 1)), "o", color=INK, ms=6)
    ax.annotate("the shaded area", xy=(t0, 1 - np.exp(-(t0 - 1))), xytext=(3.2, 0.45),
                color=INK, fontsize=9, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xticks([0, 1, t0, 4, 6])
    ax.set_xticklabels(["0", "1", "2.5", "4", "6"])
    ax.set_yticks([0, 0.5, 1])
    ax.set_ylim(0, 1.25)
    ax.set_xlabel("t")
    ax.set_title(r"$(f*g)(t) = u_1(t)\,\left(1 - e^{-(t-1)}\right)$", fontsize=10, color=INK)
    save(fig, OUT / "ch19-flip-and-slide.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    flip_and_slide()
