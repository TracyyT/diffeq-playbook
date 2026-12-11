"""Checks for Chapter 16: Inverse Transforms and Solving IVPs.

Covers every worked example in notes/3-laplace/16-inverse-transforms-ivps.md
and every problem in practice/3-laplace/16-inverse-transforms-ivps.md.
"""

import sympy as sp

from helpers import assert_inverse, assert_ivp_solution, s, t

ex, cos, sin = sp.exp, sp.cos, sp.sin
R = sp.Rational


def assert_pf(F, decomposition):
    """The partial fraction decomposition written in the text equals F."""
    assert sp.simplify(F - decomposition) == 0, f"{decomposition} != {F}"


# ---------------------------------------------------------------- examples


def test_example_16_1_distinct():
    F = (3 * s + 1) / ((s - 1) * (s + 2))
    assert_pf(F, R(4, 3) / (s - 1) + R(5, 3) / (s + 2))
    assert_inverse(F, R(4, 3) * ex(t) + R(5, 3) * ex(-2 * t))


def test_example_16_2_repeated_rewrite_numerator():
    F = (2 * s + 3) / (s + 1) ** 2
    assert_pf(F, 2 / (s + 1) + 1 / (s + 1) ** 2)
    assert_inverse(F, 2 * ex(-t) + t * ex(-t))


def test_example_16_3_repeated_and_simple():
    F = 8 / (s * (s - 2) ** 2)
    assert_pf(F, 2 / s - 2 / (s - 2) + 4 / (s - 2) ** 2)
    assert_inverse(F, 2 - 2 * ex(2 * t) + 4 * t * ex(2 * t))


def test_example_16_4_complete_square():
    F = (2 * s - 1) / (s**2 - 4 * s + 13)
    assert_pf(F, (2 * (s - 2) + 3) / ((s - 2) ** 2 + 9))
    assert_inverse(F, 2 * ex(2 * t) * cos(3 * t) + ex(2 * t) * sin(3 * t))


def test_example_16_5_linear_times_quadratic():
    F = (3 * s**2 + 2 * s + 2) / ((s + 1) * (s**2 + 1))
    assert_pf(F, R(3, 2) / (s + 1) + (R(3, 2) * s + R(1, 2)) / (s**2 + 1))
    assert_inverse(F, R(3, 2) * ex(-t) + R(3, 2) * cos(t) + R(1, 2) * sin(t))


def test_example_16_6_parameter_sweep():
    assert_inverse((s + 5) / (s**2 + 4 * s + 3), 2 * ex(-t) - ex(-3 * t))
    assert_inverse((s + 5) / (s**2 + 4 * s + 4), ex(-2 * t) + 3 * t * ex(-2 * t))
    assert_inverse((s + 5) / (s**2 + 4 * s + 8),
                   ex(-2 * t) * cos(2 * t) + R(3, 2) * ex(-2 * t) * sin(2 * t))


def test_example_16_7_homogeneous_real_roots():
    y = R(11, 5) * ex(2 * t) - R(6, 5) * ex(-3 * t)
    assert_ivp_solution([1, 1, -6], 0, y, 1, 8, [])
    assert_pf((s + 9) / ((s + 3) * (s - 2)), R(11, 5) / (s - 2) - R(6, 5) / (s + 3))


def test_example_16_8_forcing_matches_root():
    y = t * ex(-2 * t) + 3 * t**2 * ex(-2 * t)
    assert_ivp_solution([1, 4, 4], 6 * ex(-2 * t), y, 0, 1, [])


def test_example_16_9_complex_roots():
    y = 2 * ex(t) * cos(2 * t) + ex(t) * sin(2 * t)
    assert_ivp_solution([1, -2, 5], 0, y, 2, 4, [])


def test_example_16_10_first_order():
    y = 2 * ex(-2 * t) + 2 * t - 1
    assert_ivp_solution([1, 2], 4 * t, y, 1, None, [])
    assert_pf(4 / (s**2 * (s + 2)), -1 / s + 2 / s**2 + 1 / (s + 2))


def test_characteristic_polynomial_structure():
    a, b, c, y0, y1 = sp.symbols("a b c y0 y1")
    Y, G = sp.symbols("Y G")
    eq = a * (s**2 * Y - s * y0 - y1) + b * (s * Y - y0) + c * Y - G
    sol = sp.solve(eq, Y)[0]
    expected = (G + a * s * y0 + a * y1 + b * y0) / (a * s**2 + b * s + c)
    assert sp.simplify(sol - expected) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    assert_inverse(4 / s**3, 2 * t**2)


def test_A2():
    assert_inverse(3 / (s + 5), 3 * ex(-5 * t))


def test_A3():
    assert_inverse(2 * s / (s**2 + 16), 2 * cos(4 * t))


def test_A4():
    assert_inverse(5 / (s**2 + 25), sin(5 * t))


def test_A5():
    assert_inverse(1 / (s - 3) ** 4, t**3 * ex(3 * t) / 6)


def test_A6():
    assert_inverse((s + 1) / ((s + 1) ** 2 + 9), ex(-t) * cos(3 * t))


def test_B1():
    F = (s + 11) / (s**2 + s - 6)
    assert_pf(F, R(13, 5) / (s - 2) - R(8, 5) / (s + 3))
    assert_inverse(F, R(13, 5) * ex(2 * t) - R(8, 5) * ex(-3 * t))


def test_B2():
    assert_inverse((3 * s - 2) / (s - 2) ** 2, 3 * ex(2 * t) + 4 * t * ex(2 * t))


def test_B3():
    assert_inverse((4 * s + 5) / (s**2 + 6 * s + 13),
                   4 * ex(-3 * t) * cos(2 * t) - R(7, 2) * ex(-3 * t) * sin(2 * t))


def test_B4():
    F = 6 / (s * (s + 1) * (s + 3))
    assert_pf(F, 2 / s - 3 / (s + 1) + 1 / (s + 3))
    assert_inverse(F, 2 - 3 * ex(-t) + ex(-3 * t))


def test_B5():
    F = (5 * s + 3) / ((s - 1) * (s**2 + 2 * s + 5))
    assert_pf(F, 1 / (s - 1) + (-s + 2) / (s**2 + 2 * s + 5))
    assert_inverse(F, ex(t) - ex(-t) * cos(2 * t) + R(3, 2) * ex(-t) * sin(2 * t))


def test_B6():
    assert_ivp_solution([1, -5, 6], 0, ex(2 * t) + ex(3 * t), 2, 5, [])


def test_B7():
    assert_ivp_solution([1, -1], ex(t), t * ex(t), 0, None, [])


def test_C1():
    assert_inverse((2 * s + 1) / (s**2 + 2 * s - 3), R(3, 4) * ex(t) + R(5, 4) * ex(-3 * t))
    assert_inverse((2 * s + 1) / (s**2 + 2 * s + 1), 2 * ex(-t) - t * ex(-t))
    assert_inverse((2 * s + 1) / (s**2 + 2 * s + 5),
                   2 * ex(-t) * cos(2 * t) - R(1, 2) * ex(-t) * sin(2 * t))


def test_C2():
    y = ex(-t) + t * ex(-t) + 2 * t**2 * ex(-t)
    assert_ivp_solution([1, 2, 1], 4 * ex(-t), y, 1, 0, [])


def test_C3():
    y = cos(3 * t) + 2 * t - R(2, 3) * sin(3 * t)
    assert_ivp_solution([1, 0, 9], 18 * t, y, 1, 0, [])


def test_C4():
    y = 1 + ex(t) * (2 * sin(t) - cos(t))
    assert_ivp_solution([1, -2, 2], 2, y, 0, 1, [])
    assert_pf(2 / (s * (s**2 - 2 * s + 2)), 1 / s + (-s + 2) / (s**2 - 2 * s + 2))


def test_C5():
    F = 1 / ((s + 1) ** 2 * (s - 2))
    assert_pf(F, -R(1, 9) / (s + 1) - R(1, 3) / (s + 1) ** 2 + R(1, 9) / (s - 2))
    assert_inverse(F, -R(1, 9) * ex(-t) - R(1, 3) * t * ex(-t) + R(1, 9) * ex(2 * t))
    # the student's form A/(s+1)^2 + B/(s-2) cannot work
    A, B = sp.symbols("A B")
    numer = sp.expand(A * (s - 2) + B * (s + 1) ** 2)
    eqs = sp.Poly(numer - 1, s).all_coeffs()
    assert sp.solve(eqs, [A, B], dict=True) == []


def test_D1():
    y = -1 + ex(t) + ex(-t)
    assert sp.simplify(sp.diff(y, t, 3) - sp.diff(y, t)) == 0
    assert y.subs(t, 0) == 1
    assert sp.diff(y, t).subs(t, 0) == 0
    assert sp.diff(y, t, 2).subs(t, 0) == 2
    assert_pf((s**2 + 1) / (s * (s - 1) * (s + 1)), -1 / s + 1 / (s - 1) + 1 / (s + 1))


def test_D2():
    # repeated characteristic root: transform of y'' + 4y' + 4y = 0 with
    # general ICs has (s+2)^2 in the denominator, so t e^{-2t} must appear.
    y0, y1 = sp.symbols("y0 y1")
    Y = ((s + 4) * y0 + y1) / (s + 2) ** 2
    f = sp.inverse_laplace_transform(Y, s, t)
    expected = y0 * ex(-2 * t) + (2 * y0 + y1) * t * ex(-2 * t)
    assert sp.simplify((f - expected).subs(sp.Heaviside(t), 1)) == 0


def test_D3():
    F = s**2 / (s**2 + 1)
    assert_pf(F, 1 - 1 / (s**2 + 1))
    f = sp.inverse_laplace_transform(F, s, t)
    assert sp.simplify(f - (sp.DiracDelta(t) - sin(t) * sp.Heaviside(t))) == 0


def test_D4():
    F = 2 / (s * (s**2 + 4))
    assert_pf(F, R(1, 2) * (1 / s - s / (s**2 + 4)))
    assert_inverse(F, (1 - cos(2 * t)) / 2)
    assert_inverse(F, sin(t) ** 2)
