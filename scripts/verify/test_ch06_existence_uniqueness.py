"""Checks for Chapter 06: Existence and Uniqueness.

Covers every worked example in notes/1-first-order/06-existence-uniqueness.md
and every problem in practice/1-first-order/06-existence-uniqueness.md.
"""

import sys
from pathlib import Path

import numpy as np
import sympy as sp

from helpers import t

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "visualizations"))
from direction_field import rk4_curve  # noqa: E402

y, C = sp.symbols("y C", real=True)
ex, ln, sqrt, sin, cos, tan = sp.exp, sp.log, sp.sqrt, sp.sin, sp.cos, sp.tan
R = sp.Rational
d = lambda f: sp.diff(f, t)


def solves(rhs, sol):
    return sp.simplify(d(sol) - rhs.subs(y, sol)) == 0


def bad_points(expr):
    """Real t where expr is not continuous (zeros of denominators)."""
    return set(sp.solve(sp.denom(sp.together(expr)), t))


# ---------------------------------------------------------------- examples


def test_example_6_1_linear_interval():
    a = t**2 - 4
    p, g = ex(t) / a, ln(5 - t) / a
    assert bad_points(p) == {-2, 2} and bad_points(g) == {-2, 2}
    # log needs t < 5; so the pieces are (-oo,-2), (-2,2), (2,5)
    assert ln(5 - t).subs(t, 4.9).is_real and not ln(5 - t).subs(t, 6).is_real


def test_example_6_2_nonlinear_template():
    f = ln(t) + sqrt(y)
    fy = sp.diff(f, y)
    assert sp.simplify(fy - 1 / (2 * sqrt(y))) == 0
    # continuous at the initial point (1, 4) and on (0, oo) x (0, oo)
    assert f.subs({t: 1, y: 4}) == 2 and fy.subs({t: 1, y: 4}) == R(1, 4)


def test_example_6_3_interval_depends_on_y0():
    y0 = sp.symbols("y0", real=True)
    sol = y0 / (y0 + 1 - y0 * ex(t))
    assert sp.simplify(d(sol) - ex(t) * sol**2) == 0 and sp.simplify(sol.subs(t, 0) - y0) == 0
    # blow-up time t* = ln(1 + 1/y0)
    for v, tstar in [(1, ln(2)), (R(1, 2), ln(3)), (-2, ln(R(1, 2)))]:
        s = sol.subs(y0, v)
        assert sp.simplify(sp.denom(sp.together(s)).subs(t, tstar)) == 0
    # -1 < y0 < 0: denominator y0 + 1 - y0 e^t > 0 for all t
    # y0 = -1/2: denominator y0 + 1 - y0 e^t = (1 + e^t)/2, never zero
    assert sp.simplify((y0 + 1 - y0 * ex(t)).subs(y0, -R(1, 2)) - (1 + ex(t)) / 2) == 0
    assert sp.simplify(sol.subs(y0, -1) + ex(-t)) == 0


def test_example_6_4_nonuniqueness():
    f = 3 * y ** R(2, 3)
    assert solves(f, sp.Integer(0) + 0 * t)
    tp = sp.symbols("tp", positive=True)
    # with tp = t - c > 0, y = tp^3 solves y' = 3 y^{2/3}
    assert sp.simplify(sp.diff(tp**3, tp) - 3 * (tp**3) ** R(2, 3)) == 0
    assert sp.diff(f, y) == 2 * y ** R(-1, 3)


def test_crossing_contradiction_example():
    # two solutions of y' = 2 - y never meet
    a, b = 2 + ex(-t), 2 + 3 * ex(-t)
    assert sp.solve(sp.Eq(a, b), t) == []


# ---------------------------------------------------------------- practice


def test_A1():
    assert bad_points(1 / (t - 3)) == {3} and bad_points(sin(t) / (t - 3)) == {3}


def test_A2():
    assert bad_points(1 / (t + 2)) == {-2}
    assert sp.solve(9 - t**2, t) == [-3, 3]


def test_A4():
    f = t * y**2 + sin(y)
    assert sp.diff(f, y) == 2 * t * y + cos(y)


def test_B1():
    a = t**2 - 1
    assert bad_points(2 / a) == {-1, 1} and bad_points(sqrt(t) / a) == {-1, 1}


def test_B2():
    assert sp.solve(cos(t), t) == [sp.pi / 2, 3 * sp.pi / 2]


def test_B3():
    f = (y + t) / (y - t)
    fy = sp.simplify(sp.diff(f, y))
    assert sp.simplify(fy + 2 * t / (y - t) ** 2) == 0


def test_B4_blows_up():
    ts, ys = rk4_curve(lambda t, y: t**2 + y**2, 0.0, 0.0, 3.0, steps=6000)
    assert 1.9 < ts[-1] < 2.1  # blow-up near t = 2.003


def test_B5():
    tp = sp.symbols("tp", positive=True)
    assert sp.simplify(sp.diff(tp**2, tp) - 2 * sqrt(sp.Abs(tp**2))) == 0
    assert solves(2 * sqrt(sp.Abs(y)), sp.Integer(0) + 0 * t)


def test_C1():
    a = (t + 3) * (t - 2)
    assert sp.expand(a) == t**2 + t - 6
    p, g = ln(t + 5) / a, 1 / ((t - 1) * a)
    assert bad_points(p) == {-3, 2} and bad_points(g) == {-3, 1, 2}


def test_C2():
    y0 = sp.symbols("y0", real=True)
    sol = tan(t + sp.atan(y0))
    assert sp.simplify(d(sol) - (1 + sol**2)) == 0 and sp.simplify(sol.subs(t, 0) - y0) == 0


def test_C3():
    tp = sp.symbols("tp", positive=True)
    assert sp.simplify(t * d(t**2) - 2 * t**2) == 0  # y = t^2 solves on all of R
    # but uniqueness fails through t = 0: C t^2 for t < 0 also matches at 0
    for Cv in [-1, 0, 5]:
        assert sp.simplify(t * d(Cv * t**2) - 2 * Cv * t**2) == 0


def test_C4_trapped():
    f = lambda t, y: (y - 1) * (y - 4) * np.exp(t * y / 10)
    ts, ys = rk4_curve(f, 0.0, 2.0, 5.0, steps=2000)
    assert np.all((ys > 1) & (ys < 4))
    fs = (y - 1) * (y - 4) * ex(t * y / 10)
    assert solves(fs, sp.Integer(1) + 0 * t) and solves(fs, sp.Integer(4) + 0 * t)


def test_D1_abs():
    assert solves(sp.Abs(y), sp.Integer(0) + 0 * t)
    assert solves(sp.Abs(y), 3 * ex(t)) and solves(sp.Abs(y), -2 * ex(-t))


def test_D2():
    assert solves(y**2, 1 / (1 - t)) and solves(y, ex(t))


def test_D3_family():
    c = 2
    sol = sp.Piecewise((0, t < c), ((t - c) ** 3, True))
    for tv in [0.5, 1.9, 2.1, 3.7]:
        lhs = sp.diff((t - c) ** 3, t).subs(t, tv) if tv > c else 0
        rhs = 3 * abs(float(sol.subs(t, tv))) ** (2 / 3)
        assert abs(float(lhs) - rhs) < 1e-9
