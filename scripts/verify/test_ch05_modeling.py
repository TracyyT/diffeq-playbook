"""Checks for Chapter 05: Modeling with First-Order Equations.

Covers every worked example in notes/1-first-order/05-modeling.md and every
problem in practice/1-first-order/05-modeling.md, including the numbers
quoted in the text.
"""

import math

import sympy as sp

from helpers import t

ex, ln = sp.exp, sp.log
R = sp.Rational
d = lambda f: sp.diff(f, t)


def solves(lhs_minus_rhs, sol):
    Y = sp.symbols("Y")
    return sp.simplify(lhs_minus_rhs(sol)) == 0


def close(a, b, tol):
    return abs(float(a) - float(b)) < tol


# ---------------------------------------------------------------- examples


def test_example_5_1_constant_volume():
    Q = 20 - 15 * ex(-R(1, 25) * t)
    assert solves(lambda q: d(q) - (R(4, 5) - q / 25), Q) and Q.subs(t, 0) == 5
    T = sp.solve(sp.Eq(Q, 15), t)[0]
    assert sp.simplify(T - 25 * ln(3)) == 0 and close(T, 27.47, 0.01)


def test_example_5_2_changing_volume():
    Q = R(1, 10) * (50 + t) - 12500 / (50 + t) ** 2
    assert solves(lambda q: d(q) - (R(3, 10) - 2 * q / (50 + t)), Q) and Q.subs(t, 0) == 0
    assert close(Q.subs(t, 100), 14.444, 1e-3)
    assert close(Q.subs(t, 100) / 150, 0.0963, 1e-4)


def test_example_5_3_cooling():
    k = ln(R(8, 5)) / 10
    T = 20 + 160 * ex(-k * t)
    assert solves(lambda T_: d(T_) + k * (T_ - 20), T)
    assert T.subs(t, 0) == 180 and sp.simplify(T.subs(t, 10) - 120) == 0
    assert close(k, 0.0470, 1e-4)
    t40 = sp.solve(sp.Eq(T, 40), t)[0]
    assert close(t40, 44.24, 0.01)


def test_example_5_4_savings():
    S = 48000 * (ex(R(1, 20) * t) - 1)
    assert solves(lambda s: d(s) - (R(1, 20) * s + 2400), S) and S.subs(t, 0) == 0
    assert close(S.subs(t, 20), 82477.6, 0.1)
    assert close(S.subs(t, 20) - 2400 * 20, 34477.6, 0.1)


# ---------------------------------------------------------------- practice


def test_A3_A4():
    Q = sp.symbols("Q")
    rhs = 2 * 3 - 2 * Q / 40
    assert sp.simplify(rhs - (6 - Q / 20)) == 0
    assert sp.solve(rhs, Q) == [120]


def test_B1():
    Q = 120 - 80 * ex(-t / 20)
    assert solves(lambda q: d(q) - (6 - q / 20), Q) and Q.subs(t, 0) == 40
    T = sp.solve(sp.Eq(Q, 100), t)[0]
    assert sp.simplify(T - 20 * ln(4)) == 0 and close(T, 27.73, 0.01)


def test_B2():
    T = 25 + 65 * (R(7, 13)) ** (t / 5)
    assert T.subs(t, 0) == 90 and T.subs(t, 5) == 60
    assert T.subs(t, 15) == 25 + R(22295, 2197) and close(T.subs(t, 15), 35.15, 0.01)
    k = -ln(R(7, 13)) / 5
    assert sp.simplify(d(T) + k * (T - 25)) == 0


def test_B3():
    p = sp.symbols("p", positive=True)
    B = p / R(6, 100) + (20000 - p / R(6, 100)) * ex(R(6, 100) * t)
    assert sp.simplify(d(B) - (R(6, 100) * B - p)) == 0 and B.subs(t, 0) == 20000
    pv = sp.solve(B.subs(t, 5), p)[0]
    assert close(pv, 4629.96, 0.005) and close(5 * pv, 23149.78, 0.005)


def test_B4():
    v = 49 * (1 - ex(-t / 5))
    assert solves(lambda v_: d(v_) - (R(49, 5) - v_ / 5), v) and v.subs(t, 0) == 0
    assert sp.limit(v, t, sp.oo) == 49


def test_C1():
    Q = 100000 * (1 - ex(-t / 2000))
    assert solves(lambda q: d(q) - (50 - q / 2000), Q) and Q.subs(t, 0) == 0
    assert close(2000 * math.log(2), 1386.3, 0.1)


def test_C2_draining_tank():
    Q = (60 - t) - (60 - t) ** 3 / 3600
    assert solves(lambda q: d(q) - (2 - 3 * q / (60 - t)), Q) and Q.subs(t, 0) == 0
    tc = 60 - sp.sqrt(1200)
    assert sp.simplify(d(Q).subs(t, tc)) == 0
    assert close(tc, 25.36, 0.01) and close(Q.subs(t, tc), 23.09, 0.01)
    assert sp.diff(Q, t, 2).subs(t, tc) < 0


def test_C3_time_of_death():
    k = ln(R(5, 4))
    T = 20 + 10 * ex(-k * t)  # t in hours after 10 pm
    assert T.subs(t, 0) == 30 and sp.simplify(T.subs(t, 1) - 28) == 0
    s = sp.solve(sp.Eq(T, 37), t)[0]
    assert close(s, -2.378, 1e-3)
    minutes = 60 * (22 + float(s))
    assert close(minutes, 19 * 60 + 37.3, 0.5)  # about 7:37 pm


def test_C5_retirement():
    A = 750000 - 250000 * ex(R(4, 100) * t)
    assert solves(lambda a: d(a) - (R(4, 100) * a - 30000), A) and A.subs(t, 0) == 500000
    T = sp.solve(A, t)[0]
    assert sp.simplify(T - 25 * ln(3)) == 0 and close(T, 27.47, 0.01)


def test_D1_two_tanks():
    Q1 = 5 * ex(-t / 10)
    Q2 = t / 2 * ex(-t / 10)
    assert solves(lambda q: d(q) + q / 10, Q1)
    assert sp.simplify(d(Q2) - (Q1 / 10 - Q2 / 10)) == 0 and Q2.subs(t, 0) == 0
    assert sp.solve(d(Q2), t) == [10]
    assert sp.simplify(Q2.subs(t, 10) - 5 / sp.E) == 0


def test_D2_equilibrium_concentration():
    V, r, c = sp.symbols("V r c", positive=True)
    Q = sp.symbols("Q")
    assert sp.solve(r * c - r * Q / V, Q) == [c * V]
