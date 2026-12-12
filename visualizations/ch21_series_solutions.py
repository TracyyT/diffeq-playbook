"""Figures for Chapter 21: Series Solutions Near Ordinary Points.

Run from the repository root:

    python visualizations/ch21_series_solutions.py

Writes SVG files to assets/figures/. Output is deterministic.
"""

from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from style import ACCENT, INK, MUTED, SECOND, apply_style, save

OUT = Path(__file__).resolve().parent.parent / "assets" / "figures"


def coefficients(count):
    """y1 for y'' - 2xy = 0: a0 = 1, a1 = 0, a2 = 0, a_{n+2} = 2 a_{n-1} / ((n+2)(n+1))."""
    a = [Fraction(1), Fraction(0), Fraction(0)]
    for n in range(1, count - 2):
        a.append(2 * a[n - 1] / ((n + 2) * (n + 1)))
    return [float(c) for c in a]


def rk4(x_end, h=1e-3):
    """Numerical y1 from x = 0 to x_end (either direction)."""
    f = lambda s, Y: np.array([Y[1], 2 * s * Y[0]])
    steps = int(round(abs(x_end) / h))
    h = x_end / steps
    xs, ys = [0.0], [1.0]
    s, Y = 0.0, np.array([1.0, 0.0])
    for _ in range(steps):
        k1 = f(s, Y)
        k2 = f(s + h / 2, Y + h / 2 * k1)
        k3 = f(s + h / 2, Y + h / 2 * k2)
        k4 = f(s + h, Y + h * k3)
        Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        s += h
        xs.append(s)
        ys.append(Y[0])
    return np.array(xs), np.array(ys)


def partial_sums():
    xl, yl = rk4(-3.0)
    xr, yr = rk4(1.8)
    xx = np.concatenate([xl[::-1], xr[1:]])
    yy = np.concatenate([yl[::-1], yr[1:]])
    a = coefficients(40)
    S = lambda deg: sum(a[j] * xx**j for j in range(deg + 1))
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.plot(xx, yy, color=INK, lw=2.4, label="solution (numerical)")
    ax.plot(xx, S(6), color=ACCENT, lw=1.4, ls="--", label=r"series, terms up to $x^6$")
    ax.plot(xx, S(12), color=SECOND, lw=1.4, ls=(0, (1.5, 1.5)), label=r"series, terms up to $x^{12}$")
    leg = ax.legend(loc="lower right", frameon=False, fontsize=9)
    for text in leg.get_texts():
        text.set_color(INK)
    ax.set_xlim(-3, 1.8)
    ax.set_ylim(-3, 3.5)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    save(fig, OUT / "ch21-partial-sums.svg")


if __name__ == "__main__":
    apply_style()
    OUT.mkdir(parents=True, exist_ok=True)
    partial_sums()
