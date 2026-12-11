"""Checks for Chapter 03: Separable Equations.

Covers every worked example in notes/1-first-order/03-separable-equations.md
and every problem in practice/1-first-order/03-separable-equations.md.
"""

import sympy as sp

from helpers import t

y, C = sp.symbols("y C", real=True)
ex, ln, sqrt, sin, cos, tan = sp.exp, sp.log, sp.sqrt, sp.sin, sp.cos, sp.tan
R = sp.Rational
d = lambda f: sp.diff(f, t)


def solves(rhs, sol):
    return sp.simplify(d(sol) - rhs.subs(y, sol)) == 0


def implicit_solves(F, rhs):
    """F(t, y) = const defines solutions of y' = rhs: dF/dt + dF/dy * rhs = 0."""
    return sp.simplify(sp.diff(F, t) + sp.diff(F, y) * rhs) == 0


# ---------------------------------------------------------------- examples


def test_example_3_1():
    rhs = 3 * t**2 * (y + 1)
    assert solves(rhs, -1 + C * ex(t**3))
    sol = -1 + 3 * ex(t**3)
    assert solves(rhs, sol) and sol.subs(t, 0) == 2


def test_example_3_2_sign_and_interval():
    rhs = (1 - t) / (y + 2)
    F = (y + 2) ** 2 / 2 - t + t**2 / 2
    assert implicit_solves(F, rhs)
    sol = -2 - sqrt(4 + 2 * t - t**2)
    assert solves(rhs, sol) and sol.subs(t, 0) == -4
    roots = sp.solve(4 + 2 * t - t**2, t)
    assert set(roots) == {1 - sqrt(5), 1 + sqrt(5)}
    # the implicit curve is the circle (t-1)^2 + (y+2)^2 = 5
    assert sp.expand((t - 1) ** 2 + (sol + 2) ** 2 - 5) == 0


def test_example_3_3_implicit_and_max():
    rhs = (4 - 2 * t) / (3 * y**2 + 1)
    F = y**3 + y - 4 * t + t**2
    assert implicit_solves(F, rhs)
    assert F.subs({t: 0, y: 1}) == 2  # so the solution is F = 2
    ymax = sp.nsolve(y**3 + y - 6, y, 1.6)
    assert abs(float(ymax) - 1.634) < 1e-3
    assert sp.discriminant(y**3 + y - 6, y) < 0  # negative discriminant: exactly one real root


def test_example_3_4_partial_fractions():
    rhs = y**2 - 4
    assert set(sp.solve(rhs, y)) == {-2, 2}
    assert sp.simplify(sp.apart(1 / (y**2 - 4), y) - R(1, 4) * (1 / (y - 2) - 1 / (y + 2))) == 0
    sol = 2 * (1 - ex(4 * t)) / (1 + ex(4 * t))
    assert solves(rhs, sol) and sol.subs(t, 0) == 0
    assert sp.simplify(sol + (2 * sp.tanh(2 * t)).rewrite(sp.exp)) == 0


def test_example_3_5_long_division():
    rhs = ex(t) * (y + 1) / y**2
    assert sp.simplify(sp.apart(y**2 / (y + 1), y) - (y - 1 + 1 / (y + 1))) == 0
    F = y**2 / 2 - y + ln(y + 1) - ex(t)  # for y > -1
    assert implicit_solves(F, rhs)
    assert solves(rhs, sp.Integer(-1) + 0 * t)


# ---------------------------------------------------------------- practice


def test_A1_separable():
    # f(t, y) is separable iff f * d2f/dtdy == df/dt * df/dy (for nonzero f)
    def separable(f):
        return sp.simplify(f * sp.diff(f, t, y) - sp.diff(f, t) * sp.diff(f, y)) == 0

    assert not separable(t + y)
    assert separable(t * ex(y))
    assert separable(t**2 * y + y)
    assert not separable(sin(t * y))
    assert separable(ex(t + y))
    assert separable(t + t * y)


def test_A2():
    assert solves(y * cos(t), C * ex(sin(t)))


def test_A3():
    assert solves(ex(t - y), ln(ex(t) + C))


def test_A4():
    assert set(sp.solve(y**2 - 9, y)) == {-3, 3}


def test_B1():
    sol = tan(t**2 + sp.pi / 4)
    assert solves(2 * t * (1 + y**2), sol) and sp.simplify(sol.subs(t, 0) - 1) == 0
    assert sp.solve(sp.Eq(t**2 + sp.pi / 4, sp.pi / 2), t) == [-sqrt(sp.pi) / 2, sqrt(sp.pi) / 2]


def test_B2():
    sol = -sqrt(t**3 + t + 2)
    assert solves((3 * t**2 + 1) / (2 * y), sol) and sol.subs(t, 1) == -2
    assert sp.factor(t**3 + t + 2) == (t + 1) * (t**2 - t + 2)
    assert sp.discriminant(t**2 - t + 2, t) < 0


def test_B3():
    sol = 1 / (1 + ex(-t))
    assert solves(y * (1 - y), sol) and sol.subs(t, 0) == R(1, 2)


def test_B4():
    tp = sp.symbols("tp", positive=True)
    sol = sqrt(2 * tp + 2 * ln(tp) + 2)
    rhs = (tp + 1) / (tp * y)
    assert sp.simplify(sp.diff(sol, tp) - rhs.subs(y, sol)) == 0 and sol.subs(tp, 1) == 2
    root = sp.nsolve(tp + ln(tp) + 1, tp, 0.3)
    assert abs(float(root) - 0.2785) < 1e-4


def test_B5():
    rhs = 2 * t / (ex(y) + 1)
    F = ex(y) + y - t**2
    assert implicit_solves(F, rhs) and F.subs({t: 0, y: 0}) == 1


def test_C1():
    sol = 2 * ex(t - t**2)
    assert solves((1 - 2 * t) * y, sol) and sol.subs(t, 0) == 2
    assert sp.solve(d(sol), t) == [R(1, 2)]
    assert sp.simplify(sol.subs(t, R(1, 2)) - 2 * ex(R(1, 4))) == 0


def test_C2():
    rhs = (y - 1) ** 2 * cos(t)
    sol = 1 - 1 / (1 + sin(t))
    assert solves(rhs, sol) and sol.subs(t, 0) == 0
    assert solves(rhs, sp.Integer(1) + 0 * t)
    assert sp.solve(1 + sin(t), t) == [-sp.pi / 2, 3 * sp.pi / 2]


def test_C3():
    assert solves(y**2, sp.Integer(0) + 0 * t)


def test_C4():
    rhs = (y - 1) * (y - 3)
    sol = (3 + ex(2 * t)) / (1 + ex(2 * t))
    assert solves(rhs, sol) and sol.subs(t, 0) == 2
    assert sp.limit(sol, t, sp.oo) == 1 and sp.limit(sol, t, -sp.oo) == 3
    assert sp.simplify(sp.apart(1 / ((y - 1) * (y - 3)), y)
                       - R(1, 2) * (1 / (y - 3) - 1 / (y - 1))) == 0


def test_D1():
    g = (y - 5) * (y + 1)
    for y0 in [5, -1]:
        assert solves(sp.sin(t) * g, sp.Integer(y0) + 0 * t)


def test_D2():
    sol = tan(t) - t
    assert solves((t + y) ** 2, sol) and sol.subs(t, 0) == 0
    v = sp.Function("v")
    # v = t + y turns the ODE into v' = 1 + v^2
    assert sp.simplify(d(t + sol) - (1 + (t + sol) ** 2)) == 0


def test_D3():
    y0 = sp.symbols("y0", positive=True)
    sol = y0 / sqrt(1 - 2 * y0**2 * t)
    assert solves(y**3, sol) and sol.subs(t, 0) == y0
    assert sp.solve(1 - 2 * y0**2 * t, t) == [1 / (2 * y0**2)]
