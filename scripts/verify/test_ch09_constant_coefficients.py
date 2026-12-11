"""Checks for Chapter 09: Homogeneous Equations with Constant Coefficients.

Covers every worked example in notes/2-second-order/09-constant-coefficients.md
and every problem in practice/2-second-order/09-constant-coefficients.md.
"""

import math

import sympy as sp

from helpers import assert_ivp_solution, t

r = sp.symbols("r")
c1, c2, c3 = sp.symbols("c1 c2 c3")
ex, sin, cos, sqrt = sp.exp, sp.sin, sp.cos, sp.sqrt
R = sp.Rational


def roots(a, b, c):
    return sorted(sp.solve(a * r**2 + b * r + c, r), key=sp.default_sort_key)


def solves(coeffs, y):
    order = len(coeffs) - 1
    expr = sum(k * sp.diff(y, t, order - i) for i, k in enumerate(coeffs))
    return sp.simplify(expr) == 0


def ivp(coeffs, y, y0, dy0):
    assert_ivp_solution(coeffs, 0, y, y0, dy0, [])


# ---------------------------------------------------------------- examples


def test_example_9_1_distinct():
    assert roots(1, -1, -6) == sorted([-2, 3], key=sp.default_sort_key)
    ivp([1, -1, -6], ex(3 * t) + 2 * ex(-2 * t), 3, -1)


def test_example_9_2_irrational():
    assert set(roots(1, 4, 1)) == {-2 + sqrt(3), -2 - sqrt(3)}
    y = c1 * ex((-2 + sqrt(3)) * t) + c2 * ex((-2 - sqrt(3)) * t)
    assert solves([1, 4, 1], y)


def test_example_9_3_complex():
    assert set(roots(1, 2, 10)) == {-1 + 3 * sp.I, -1 - 3 * sp.I}
    ivp([1, 2, 10], ex(-t) * (cos(3 * t) + sin(3 * t)), 1, 2)


def test_example_9_4_pure_imaginary():
    assert set(roots(4, 0, 25)) == {R(5, 2) * sp.I, -R(5, 2) * sp.I}
    assert solves([4, 0, 25], c1 * cos(R(5, 2) * t) + c2 * sin(R(5, 2) * t))


def test_example_9_5_repeated():
    assert set(roots(1, 6, 9)) == {-3}  # a double root
    ivp([1, 6, 9], (2 + 5 * t) * ex(-3 * t), 2, -1)


def test_example_9_6_three_cases():
    ivp([1, 5, 4], R(4, 3) * ex(-t) - R(1, 3) * ex(-4 * t), 1, 0)
    ivp([1, 4, 4], (1 + 2 * t) * ex(-2 * t), 1, 0)
    ivp([1, 2, 4], ex(-t) * (cos(sqrt(3) * t) + sin(sqrt(3) * t) / sqrt(3)), 1, 0)


def test_superposition():
    y = c1 * ex(3 * t) + c2 * ex(-2 * t)
    assert solves([1, -1, -6], y)


def test_te_rt_general():
    a, b = sp.symbols("a b", nonzero=True)
    rr = -b / (2 * a)
    c = b**2 / (4 * a)  # makes b^2 - 4ac = 0
    y = t * ex(rr * t)
    assert sp.simplify(a * sp.diff(y, t, 2) + b * sp.diff(y, t) + c * y) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    assert set(roots(2, -5, 3)) == {1, R(3, 2)}


def test_A2_A3_A4():
    assert solves([1, 0, -9], c1 * ex(3 * t) + c2 * ex(-3 * t))
    assert solves([1, 0, 16], c1 * cos(4 * t) + c2 * sin(4 * t))
    assert solves([1, -8, 16], (c1 + c2 * t) * ex(4 * t))


def test_A5():
    assert sp.expand((r - (2 + 5 * sp.I)) * (r - (2 - 5 * sp.I))) == r**2 - 4 * r + 29
    assert solves([1, -4, 29], ex(2 * t) * (c1 * cos(5 * t) + c2 * sin(5 * t)))


def test_B1():
    ivp([1, 1, -2], ex(t) - ex(-2 * t), 0, 3)


def test_B2():
    ivp([1, -4, 13], ex(2 * t) * (cos(3 * t) - R(2, 3) * sin(3 * t)), 1, 0)


def test_B3():
    assert set(roots(9, -12, 4)) == {R(2, 3)}
    ivp([9, -12, 4], (3 - t) * ex(2 * t / 3), 3, 1)


def test_B4():
    assert set(roots(1, 2, -1)) == {-1 + sqrt(2), -1 - sqrt(2)}


def test_B5():
    y = ex(t - 1) - ex(-(t - 1))
    assert solves([1, 0, -1], y) and y.subs(t, 1) == 0 and sp.diff(y, t).subs(t, 1) == 2
    assert sp.simplify(y - (2 * sp.sinh(t - 1)).rewrite(sp.exp)) == 0


def test_C1():
    y = ex(-2 * t) * (cos(t) + 2 * sin(t))
    ivp([1, 4, 5], y, 1, 0)
    t1 = math.pi - math.atan(0.5)
    assert abs(float(y.subs(t, t1))) < 1e-12 and abs(t1 - 2.678) < 1e-3
    # no earlier positive zero: cos t + 2 sin t > 0 on (0, t1)
    assert all(math.cos(v) + 2 * math.sin(v) > 0 for v in [0.01, 1.0, 2.0, 2.6])


def test_C2():
    b = sp.symbols("b", real=True)
    assert sp.solve(b**2 - 36, b) == [-6, 6]


def test_C3():
    assert not solves([1, -2, 5], c1 * ex(t) * cos(t) + c2 * ex(2 * t) * sin(t))
    assert solves([1, -2, 5], ex(t) * (c1 * cos(2 * t) + c2 * sin(2 * t)))


def test_C4():
    y = (1 + 3 * t) * ex(-t)
    ivp([1, 2, 1], y, 1, 2)
    assert sp.solve(sp.diff(y, t), t) == [R(2, 3)]
    assert sp.simplify(y.subs(t, R(2, 3)) - 3 * ex(-R(2, 3))) == 0
    assert sp.solve(y, t) == [-R(1, 3)]


def test_C5():
    assert set(sp.solve(r**3 - r, r)) == {-1, 0, 1}
    assert solves([1, 0, -1, 0], c1 + c2 * ex(t) + c3 * ex(-t))


def test_D2():
    lam, mu = sp.symbols("lam mu", real=True)
    a, b, c = 1, -2 * lam, lam**2 + mu**2  # roots lam +- i mu
    for y in (ex(lam * t) * cos(mu * t), ex(lam * t) * sin(mu * t)):
        assert sp.simplify(a * sp.diff(y, t, 2) + b * sp.diff(y, t) + c * y) == 0


def test_D3_bvp():
    for k in (1, -2, 7):
        y = k * sin(2 * t)
        assert solves([1, 0, 4], y) and y.subs(t, 0) == 0 and y.subs(t, sp.pi) == 0
    # y(0) = 0 forces c1 = 0; then y(pi/2) = c2 sin(pi) = 0, never 1
    assert sin(2 * sp.pi / 2) == 0
