"""Checks for Chapter 11: Reduction of Order.

Covers every worked example in notes/2-second-order/11-reduction-of-order.md
and every problem in practice/2-second-order/11-reduction-of-order.md.
"""

import sympy as sp

from helpers import t as t_real

t = sp.symbols("t", positive=True)  # most equations here live on t > 0
c, c1, c2 = sp.symbols("c c1 c2")
ex, sin, cos, log = sp.exp, sp.sin, sp.cos, sp.log
R = sp.Rational
v = sp.Function("v")


def residual(P, Q, Rr, y, var=t):
    return sp.simplify(P * sp.diff(y, var, 2) + Q * sp.diff(y, var) + Rr * y)


def reduced(P, Q, Rr, y1, var=t):
    """Substitute y = v y1. Return (v' coefficient / v'' coefficient, v coefficient).

    The reduced equation is v'' + ratio * v' = 0 exactly when the v coefficient is 0.
    """
    y = v(var) * y1
    expr = sp.expand(P * sp.diff(y, var, 2) + Q * sp.diff(y, var) + Rr * y)
    a2 = expr.coeff(v(var).diff(var, 2))
    a1 = expr.coeff(v(var).diff(var))
    a0 = sp.simplify(expr.subs({v(var).diff(var, 2): 0, v(var).diff(var): 0}) / v(var))
    return sp.simplify(a1 / a2), a0


def vprime_formula(P, Q, y1, var=t):
    """v' = exp(-integral p) / y1^2 with p = Q/P."""
    return sp.simplify(ex(-sp.integrate(sp.simplify(Q / P), var)) / y1**2)


def wronskian(y1, y2, var=t):
    return sp.simplify(y1 * sp.diff(y2, var) - sp.diff(y1, var) * y2)


def fit(y1, y2, t0, y0, dy0, var=t):
    y = c1 * y1 + c2 * y2
    return sp.solve([y.subs(var, t0) - y0, sp.diff(y, var).subs(var, t0) - dy0], [c1, c2], dict=True)


def same(a, b):
    return sp.simplify(a - b) == 0


# ---------------------------------------------------------------- examples


def test_example_11_1_repeated_root():
    tr = t_real
    assert reduced(1, -4, 4, ex(2 * tr), tr) == (0, 0)  # v'' = 0
    assert residual(1, -4, 4, tr * ex(2 * tr), tr) == 0


def test_example_11_2_euler():
    P, Q, Rr = t**2, -3 * t, 4
    assert residual(P, Q, Rr, t**2) == 0
    ratio, zero = reduced(P, Q, Rr, t**2)  # t^4 v'' + t^3 v' = 0
    assert same(ratio, 1 / t) and zero == 0
    assert same(vprime_formula(P, Q, t**2), 1 / t)
    y2 = t**2 * log(t)
    assert residual(P, Q, Rr, y2) == 0
    assert same(wronskian(t**2, y2), t**3)
    assert fit(t**2, y2, 1, 2, 3) == [{c1: 2, c2: -1}]


def test_example_11_3_constructed():
    P, Q, Rr = 2 * t - 1, -4 * t, 4  # on t > 1/2
    y1 = ex(2 * t)
    assert residual(P, Q, Rr, y1) == 0
    ratio, zero = reduced(P, Q, Rr, y1)  # (2t - 1) v'' + (4t - 4) v' = 0
    assert same(ratio, (4 * t - 4) / (2 * t - 1)) and zero == 0
    w = (2 * t - 1) * ex(-2 * t)
    assert same(sp.diff(w, t) * (2 * t - 1) + (4 * t - 4) * w, 0)
    vv = -t * ex(-2 * t)
    assert same(sp.diff(vv, t), w)
    assert same(vprime_formula(P, Q, y1), w)  # Example 11.4
    assert residual(P, Q, Rr, t) == 0
    assert same(wronskian(y1, t), (1 - 2 * t) * ex(2 * t))


def test_figure_ratio():
    assert same(t**2 * log(t) / t**2, log(t))


# ---------------------------------------------------------------- practice


def test_A1():
    tr = t_real
    assert reduced(1, 10, 25, ex(-5 * tr), tr) == (0, 0)
    assert residual(1, 10, 25, tr * ex(-5 * tr), tr) == 0


def test_A2():
    vv = c1 - c2 / (2 * t**2)
    assert same(t * sp.diff(vv, t, 2) + 3 * sp.diff(vv, t), 0)


def test_A3():
    P, Q, Rr = t**2, -2 * t, 2
    assert same(vprime_formula(P, Q, t), 1)
    for y in (t, t**2):
        assert residual(P, Q, Rr, y) == 0


def test_B1():
    P, Q, Rr = t**2, 2 * t, -2
    assert residual(P, Q, Rr, t) == 0
    vp = vprime_formula(P, Q, t)
    assert same(vp, t**-4)
    assert same(sp.integrate(vp, t), -1 / (3 * t**3))
    assert residual(P, Q, Rr, t**-2) == 0
    assert same(wronskian(t, t**-2), -3 / t**2)


def test_B2():
    P, Q, Rr = t, t - 1, -1
    y1 = ex(-t)
    assert residual(P, Q, Rr, y1) == 0
    ratio, zero = reduced(P, Q, Rr, y1)  # t v'' - (t + 1) v' = 0
    assert same(ratio, -(t + 1) / t) and zero == 0
    w = t * ex(t)
    assert same(t * sp.diff(w, t) - (t + 1) * w, 0)
    assert same(sp.diff((t - 1) * ex(t), t), w)
    assert residual(P, Q, Rr, t - 1) == 0


def test_B3():
    P, Q, Rr = t**2, 5 * t, 4
    y1, y2 = t**-2, t**-2 * log(t)
    assert residual(P, Q, Rr, y1) == 0 and residual(P, Q, Rr, y2) == 0
    assert same(vprime_formula(P, Q, y1), 1 / t)
    assert fit(y1, y2, 1, 1, 0) == [{c1: 1, c2: 2}]


def test_B4():
    tr = t_real
    vp = sp.simplify(1 / sin(2 * tr) ** 2)  # p = 0
    vv = -cos(2 * tr) / (2 * sin(2 * tr))
    assert same(sp.diff(vv, tr), vp)
    assert same(vv * sin(2 * tr), -cos(2 * tr) / 2)
    assert residual(1, 0, 4, cos(2 * tr), tr) == 0


def test_B5():
    P, Q, Rr = t, -(2 * t + 1), t + 1
    y1 = ex(t)
    assert residual(P, Q, Rr, y1) == 0
    ratio, zero = reduced(P, Q, Rr, y1)  # t v'' - v' = 0
    assert same(ratio, -1 / t) and zero == 0
    assert same(vprime_formula(P, Q, y1), t)
    assert residual(P, Q, Rr, t**2 * ex(t)) == 0


def test_C1():
    P, Q, Rr = t**2, -5 * t, 9
    y1, y2 = t**3, t**3 * log(t)
    assert residual(P, Q, Rr, y1) == 0
    assert same(vprime_formula(P, Q, y1), 1 / t)
    assert residual(P, Q, Rr, y2) == 0
    assert fit(y1, y2, 1, 0, 2) == [{c1: 0, c2: 2}]
    assert same(wronskian(y1, y2), t**5)
    assert same(ex(-sp.integrate(-5 / t, t)), t**5)  # Abel with C = 1


def test_C2():
    P, Q, Rr = t, 2, t  # on 0 < t < pi
    y1 = sin(t) / t
    assert residual(P, Q, Rr, y1) == 0
    vp = vprime_formula(P, Q, y1)
    assert same(vp, 1 / sin(t) ** 2)
    assert same(sp.diff(-cos(t) / sin(t), t), vp)
    assert residual(P, Q, Rr, cos(t) / t) == 0


def test_C3_spot_error():
    P, Q = t**2, -3 * t
    wrong = sp.simplify(ex(-sp.integrate(Q, t)) / t**4)  # used Q, not Q/P
    assert same(wrong, ex(R(3, 2) * t**2) / t**4)
    assert same(vprime_formula(P, Q, t**2), 1 / t)


def test_C4():
    P, Q, Rr = t**2, -t, 1
    y1 = t
    assert residual(P, Q, Rr, y1) == 0
    assert same(vprime_formula(P, Q, y1), 1 / t)
    y2 = t * log(t)
    y = 3 * t - 2 * y2
    assert residual(P, Q, Rr, y) == 0 and y.subs(t, 1) == 3 and sp.diff(y, t).subs(t, 1) == 1
    # largest value at t = e^{1/2}
    tm = sp.solve(sp.diff(y, t), t)
    assert tm == [ex(R(1, 2))]
    assert same(y.subs(t, tm[0]), 2 * ex(R(1, 2)))


def test_D1_general_reduction():
    tr = t_real
    p, q = sp.Function("p")(tr), sp.Function("q")(tr)
    y1 = sp.Function("y1")(tr)
    y = v(tr) * y1
    expr = sp.expand(sp.diff(y, tr, 2) + p * sp.diff(y, tr) + q * y)
    expr = expr.subs(y1.diff(tr, 2), -p * y1.diff(tr) - q * y1)
    target = y1 * v(tr).diff(tr, 2) + (2 * y1.diff(tr) + p * y1) * v(tr).diff(tr)
    assert sp.simplify(sp.expand(expr) - sp.expand(target)) == 0
    # w = e^{-int p} / y1^2 solves y1 w' + (2 y1' + p y1) w = 0
    Pint = sp.Function("Pint")(tr)  # antiderivative of p
    w = ex(-Pint) / y1**2
    check = y1 * sp.diff(w, tr) + (2 * y1.diff(tr) + p * y1) * w
    assert sp.simplify(check.subs(Pint.diff(tr), p)) == 0


def test_D2_wronskian_link():
    tr = t_real
    y1, vv = sp.Function("y1")(tr), sp.Function("vv")(tr)
    assert sp.simplify(wronskian(y1, vv * y1, tr) - y1**2 * vv.diff(tr)) == 0


def test_D3_repeated_general():
    tr = t_real
    a, b = sp.symbols("a b", nonzero=True)
    cc = b**2 / (4 * a)
    assert reduced(a, b, cc, ex(-b / (2 * a) * tr), tr) == (0, 0)
