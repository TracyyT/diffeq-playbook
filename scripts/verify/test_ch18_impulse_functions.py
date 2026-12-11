"""Checks for Chapter 18: Impulse Functions.

Covers every worked example in notes/3-laplace/18-impulse-functions.md and
every problem in practice/3-laplace/18-impulse-functions.md.
"""

import sympy as sp

from helpers import (
    assert_impulse_ivp,
    assert_inverse,
    assert_same_function,
    assert_transform,
    s,
    t,
)

H, D = sp.Heaviside, sp.DiracDelta
E, pi, oo = sp.E, sp.pi, sp.oo


def u(c):
    return H(t - c)


def sift(f, c, lo=0, hi=oo):
    return sp.integrate(f * D(t - c), (t, lo, hi))


# ---------------------------------------------------------------- examples


def test_example_18_1_pulse_limit():
    eps = sp.symbols("epsilon", positive=True)
    c = sp.symbols("c", positive=True)
    pulse = (u(c) - u(c + eps)) / eps
    F, _, _ = sp.laplace_transform(pulse, t, s)
    assert sp.simplify(F - sp.exp(-c * s) * (1 - sp.exp(-eps * s)) / (eps * s)) == 0
    assert sp.limit(F, eps, 0) == sp.exp(-c * s)
    # area of every pulse is 1
    assert sp.simplify(sp.integrate(1 / eps, (t, c, c + eps))) == 1


def test_example_18_2_sifting():
    assert sift(sp.exp(-2 * t) * sp.cos(t), pi) == -sp.exp(-2 * pi)
    assert sift(t**2, 7, 0, 5) == 0


def test_example_18_3_transform():
    f = D(t - 3) + 2 * u(1) - t * D(t - 2)
    assert_transform(f, sp.exp(-3 * s) + 2 * sp.exp(-s) / s - 2 * sp.exp(-2 * s), 0)


def test_example_18_4_kick_from_rest():
    y = 2 * u(1) * sp.sin(3 * (t - 1))
    assert_impulse_ivp([1, 0, 9], 0, [(1, 6)], y, 0, 0)
    assert_inverse(6 * sp.exp(-s) / (s**2 + 9), y)


def test_example_18_5_damped_with_ics():
    y = (sp.Rational(3, 2) * sp.exp(-t) - sp.Rational(1, 2) * sp.exp(-3 * t)
         + u(2) * (sp.exp(-(t - 2)) - sp.exp(-3 * (t - 2))))
    assert_impulse_ivp([1, 4, 3], 0, [(2, 2)], y, 1, 0)
    Y = (s + 4) / ((s + 1) * (s + 3)) + 2 * sp.exp(-2 * s) / ((s + 1) * (s + 3))
    assert_inverse(Y, y)


def test_example_18_6_kick_that_stops_motion():
    y = sp.sin(t) + u(pi) * sp.sin(t - pi)
    assert_impulse_ivp([1, 0, 1], 0, [(pi, 1)], y, 0, 1)
    assert sp.simplify((sp.sin(t) + sp.sin(t - pi))) == 0


def test_example_18_7_impulse_response():
    h = sp.exp(-t) * sp.sin(2 * t) / 2
    assert_inverse(1 / (s**2 + 2 * s + 5), h)
    assert_impulse_ivp([1, 2, 5], 0, [], h, 0, 1)


# ---------------------------------------------------------------- practice


def test_A1():
    assert sp.integrate((t**3 + 1) * D(t - 2), (t, -oo, oo)) == 9


def test_A2():
    assert sift(sp.exp(t), 5, 0, 4) == 0


def test_A3():
    assert sift(sp.cos(2 * t), pi / 3) == -sp.Rational(1, 2)


def test_A4():
    assert_transform(4 * D(t - 7), 4 * sp.exp(-7 * s), -oo)


def test_A5():
    assert sp.inverse_laplace_transform(3 * sp.exp(-2 * s), s, t) == 3 * D(t - 2)


def test_A6():
    lhs = sp.integrate((t**2 + 1) * D(t - 3) * sp.cos(t), (t, -oo, oo))
    rhs = sp.integrate(10 * D(t - 3) * sp.cos(t), (t, -oo, oo))
    assert sp.simplify(lhs - rhs) == 0


def test_B1():
    assert_transform(D(t - 1) - 3 * D(t - 4) + u(2),
                     sp.exp(-s) - 3 * sp.exp(-4 * s) + sp.exp(-2 * s) / s, 0)


def test_B2():
    assert_transform(sp.exp(t) * D(t - 2), sp.exp(2 - 2 * s), -oo)


def test_B3():
    assert_inverse((s + sp.exp(-s)) / (s**2 + 4),
                   sp.cos(2 * t) + u(1) * sp.sin(2 * (t - 1)) / 2)


def test_B4():
    y = 2 * u(1) * sp.exp(-3 * (t - 1))
    assert_impulse_ivp([1, 3], 0, [(1, 2)], y, 0, None)


def test_B5():
    y = u(2) * sp.sin(5 * (t - 2)) / 5
    assert_impulse_ivp([1, 0, 25], 0, [(2, 1)], y, 0, 0)


def test_B6():
    y = sp.cosh(t) + 2 * u(1) * sp.sinh(t - 1)
    assert_impulse_ivp([1, 0, -1], 0, [(1, 2)], y, 1, 0)


def test_C1():
    y = (sp.exp(-2 * t) - sp.exp(-4 * t)
         + 2 * u(1) * (sp.exp(-2 * (t - 1)) - sp.exp(-4 * (t - 1))))
    assert_impulse_ivp([1, 6, 8], 0, [(1, 4)], y, 0, 2)


def test_C2():
    y = sp.exp(-t) * sp.cos(3 * t) + u(1) * sp.exp(-(t - 1)) * sp.sin(3 * (t - 1))
    assert_impulse_ivp([1, 2, 10], 0, [(1, 3)], y, 1, -1)


def test_C3():
    y = u(1) * (1 - sp.cos(2 * (t - 1))) + u(3) * sp.sin(2 * (t - 3))
    assert_impulse_ivp([1, 0, 4], 4 * u(1), [(3, 2)], y, 0, 0, switches=[1])


def test_C4():
    y = sp.cos(2 * t) + u(pi / 4) * sp.sin(2 * (t - pi / 4))
    assert_impulse_ivp([1, 0, 4], 0, [(pi / 4, 2)], y, 1, 0)
    assert sp.simplify(sp.cos(2 * t) + sp.sin(2 * (t - pi / 4))) == 0


def test_C5():
    assert_inverse(sp.exp(-2 * s) / (s**2 + 1), u(2) * sp.sin(t - 2))


def test_D1():
    y = u(1) * sp.sin((t - 1) / sp.sqrt(2)) / sp.sqrt(2)
    assert_impulse_ivp([2, 0, 1], 0, [(1, 1)], y, 0, 0)


def test_D3():
    # From rest: equal kicks at pi and 2*pi cancel; at pi and 3*pi they add.
    y_cancel = u(pi) * sp.sin(t - pi) + u(2 * pi) * sp.sin(t - 2 * pi)
    assert_impulse_ivp([1, 0, 1], 0, [(pi, 1), (2 * pi, 1)], y_cancel, 0, 0)
    late = [7.0, 8.5, 11.2]  # all past 2*pi
    assert_same_function(y_cancel, sp.Integer(0), points=late)
    y_grow = u(pi) * sp.sin(t - pi) + u(3 * pi) * sp.sin(t - 3 * pi)
    assert_impulse_ivp([1, 0, 1], 0, [(pi, 1), (3 * pi, 1)], y_grow, 0, 0)
    assert_same_function(y_grow, -2 * sp.sin(t), points=[10.0, 12.5, 15.1])  # past 3*pi


def test_D4():
    h = sp.exp(-2 * t) * sp.sin(3 * t) / 3
    assert_inverse(1 / (s**2 + 4 * s + 13), h)
    assert_impulse_ivp([1, 4, 13], 0, [], h, 0, 1)
