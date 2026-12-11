"""Checks for Chapter 17: Step Functions.

Covers every worked example in notes/3-laplace/17-step-functions.md and every
problem in practice/3-laplace/17-step-functions.md. Test names match the
example numbers and problem IDs.
"""

import math

import sympy as sp

from helpers import (
    assert_inverse,
    assert_ivp_solution,
    assert_same_function,
    assert_transform,
    s,
    t,
)

H = sp.Heaviside
E, pi = sp.E, sp.pi


def u(c):
    return H(t - c)


# ---------------------------------------------------------------- examples


def test_example_17_1_rewrite():
    f = 3 + u(2) * (t - 3) - u(4) * t
    piecewise = sp.Piecewise((3, t < 2), (t, t < 4), (0, True))
    assert_same_function(f, piecewise)


def test_example_17_2_transform():
    f = 3 + u(2) * (t - 3) - u(4) * t
    F = 3 / s + sp.exp(-2 * s) * (1 / s**2 - 1 / s) - sp.exp(-4 * s) * (1 / s**2 + 4 / s)
    assert_transform(f, F, 0)


def test_example_17_3_trig():
    assert_transform(u(pi / 2) * sp.sin(t), sp.exp(-pi * s / 2) * s / (s**2 + 1), 0)


def test_example_17_4_s_shift():
    assert_transform(t**2 * sp.exp(-3 * t), 2 / (s + 3) ** 3, -3)
    assert_inverse((s + 1) / (s**2 + 2 * s + 5), sp.exp(-t) * sp.cos(2 * t))
    assert_inverse(
        (3 * s + 1) / (s**2 + 2 * s + 5),
        3 * sp.exp(-t) * sp.cos(2 * t) - sp.exp(-t) * sp.sin(2 * t),
    )


def test_example_17_5_inverse_with_delay():
    F = (2 - sp.exp(-3 * s)) / (s * (s + 2))
    f = 1 - sp.exp(-2 * t) - sp.Rational(1, 2) * u(3) * (1 - sp.exp(-2 * (t - 3)))
    assert_inverse(F, f)


def test_example_17_6_both_shifts():
    F = sp.exp(-2 * s) * (s + 1) / (s**2 + 2 * s + 5)
    f = u(2) * sp.exp(-(t - 2)) * sp.cos(2 * (t - 2))
    assert_inverse(F, f)


def test_example_17_7_ivp_switch_off():
    h = lambda x: 1 - 2 * sp.exp(-x) + sp.exp(-2 * x)
    y = h(t) - u(1) * h(t - 1)
    assert_ivp_solution([1, 3, 2], 2 - 2 * u(1), y, 0, 0, [1])
    # piecewise form quoted in the text for t >= 1
    late = 2 * (E - 1) * sp.exp(-t) - (E**2 - 1) * sp.exp(-2 * t)
    assert sp.simplify(sp.expand(h(t) - h(t - 1)) - late) == 0
    # y'' jumps by -2 at t = 1 (the jump in g divided by a = 1)
    ypp = sp.diff(h(t), t, 2)
    jump = sp.diff(h(t) - h(t - 1), t, 2).subs(t, 1) - ypp.subs(t, 1)
    assert sp.simplify(jump + 2) == 0


def test_example_17_8_ivp_switch_on():
    early = sp.exp(-t) * (sp.cos(2 * t) + sp.sin(2 * t) / 2)
    k = lambda x: 2 - 2 * sp.exp(-x) * sp.cos(2 * x) - sp.exp(-x) * sp.sin(2 * x)
    y = early + u(2) * k(t - 2)
    assert_ivp_solution([1, 2, 5], 10 * u(2), y, 1, 0, [2])
    assert sp.limit(early + k(t - 2), t, sp.oo) == 2
    # partial fraction used in the text
    pf = 2 / s - (2 * s + 4) / (s**2 + 2 * s + 5)
    assert sp.simplify(pf - 10 / (s * (s**2 + 2 * s + 5))) == 0


def test_wrong_rule_counterexample():
    # L{u_2(t) t} is NOT e^{-2s}/s^2; that is L{u_2(t)(t-2)}.
    assert_transform(u(2) * t, sp.exp(-2 * s) * (1 / s**2 + 2 / s), 0)
    assert_transform(u(2) * (t - 2), sp.exp(-2 * s) / s**2, 0)


# ---------------------------------------------------------------- practice


def test_A1():
    assert_same_function(4 - 4 * u(3), sp.Piecewise((4, t < 3), (0, True)))


def test_A2():
    g = sp.Piecewise((0, t < 1), (5, t < 6), (0, True))
    assert_same_function(5 * (u(1) - u(6)), g)


def test_A3():
    assert_transform(u(5), sp.exp(-5 * s) / s, 0)


def test_A4():
    assert_transform(u(2) * (t - 2) ** 3, 6 * sp.exp(-2 * s) / s**4, 0)


def test_A5():
    assert_transform(sp.exp(4 * t) * sp.cos(3 * t), (s - 4) / ((s - 4) ** 2 + 9), 4)


def test_A6():
    assert_inverse(sp.exp(-3 * s) / s**2, u(3) * (t - 3))


def test_B1():
    f = sp.Piecewise((1, t < 2), (-1, t < 5), (0, True))
    g = 1 - 2 * u(2) + u(5)
    assert_same_function(g, f)
    assert_transform(g, (1 - 2 * sp.exp(-2 * s) + sp.exp(-5 * s)) / s, 0)


def test_B2():
    assert_transform(u(1) * sp.exp(t), sp.exp(1 - s) / (s - 1), 1)


def test_B3():
    assert_transform(u(pi) * sp.cos(t), -sp.exp(-pi * s) * s / (s**2 + 1), 0)


def test_B4():
    assert_transform(u(3) * t**2, sp.exp(-3 * s) * (2 / s**3 + 6 / s**2 + 9 / s), 0)


def test_B5():
    assert_inverse(
        (2 * s + 3) / (s**2 + 4 * s + 13),
        2 * sp.exp(-2 * t) * sp.cos(3 * t) - sp.exp(-2 * t) * sp.sin(3 * t) / 3,
    )


def test_B6():
    assert_inverse(sp.exp(-pi * s) * 3 / (s**2 + 9), -u(pi) * sp.sin(3 * t))
    assert_inverse(
        sp.exp(-s) / (s * (s + 4)),
        u(1) * (1 - sp.exp(-4 * (t - 1))) / 4,
    )


def test_B7():
    y = sp.exp(-2 * t) + 2 * u(3) * (1 - sp.exp(-2 * (t - 3)))
    assert_ivp_solution([1, 2], 4 * u(3), y, 1, None, [3])


def test_C1():
    h = lambda x: 1 - sp.Rational(4, 3) * sp.exp(-x) + sp.Rational(1, 3) * sp.exp(-4 * x)
    y = u(1) * h(t - 1) - u(3) * h(t - 3)
    assert_ivp_solution([1, 5, 4], 4 * (u(1) - u(3)), y, 0, 0, [1, 3])


def test_C2():
    y = sp.sin(t) + u(2) * ((t - 2) - sp.sin(t - 2))
    assert_ivp_solution([1, 0, 1], u(2) * (t - 2), y, 0, 1, [2])


def test_C3():
    y = 1 - u(pi) * (1 + sp.exp(-(t - pi)) * (sp.cos(t) + sp.sin(t)))
    assert_ivp_solution([1, 2, 2], 2 - 2 * u(pi), y, 1, 0, [pi])
    late = -sp.exp(-(t - pi)) * (sp.cos(t) + sp.sin(t))
    assert_same_function(on_late(y, pi), late)


def on_late(expr, c):
    return expr.subs(H(t - c), 1)


def test_C4():
    f = sp.Piecewise((t, t < 2), (4 - t, t < 4), (0, True))
    g = t - 2 * u(2) * (t - 2) + u(4) * (t - 4)
    assert_same_function(g, f)
    assert_transform(g, (1 - sp.exp(-2 * s)) ** 2 / s**2, 0)


def test_C5():
    assert_transform(u(3) * (t + 1), sp.exp(-3 * s) * (1 / s**2 + 4 / s), 0)


def test_D1():
    # square wave sum_{k>=0} (-1)^k u_k(t): partial sums of the transform
    # converge to 1 / (s (1 + e^{-s})).
    for sv in [0.5, 1.0, 3.0]:
        partial = sum((-1) ** k * math.exp(-k * sv) / sv for k in range(400))
        closed = 1 / (sv * (1 + math.exp(-sv)))
        assert abs(partial - closed) < 1e-9


def test_D2():
    # y'' + 5y' + 4y = 4(u_1 - u_3): y'' jumps by +4 at t = 1 and -4 at t = 3.
    h = lambda x: 1 - sp.Rational(4, 3) * sp.exp(-x) + sp.Rational(1, 3) * sp.exp(-4 * x)
    before1, after1 = sp.Integer(0), h(t - 1)
    after3 = h(t - 1) - h(t - 3)
    assert sp.simplify(sp.diff(after1 - before1, t, 2).subs(t, 1) - 4) == 0
    assert sp.simplify(sp.diff(after3 - after1, t, 2).subs(t, 3) + 4) == 0


def test_D3():
    F = sp.exp(2) * sp.exp(-s) * (1 / (s - 2) ** 2 + 1 / (s - 2))
    assert_transform(u(1) * t * sp.exp(2 * t), F, 2)


def test_D4():
    assert_inverse(sp.exp(-s) / (s + 2) ** 2, u(1) * (t - 1) * sp.exp(-2 * (t - 1)))
