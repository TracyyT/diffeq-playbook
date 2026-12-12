"""Figures for Chapter 22: General Solutions and the Radius of Convergence.

Run from the repository root:

    python visualizations/ch22_radius_of_convergence.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def radius_disk():
    """Zeros of P = x^2 - 2x + 5 in the complex plane and the disk about x0 = 0."""
    rho = np.sqrt(5)
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    th = np.linspace(0, 2 * np.pi, 400)
    ax.fill(rho * np.cos(th), rho * np.sin(th), color=ACCENT, alpha=0.08, lw=0)
    ax.plot(rho * np.cos(th), rho * np.sin(th), color=ACCENT, lw=1.4, ls="--")
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.axvline(0, color=MUTED, lw=0.6)
    # guaranteed real interval
    ax.plot([-rho, rho], [0, 0], color=ACCENT, lw=4, solid_capstyle="butt")
    # radius segment to the zero 1 + 2i
    ax.plot([0, 1], [0, 2], color=INK, lw=1.0)
    ax.text(0.18, 1.15, r"$\sqrt{5}$", color=INK, fontsize=11)
    for y in (2, -2):
        ax.plot(1, y, "x", color=SECOND, ms=10, mew=2.2, zorder=5)
    ax.text(1.18, 2.12, r"$1 + 2i$", color=INK, fontsize=10)
    ax.text(1.18, -2.35, r"$1 - 2i$", color=INK, fontsize=10)
    ax.plot(0, 0, "o", color=INK, ms=5, zorder=5)
    ax.text(-0.45, 0.18, r"$x_0$", color=INK, fontsize=10)
    ax.annotate(r"real interval $(-\sqrt{5}, \sqrt{5})$",
                xy=(-1.9, -0.05), xytext=(-3.45, -2.8), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.set_xlabel("real part")
    ax.set_ylabel("imaginary part")
    save(fig, OUT / "ch22-radius-disk.svg")


def sharp_bound():
    """Partial sums of 1/(1 + x^2) = 1 - x^2 + x^4 - ... stop working at |x| = 1."""
    xx = np.linspace(-1.6, 1.6, 801)
    f = 1 / (1 + xx**2)
    S = lambda deg: sum((-1) ** k * xx ** (2 * k) for k in range(deg // 2 + 1))
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    for edge in (-1, 1):
        ax.axvline(edge, color=MUTED, lw=0.8, ls=":")
    ax.plot(xx, f, color=INK, lw=2.4, label=r"$1/(1 + x^2)$")
    ax.plot(xx, S(8), color=ACCENT, lw=1.4, ls="--", label=r"series, terms up to $x^8$")
    ax.plot(xx, S(18), color=SECOND, lw=1.4, ls=(0, (1.5, 1.5)), label=r"series, terms up to $x^{18}$")
    leg = ax.legend(loc="lower center", frameon=False, fontsize=9)
    for text in leg.get_texts():
        text.set_color(INK)
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.5, 2.0)
    ax.set_xticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5])
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    save(fig, OUT / "ch22-sharp-bound.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    radius_disk()
    sharp_bound()
