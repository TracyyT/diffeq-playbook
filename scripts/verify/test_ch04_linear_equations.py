"""Checks for Chapter 04: Linear Equations and Integrating Factors.

Covers every worked example in notes/1-first-order/04-linear-equations.md and
every problem in practice/1-first-order/04-linear-equations.md.
"""

import mpmath
import sympy as sp

from helpers import t

y, C = sp.symbols("y C", real=True)
ex, ln, sin, cos, tan, sqrt = sp.exp, sp.log, sp.sin, sp.cos, sp.tan, sp.sqrt
R = sp.Rational
d = lambda f: sp.diff(f, t)


def solves_linear(p, g, sol):
    """sol solves y' + p y = g."""
    return sp.simplify(d(sol) + p * sol - g) == 0


def mu(p):
    return sp.simplify(ex(sp.integrate(p, t)))


# ---------------------------------------------------------------- examples


def test_example_4_1_constant_p():
    assert mu(3) == ex(3 * t)
    assert sp.simplify(sp.integrate(6 * t * ex(3 * t), t) - (2 * t * ex(3 * t) - R(2, 3) * ex(3 * t))) == 0
    sol = 2 * t - R(2, 3) + R(5, 3) * ex(-3 * t)
    assert solves_linear(3, 6 * t, sol) and sol.subs(t, 0) == 1


def test_example_4_2_standard_form():
    tp = sp.symbols("tp", positive=True)
    assert sp.simplify(ex(sp.integrate(-1 / tp, tp)) - 1 / tp) == 0
    sol = t * sin(t) + 2 * t
    assert sp.simplify(t * d(sol) - sol - t**2 * cos(t)) == 0
    assert sp.simplify(sol.subs(t, sp.pi) - 2 * sp.pi) == 0


def test_example_4_3_spot_the_product():
    sol = (2 * t**2 + C) / (1 + t**2)
    assert sp.simplify((1 + t**2) * d(sol) + 2 * t * sol - 4 * t) == 0
    assert mu(2 * t / (1 + t**2)) == 1 + t**2


def test_example_4_4_nonelementary():
    # y = e^{t^2} (int_0^t e^{-s^2} ds + 3) solves y' - 2t y = 1, y(0) = 3
    s = sp.symbols("s")
    sol = ex(t**2) * (sp.Integral(ex(-(s**2)), (s, 0, t)) + 3)
    assert sp.simplify(d(sol).doit() - 2 * t * sol.doit() - 1) == 0
    assert sol.subs(t, 0).doit() == 3
    # value used in the text: y(1) = e (sqrt(pi)/2 erf(1) + 3)
    val = float(sp.N(sol.subs(t, 1).doit()))
    assert abs(val - float(sp.E * (mpmath.sqrt(mpmath.pi) / 2 * mpmath.erf(1) + 3))) < 1e-10
    assert abs(val - 10.18) < 0.01


def test_example_4_5_periodic_forcing():
    I = sp.integrate(ex(t) * sin(t), t)
    assert sp.simplify(I - ex(t) * (sin(t) - cos(t)) / 2) == 0
    sol = (sin(t) - cos(t)) / 2 + C * ex(-t)
    assert solves_linear(1, sin(t), sol)


# ---------------------------------------------------------------- practice


def test_A1():
    # t^2 y' + t y = e^t  ->  y' + (1/t) y = e^t / t^2
    Y = sp.Function("Y")(t)
    original = t**2 * sp.diff(Y, t) + t * Y - ex(t)
    standard = sp.diff(Y, t) + (1 / t) * Y - ex(t) / t**2
    assert sp.simplify(original / t**2 - standard) == 0


def test_A2():
    tp = sp.symbols("tp", positive=True)
    assert sp.simplify(ex(sp.integrate(2 / tp, tp)) - tp**2) == 0


def test_A3():
    m = ex(-ln(cos(t)))  # on an interval where cos t > 0
    assert sp.simplify(m - 1 / cos(t)) == 0
    assert sp.simplify(d(1 / cos(t)) - tan(t) / cos(t)) == 0


def test_A4():
    assert solves_linear(4, 8, 2 + C * ex(-4 * t))


def test_A5():
    assert solves_linear(-1, ex(2 * t), ex(2 * t) + C * ex(t))


def test_B1():
    sol = (t**2 / 2 + 1) * ex(-2 * t)
    assert solves_linear(2, t * ex(-2 * t), sol) and sol.subs(t, 0) == 1


def test_B2():
    sol = R(3, 5) * t + R(2, 5) * t ** (-4)
    assert sp.simplify(t * d(sol) + 4 * sol - 3 * t) == 0 and sol.subs(t, 1) == 1


def test_B3():
    sol = sin(t)
    assert sp.simplify(d(sol) + sol * cos(t) / sin(t) - 2 * cos(t)) == 0
    assert sol.subs(t, sp.pi / 2) == 1
    assert sp.simplify((R(1, 2) - cos(2 * t) / 2) / sin(t) - sin(t)) == 0


def test_B4():
    sol = 2 * ex(3 * t) - 2
    assert solves_linear(-3, 6, sol) and sol.subs(t, 0) == 0


def test_B5():
    assert solves_linear(2 * t, 2 * t, 1 + C * ex(-(t**2)))


def test_C1():
    sol = (t**2 - 6) / (2 * (t - 3))
    assert sp.simplify((t - 3) * d(sol) + sol - t) == 0 and sol.subs(t, 0) == 1


def test_C2():
    I = sp.integrate(ex(t) * cos(2 * t), t)
    assert sp.simplify(I - ex(t) * (cos(2 * t) + 2 * sin(2 * t)) / 5) == 0
    sol = (cos(2 * t) + 2 * sin(2 * t)) / 5 - ex(-t) / 5
    assert solves_linear(1, cos(2 * t), sol) and sol.subs(t, 0) == 0
    assert sp.sqrt(R(1, 25) + R(4, 25)) == 1 / sqrt(5)


def test_C3():
    sol = (t**2 + 1) * ex(t**2)
    assert solves_linear(-2 * t, 2 * t * ex(t**2), sol) and sol.subs(t, 0) == 1


def test_C4():
    wrong_mu = ex(2 * t)
    # multiplying t y' + 2 y = 1 by e^{2t} does NOT make the left side (e^{2t} y)'
    Y = sp.Function("Y")(t)
    lhs = wrong_mu * (t * sp.diff(Y, t) + 2 * Y)
    assert sp.simplify(lhs - sp.diff(wrong_mu * Y, t)) != 0
    sol = R(1, 2) + C / t**2
    assert sp.simplify(t * d(sol) + 2 * sol - 1) == 0


def test_C5():
    sol = 2 * t - 2 + C * ex(-t / 2)
    assert solves_linear(R(1, 2), 1 + t, sol)


def test_D1():
    P = sp.Function("P")(t)
    g = sp.Function("g")(t)
    m = ex(P)
    # if P' = p, then (m y)' = m (y' + p y)
    Y = sp.Function("Y")(t)
    assert sp.simplify(sp.diff(m * Y, t) - m * (sp.diff(Y, t) + sp.diff(P, t) * Y)) == 0


def test_D2():
    s = sp.symbols("s")
    sol = ex(-(t**2)) * sp.Integral(ex(s**2), (s, 0, t))
    assert sp.simplify(d(sol).doit() + 2 * t * sol.doit() - 1) == 0
    assert sol.subs(t, 0).doit() == 0
    assert d(sol).doit().subs(t, 0) == 1


def test_D3():
    sol = 1 / (1 + C * ex(t))
    assert sp.simplify(d(sol) + sol - sol**2) == 0
    v = 1 + C * ex(t)
    assert sp.simplify(d(v) - v + 1) == 0
