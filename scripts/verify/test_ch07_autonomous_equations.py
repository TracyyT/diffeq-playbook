"""Checks for Chapter 07: Autonomous Equations and Phase Lines.

Covers every worked example in notes/1-first-order/07-autonomous-equations.md
and every problem in practice/1-first-order/07-autonomous-equations.md.
Stability is classified by the sign of f just above and just below each
equilibrium, which is exactly the phase-line method.
"""

import math

import sympy as sp

from helpers import t

y = sp.symbols("y", real=True)
ex, ln, sin, cos = sp.exp, sp.log, sp.sin, sp.cos
R = sp.Rational
d = lambda f: sp.diff(f, t)


def classify(f, eq, eps=R(1, 1000)):
    """Phase-line classification of equilibrium eq of y' = f(y)."""
    above = sp.sign(f.subs(y, eq + eps))
    below = sp.sign(f.subs(y, eq - eps))
    if below > 0 and above < 0:
        return "asymptotically stable"
    if below < 0 and above > 0:
        return "unstable"
    return "semi-stable"


def equilibria(f):
    return sorted(set(sp.solve(f, y)))


def solves(f, sol):
    return sp.simplify(d(sol) - f.subs(y, sol)) == 0


# ---------------------------------------------------------------- examples


def test_example_7_1_and_7_2():
    f = y**2 - 2 * y - 3
    assert equilibria(f) == [-1, 3]
    assert classify(f, -1) == "asymptotically stable"
    assert classify(f, 3) == "unstable"
    fp = sp.diff(f, y)
    assert fp.subs(y, -1) == -4 and fp.subs(y, 3) == 4


def test_example_7_3_semistable():
    f = (y - 2) ** 2 * (y + 1)
    assert equilibria(f) == [-1, 2]
    assert classify(f, -1) == "unstable"
    assert classify(f, 2) == "semi-stable"
    assert sp.diff(f, y).subs(y, 2) == 0


def test_example_7_4_harvesting():
    f = y * (4 - y) - 3
    assert sp.expand(f + (y - 1) * (y - 3)) == 0
    assert classify(f, 1) == "unstable" and classify(f, 3) == "asymptotically stable"
    h = sp.symbols("h")
    disc = sp.discriminant(y * (4 - y) - h, y)
    assert sp.solve(sp.Eq(disc, 0), h) == [4]


def test_example_7_5_logistic():
    f = 2 * y * (1 - y / 5)
    sol = 5 / (1 + 4 * ex(-2 * t))
    assert solves(f, sol) and sol.subs(t, 0) == 1
    # inflection where f'(y) = 0, i.e. y = 5/2, reached at t = ln(4)/2 = ln 2
    assert sp.solve(sp.diff(f, y), y) == [R(5, 2)]
    tin = sp.solve(sp.Eq(sol, R(5, 2)), t)[0]
    assert sp.simplify(tin - ln(2)) == 0
    # y'' = f'(y) f(y)
    assert sp.simplify(sp.diff(sol, t, 2) - (sp.diff(f, y) * f).subs(y, sol)) == 0


# ---------------------------------------------------------------- practice


def test_A1_A2():
    f = y**3 - 4 * y
    assert equilibria(f) == [-2, 0, 2]
    fp = sp.diff(f, y)
    assert [fp.subs(y, e) for e in (-2, 0, 2)] == [8, -4, 8]
    assert classify(f, 0) == "asymptotically stable"
    assert classify(f, 2) == "unstable" and classify(f, -2) == "unstable"


def test_A3():
    f = sin(y)
    for k in range(-3, 4):
        e = k * sp.pi
        assert sp.diff(f, y).subs(y, e) == sp.Integer(-1) ** k
        expected = "unstable" if k % 2 == 0 else "asymptotically stable"
        assert classify(f, e) == expected


def test_A4():
    f = -(y - 1) ** 2
    assert classify(f, 1) == "semi-stable"


def test_B1():
    f = (1 - y**2) * (y - 3)
    assert equilibria(f) == [-1, 1, 3]
    assert classify(f, -1) == "asymptotically stable"
    assert classify(f, 1) == "unstable"
    assert classify(f, 3) == "asymptotically stable"


def test_B2():
    f = R(1, 2) * y * (1 - y / 200)
    sol = 200 / (1 + 3 * ex(-t / 2))
    assert solves(f, sol) and sol.subs(t, 0) == 50
    T = sp.solve(sp.Eq(sol, 150), t)[0]
    assert sp.simplify(T - 4 * ln(3)) == 0 and abs(float(T) - 4.394) < 1e-3


def test_B3():
    f = y * (4 - y)
    ypp = sp.factor(sp.diff(f, y) * f)
    for yv, sign in [(1, 1), (3, -1), (5, 1), (-1, -1)]:
        assert sp.sign(ypp.subs(y, yv)) == sign


def test_B4():
    h = sp.symbols("h", real=True)
    assert sp.solve(sp.Eq(sp.discriminant(y * (4 - y) - h, y), 0), h) == [4]
    f = y * (4 - y) - 4
    assert equilibria(f) == [2] and classify(f, 2) == "semi-stable"


def test_B5():
    f = ex(-y) - R(1, 2)
    assert equilibria(f) == [ln(2)]
    assert classify(f, ln(2)) == "asymptotically stable"


def test_C1():
    f = y**2 * (y - 3) * (y + 2)
    assert equilibria(f) == [-2, 0, 3]
    assert classify(f, -2) == "asymptotically stable"
    assert classify(f, 0) == "semi-stable"
    assert classify(f, 3) == "unstable"


def test_C2():
    f = R(4, 5) * y * (1 - y / 500) - y / 5
    g = R(3, 5) * y * (1 - y / 375)
    assert sp.expand(f - g) == 0
    assert classify(f, 375) == "asymptotically stable"


def test_C3():
    assert classify(y**3, 0) == "unstable"
    assert classify(-(y**3), 0) == "asymptotically stable"
    assert classify(y**2, 0) == "semi-stable"


def test_C4():
    f = y**2 - 2 * y
    sol = 6 / (3 - ex(2 * t))
    assert solves(f, sol) and sol.subs(t, 0) == 3
    assert sp.solve(3 - ex(2 * t), t) == [ln(3) / 2]
    assert abs(math.log(3) / 2 - 0.549) < 1e-3


def test_D1_linearization():
    # near an equilibrium, f(y* + e) = f'(y*) e + O(e^2)
    f = y**2 - 2 * y - 3
    e = sp.symbols("e")
    for ystar in (-1, 3):
        expansion = sp.expand(f.subs(y, ystar + e))
        assert expansion.coeff(e, 0) == 0
        assert expansion.coeff(e, 1) == sp.diff(f, y).subs(y, ystar)


def test_D3_bifurcation():
    c = sp.symbols("c", real=True)
    for cv, count in [(4, 2), (0, 1), (-4, 0)]:
        assert len([r for r in sp.solve(y**2 - cv, y) if r.is_real]) == count
    assert classify(y**2 - 4, -2) == "asymptotically stable"
    assert classify(y**2 - 4, 2) == "unstable"
