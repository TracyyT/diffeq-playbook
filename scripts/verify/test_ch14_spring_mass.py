"""Checks for Chapter 14: Spring-Mass Systems.

Covers every worked example in notes/2-second-order/14-spring-mass.md and
every problem in practice/2-second-order/14-spring-mass.md.
"""

import math

import numpy as np
import sympy as sp

from helpers import assert_ivp_solution, t

ex, sin, cos, sqrt, pi = sp.exp, sp.sin, sp.cos, sp.sqrt, sp.pi
R = sp.Rational


def ivp(m, c, k, F, u, u0, du0):
    assert_ivp_solution([m, c, k], F, u, u0, du0, [])


def amp_phase(A, B):
    """R and delta in [0, 2 pi) with A cos + B sin = R cos(wt - delta)."""
    return math.hypot(A, B), math.atan2(B, A) % (2 * math.pi)


def same(a, b):
    return sp.simplify(a - b) == 0 or sp.simplify((a - b).rewrite(sp.exp)) == 0


def check_amp_phase(A, B, Rexp, dexp, w=1.0):
    Rv, dv = amp_phase(A, B)
    assert abs(Rv - Rexp) < 1e-3 and abs(dv - dexp) < 1e-3, (Rv, dv)
    for tv in (0.3, 1.1, 2.7):
        assert abs(A * math.cos(w * tv) + B * math.sin(w * tv) - Rv * math.cos(w * tv - dv)) < 1e-12


# ---------------------------------------------------------------- examples


def test_example_14_1_us_units():
    m, k = R(4, 32), R(4) / R(1, 2)
    assert m == R(1, 8) and k == 8
    assert sqrt(k / m) == 8
    ivp(m, 0, k, 0, cos(8 * t) / 4, R(1, 4), 0)


def test_example_14_2_quadrant():
    m, k = R(1, 2), R(1, 2) * R(98, 10) / R(98, 1000)
    assert k == 50 and sqrt(k / m) == 10
    u = -R(1, 10) * cos(10 * t) + R(1, 10) * sin(10 * t)
    ivp(m, 0, k, 0, u, -R(1, 10), 1)
    check_amp_phase(-0.1, 0.1, 0.1 * math.sqrt(2), 3 * math.pi / 4, 10)
    assert same(u, sqrt(2) / 10 * cos(10 * t - 3 * pi / 4))
    # the naive arctan angle gives the opposite sign
    assert same(sqrt(2) / 10 * cos(10 * t + pi / 4), -u)


def test_example_14_3_three_regimes():
    m, k = 1, 25
    assert 2 * sqrt(m * k) == 10
    under = ex(-3 * t) * (cos(4 * t) + R(3, 4) * sin(4 * t))
    ivp(m, 6, k, 0, under, 1, 0)
    check_amp_phase(1, 0.75, 1.25, math.atan(0.75), 4)
    ivp(m, 10, k, 0, (1 + 5 * t) * ex(-5 * t), 1, 0)
    ivp(m, 26, k, 0, (25 * ex(-t) - ex(-25 * t)) / 24, 1, 0)


def test_example_14_4_steady_state():
    Y = 2 * cos(t) + sin(t)
    assert_ivp_solution([1, 2, 5], 10 * cos(t), Y, 2, 1, [])
    check_amp_phase(2, 1, math.sqrt(5), math.atan(0.5))


def test_example_14_5_beats():
    u = cos(4 * t) - cos(5 * t)
    ivp(1, 0, 25, 9 * cos(4 * t), u, 0, 0)
    assert same(u, 2 * sin(t / 2) * sin(9 * t / 2))


def test_example_14_6_system():
    m, c, k = 1, 6, 25
    A = sp.Matrix([[0, 1], [-sp.Rational(k, m), -sp.Rational(c, m)]])
    lam = sp.symbols("lam")
    assert sp.expand((A - lam * sp.eye(2)).det()) == lam**2 + 6 * lam + 25


# ---------------------------------------------------------------- practice


def test_A1():
    assert R(6, 32) == R(3, 16) and R(6) / R(1, 3) == 18


def test_A2():
    k = R(3) * R(98, 10) / R(245, 1000)
    assert k == 120 and same(sqrt(k / 3), 2 * sqrt(10))


def test_A3():
    check_amp_phase(3, 4, 5, math.atan(4 / 3), 2)
    check_amp_phase(-3, -4, 5, math.pi + math.atan(4 / 3), 2)
    assert abs((math.pi + math.atan(4 / 3)) - 4.069) < 1e-3


def test_A4():
    assert 8**2 - 4 * 2 * 8 == 0
    assert 3**2 - 4 * 1 * 5 < 0
    assert 5**2 - 4 * 1 * 4 > 0


def test_B1():
    m, k, c = R(8, 32), R(8, 2), 2
    assert m == R(1, 4) and k == 4
    assert c**2 - 4 * m * k == 0
    ivp(m, c, k, 0, -(1 + 4 * t) * ex(-4 * t), -1, 0)


def test_B2():
    m, k = R(1, 2), 8
    assert sqrt(k / m) == 4
    u = R(3, 10) * cos(4 * t) - R(4, 10) * sin(4 * t)
    ivp(m, 0, k, 0, u, R(3, 10), -R(16, 10))
    check_amp_phase(0.3, -0.4, 0.5, 2 * math.pi - math.atan(4 / 3), 4)
    assert abs(2 * math.pi - math.atan(4 / 3) - 5.356) < 1e-3


def test_B3():
    u = 2 * ex(-t) * sin(3 * t)
    ivp(1, 2, 10, 0, u, 0, 6)
    assert abs(math.log(20) - 2.996) < 1e-3


def test_B4():
    assert 2 * sqrt(R(1, 2) * 18) == 6


def test_B5():
    Y = cos(t) + 2 * sin(t)
    assert same(sp.diff(Y, t, 2) + 4 * sp.diff(Y, t) + 3 * Y, 10 * cos(t))
    check_amp_phase(1, 2, math.sqrt(5), math.atan(2))
    assert abs(math.atan(2) - 1.107) < 1e-3


def test_C1():
    u = ex(-t) * (4 * cos(t) + 2 * sin(t)) - 4 * cos(t) + 2 * sin(t)
    ivp(1, 2, 2, 10 * sin(t), u, 0, 0)
    check_amp_phase(-4, 2, 2 * math.sqrt(5), math.pi - math.atan(0.5))
    assert abs(math.pi - math.atan(0.5) - 2.678) < 1e-3


def test_C2():
    u = cos(3 * t) - cos(4 * t)
    ivp(1, 0, 16, 7 * cos(3 * t), u, 0, 0)
    assert same(u, 2 * sin(t / 2) * sin(7 * t / 2))
    for n in (1, 3, 5):
        assert u.subs(t, n * pi) == -2
    # u = +2 would need cos 3t = 1 and cos 4t = -1 at once: 8n = 6m + 3 has no integer solution
    tt = np.linspace(0, 40, 400001)
    assert np.max(np.cos(3 * tt) - np.cos(4 * tt)) < 1.9


def test_C3_spot_error():
    check_amp_phase(-1, -math.sqrt(3), 2, 4 * math.pi / 3)
    u = -cos(t) - sqrt(3) * sin(t)
    assert same(u, 2 * cos(t - 4 * pi / 3))
    assert same(2 * cos(t - pi / 3), -u)  # the student's answer is off by a sign


def test_C4_system():
    A = sp.Matrix([[0, 1], [-2, -R(3, 2)]])
    lam = sp.symbols("lam")
    assert sp.expand((A - lam * sp.eye(2)).det() * 2) == 2 * lam**2 + 3 * lam + 4


def test_D1_quasi_frequency():
    m, c, k = sp.symbols("m c k", positive=True)
    mu = sqrt(4 * k * m - c**2) / (2 * m)
    w0 = sqrt(k / m)
    assert same(w0**2 - mu**2, c**2 / (4 * m**2))


def test_D2_peak_frequency():
    m, c, k, F0, w = sp.symbols("m c k F0 omega", positive=True)
    D = (k - m * w**2) ** 2 + c**2 * w**2
    crit = sp.solve(sp.diff(D, w), w)
    assert any(same(r**2, k / m - c**2 / (2 * m**2)) for r in crit)
    # amplitude formula from undetermined coefficients
    A, B = sp.symbols("A B")
    Y = A * cos(w * t) + B * sin(w * t)
    res = sp.expand(m * sp.diff(Y, t, 2) + c * sp.diff(Y, t) + k * Y - F0 * cos(w * t))
    sol = sp.solve([res.coeff(cos(w * t)), res.coeff(sin(w * t))], [A, B])
    assert same(sol[A] ** 2 + sol[B] ** 2, F0**2 / D)


def test_D3_energy():
    m, c, k = sp.symbols("m c k", positive=True)
    u = sp.Function("u")(t)
    E = m * sp.diff(u, t) ** 2 / 2 + k * u**2 / 2
    dE = sp.diff(E, t).subs(sp.diff(u, t, 2), -(c * sp.diff(u, t) + k * u) / m)
    assert same(dE, -c * sp.diff(u, t) ** 2)
