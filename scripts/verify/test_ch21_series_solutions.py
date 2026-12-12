"""Checks for Chapter 21: Series Solutions Near Ordinary Points.

Covers every worked example in notes/4-power-series/21-series-solutions.md
and every problem in practice/4-power-series/21-series-solutions.md.

Strategy: for each equation P y'' + Q y' + R y = 0 (P, Q, R polynomials in t),
(1) check the claimed recurrence against the coefficients of L[sum a_n t^n]
for a generic truncated series, and (2) check claimed closed forms and
first terms against SymPy series expansions.
"""

import sympy as sp

x = sp.symbols("x", real=True)
t = sp.symbols("t", real=True)  # t = x - x0 for shifted centers
Q_ = sp.Rational
M = 14  # coefficients compared


def generic(var, size):
    a = sp.symbols(f"a0:{size}")
    return a, sum(a[j] * var**j for j in range(size))


def coeff_of_L(P, Q, R, var, size=M + 6):
    a, y = generic(var, size)
    L = sp.expand(P * sp.diff(y, var, 2) + Q * sp.diff(y, var) + R * y)
    return a, [L.coeff(var, m) for m in range(size - 4)]


def run(recur, a0, a1, upto=M):
    """recur(a, n) -> a_{n+2} given the list a (indices < n + 2)."""
    a = [sp.Integer(a0), sp.Integer(a1)]
    for n in range(upto - 2):
        a.append(sp.nsimplify(recur(a, n)))
    return a


def taylor(f, var, upto=M):
    s = sp.series(f, var, 0, upto).removeO()
    return [s.coeff(var, j) for j in range(upto)]


def solves(P, Q, R, y, var):
    return sp.simplify(P * sp.diff(y, var, 2) + Q * sp.diff(y, var) + R * y) == 0


def check_recurrence(P, Q, R, var, rule):
    """rule(a, n) returns the expression that must equal the x^n coefficient."""
    a, cs = coeff_of_L(P, Q, R, var)
    for n, c in enumerate(cs):
        assert sp.expand(c - rule(a, n)) == 0, n


# ---------------------------------------------------------------- examples


def test_example_21_1_even_odd():
    check_recurrence(1, x, 1, x, lambda a, n: (n + 2) * (n + 1) * a[n + 2] + (n + 1) * a[n])
    rec = lambda a, n: -a[n] / (n + 2)
    assert run(rec, 1, 0) == taylor(sp.exp(-(x**2) / 2), x)
    odd = run(rec, 0, 1)
    assert odd[:8] == [0, 1, 0, -Q_(1, 3), 0, Q_(1, 15), 0, -Q_(1, 105)]
    assert solves(1, x, 1, sp.exp(-(x**2) / 2), x)


def test_example_21_2_three_step():
    def rule(a, n):
        if n == 0:
            return 2 * a[2]
        return (n + 2) * (n + 1) * a[n + 2] - 2 * a[n - 1]
    check_recurrence(1, 0, -2 * x, x, rule)
    rec = lambda a, n: 0 if n == 0 else 2 * a[n - 1] / ((n + 2) * (n + 1))
    y1, y2 = run(rec, 1, 0), run(rec, 0, 1)
    assert y1[:10] == [1, 0, 0, Q_(1, 3), 0, 0, Q_(1, 45), 0, 0, Q_(1, 1620)]
    assert y2[:9] == [0, 1, 0, 0, Q_(1, 6), 0, 0, Q_(1, 126), 0]


def test_example_21_3_terminating():
    check_recurrence(1, -2 * x, 6, x,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] - 2 * (n - 3) * a[n])
    rec = lambda a, n: 2 * (n - 3) * a[n] / ((n + 2) * (n + 1))
    odd = run(rec, 0, 1)
    assert odd[:4] == [0, 1, 0, -Q_(2, 3)] and all(c == 0 for c in odd[4:])
    assert solves(1, -2 * x, 6, x - Q_(2, 3) * x**3, x)
    even = run(rec, 1, 0)
    assert even[:8] == [1, 0, -3, 0, Q_(1, 2), 0, Q_(1, 30), 0]


def test_example_21_4_closed_forms():
    check_recurrence(1 + x**2, 0, -2, x,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] + (n - 2) * (n + 1) * a[n])
    rec = lambda a, n: -(n - 2) * a[n] / (n + 2)
    assert run(rec, 1, 0) == taylor(1 + x**2, x)
    y2 = (x + (1 + x**2) * sp.atan(x)) / 2
    assert solves(1 + x**2, 0, -2, y2, x)
    assert run(rec, 0, 1) == taylor(y2, x)
    assert run(rec, 0, 1)[:8] == [0, 1, 0, Q_(1, 3), 0, -Q_(1, 15), 0, Q_(1, 35)]


def test_example_21_5_shifted_center():
    # x y'' + y = 0 about x0 = 1, with x = 1 + t
    check_recurrence(1 + t, 0, 1, t,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] + (n + 1) * n * a[n + 1] + a[n])
    rec = lambda a, n: -((n + 1) * n * a[n + 1] + a[n]) / ((n + 2) * (n + 1))
    assert run(rec, 1, 0)[:5] == [1, 0, -Q_(1, 2), Q_(1, 6), -Q_(1, 24)]
    assert run(rec, 0, 1)[:5] == [0, 1, 0, -Q_(1, 6), Q_(1, 12)]


def test_figure_partial_sums():
    # the degree-12 partial sum of y1 for y'' - 2xy = 0 matches a numerical solution
    import numpy as np
    rec = lambda a, n: 0 if n == 0 else 2 * a[n - 1] / ((n + 2) * (n + 1))
    a = [float(c) for c in run(rec, 1, 0, 40)]
    def f(s, Y):
        return np.array([Y[1], 2 * s * Y[0]])
    h, s, Y = 1e-3, 0.0, np.array([1.0, 0.0])
    while s < 1.5 - 1e-12:
        k1 = f(s, Y); k2 = f(s + h / 2, Y + h / 2 * k1); k3 = f(s + h / 2, Y + h / 2 * k2); k4 = f(s + h, Y + h * k3)
        Y = Y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); s += h
    assert abs(Y[0] - sum(c * 1.5**j for j, c in enumerate(a))) < 1e-8


# ---------------------------------------------------------------- practice


def test_A2():
    rec = lambda a, n: a[n] / ((n + 2) * (n + 1))
    assert run(rec, 1, 0) == taylor(sp.cosh(x), x)
    assert run(rec, 0, 1) == taylor(sp.sinh(x), x)


def test_A3():
    check_recurrence(1, 0, 4, x, lambda a, n: (n + 2) * (n + 1) * a[n + 2] + 4 * a[n])
    rec = lambda a, n: -4 * a[n] / ((n + 2) * (n + 1))
    assert run(rec, 1, 0) == taylor(sp.cos(2 * x), x)
    assert run(rec, 0, 1) == taylor(sp.sin(2 * x) / 2, x)


def test_A4():
    assert sp.expand(1 + 2 * t + t**2 - (1 + t) ** 2) == 0


def test_B1():
    check_recurrence(1, -x, -1, x, lambda a, n: (n + 2) * (n + 1) * a[n + 2] - (n + 1) * a[n])
    rec = lambda a, n: a[n] / (n + 2)
    assert run(rec, 1, 0) == taylor(sp.exp(x**2 / 2), x)
    assert run(rec, 0, 1)[:8] == [0, 1, 0, Q_(1, 3), 0, Q_(1, 15), 0, Q_(1, 105)]


def test_B2():
    def rule(a, n):
        if n < 2:
            return (n + 2) * (n + 1) * a[n + 2]
        return (n + 2) * (n + 1) * a[n + 2] + a[n - 2]
    check_recurrence(1, 0, x**2, x, rule)
    rec = lambda a, n: 0 if n < 2 else -a[n - 2] / ((n + 2) * (n + 1))
    assert run(rec, 1, 0)[:10] == [1, 0, 0, 0, -Q_(1, 12), 0, 0, 0, Q_(1, 672), 0]
    assert run(rec, 0, 1)[:10] == [0, 1, 0, 0, 0, -Q_(1, 20), 0, 0, 0, Q_(1, 1440)]


def test_B3():
    check_recurrence(1 - x**2, -2 * x, 6, x,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] - (n + 3) * (n - 2) * a[n])
    rec = lambda a, n: (n + 3) * (n - 2) * a[n] / ((n + 2) * (n + 1))
    even = run(rec, 1, 0)
    assert even[:3] == [1, 0, -3] and all(c == 0 for c in even[3:])
    assert solves(1 - x**2, -2 * x, 6, 1 - 3 * x**2, x)
    assert run(rec, 0, 1)[:6] == [0, 1, 0, -Q_(2, 3), 0, -Q_(1, 5)]


def test_B4():
    # y'' - (x - 1) y = 0 about x0 = 1: y'' - t y = 0
    def rule(a, n):
        if n == 0:
            return 2 * a[2]
        return (n + 2) * (n + 1) * a[n + 2] - a[n - 1]
    check_recurrence(1, 0, -t, t, rule)
    rec = lambda a, n: 0 if n == 0 else a[n - 1] / ((n + 2) * (n + 1))
    assert run(rec, 1, 0)[:8] == [1, 0, 0, Q_(1, 6), 0, 0, Q_(1, 180), 0]
    assert run(rec, 0, 1)[:8] == [0, 1, 0, 0, Q_(1, 12), 0, 0, Q_(1, 504)]


def test_B5():
    check_recurrence(1, 2 * x, 2, x, lambda a, n: (n + 2) * (n + 1) * a[n + 2] + 2 * (n + 1) * a[n])
    rec = lambda a, n: -2 * a[n] / (n + 2)
    assert run(rec, 1, 0) == taylor(sp.exp(-(x**2)), x)
    assert solves(1, 2 * x, 2, sp.exp(-(x**2)), x)


def test_C1():
    check_recurrence(1 - x, x, -1, x,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] - (n + 1) * n * a[n + 1] + (n - 1) * a[n])
    rec = lambda a, n: ((n + 1) * n * a[n + 1] - (n - 1) * a[n]) / ((n + 2) * (n + 1))
    assert run(rec, 1, 1) == taylor(sp.exp(x), x)
    lin = run(rec, 0, 1)
    assert lin[:2] == [0, 1] and all(c == 0 for c in lin[2:])
    assert run(rec, 1, 0) == taylor(sp.exp(x) - x, x)
    for y in (x, sp.exp(x)):
        assert solves(1 - x, x, -1, y, x)


def test_C2_spot_error():
    # correct: a2 = a3 = 0 for y'' + x^2 y = 0; the student's a2 = -a0/2 is wrong
    a, cs = coeff_of_L(1, 0, x**2, x)
    assert cs[0] == 2 * a[2] and cs[1] == 6 * a[3]


def test_C3():
    # y'' + x y = 0 about x0 = 1: y'' + (1 + t) y = 0
    def rule(a, n):
        if n == 0:
            return 2 * a[2] + a[0]
        return (n + 2) * (n + 1) * a[n + 2] + a[n] + a[n - 1]
    check_recurrence(1, 0, 1 + t, t, rule)
    rec = lambda a, n: -(a[n] + (a[n - 1] if n >= 1 else 0)) / ((n + 2) * (n + 1))
    assert run(rec, 1, 0)[:5] == [1, 0, -Q_(1, 2), -Q_(1, 6), Q_(1, 24)]


def test_C4():
    check_recurrence(1, -2, 1, x,
                     lambda a, n: (n + 2) * (n + 1) * a[n + 2] - 2 * (n + 1) * a[n + 1] + a[n])
    rec = lambda a, n: (2 * (n + 1) * a[n + 1] - a[n]) / ((n + 2) * (n + 1))
    assert run(rec, 1, 1) == taylor(sp.exp(x), x)
    assert run(rec, 0, 1) == taylor(x * sp.exp(x), x)


def test_D2_hermite_termination():
    lam = 4
    rec = lambda a, n: 2 * (n - lam) * a[n] / ((n + 2) * (n + 1))
    even = run(rec, 1, 0)
    assert all(c == 0 for c in even[lam + 1:])
    poly = sum(c * x**j for j, c in enumerate(even))
    assert solves(1, -2 * x, 2 * lam, poly, x)
    assert sp.expand(poly - (1 - 4 * x**2 + Q_(4, 3) * x**4)) == 0


def test_D3_ratio():
    n = sp.symbols("n", positive=True)
    assert sp.limit(2 / ((n + 2) * (n + 1)), n, sp.oo) == 0
