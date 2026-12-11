"""Checks for Chapter 19: Convolution.

Covers every worked example in notes/3-laplace/19-convolution.md and every
problem in practice/3-laplace/19-convolution.md.
"""

import sympy as sp

from helpers import assert_inverse, assert_ivp_solution, assert_same_function, assert_transform, s, t

ex, cos, sin = sp.exp, sp.cos, sp.sin
H = sp.Heaviside
R = sp.Rational
tau = sp.symbols("tau", real=True)


def conv(f, g):
    """(f * g)(t) = integral_0^t f(t - tau) g(tau) dtau, for t > 0."""
    integrand = f.subs(t, t - tau) * g.subs(t, tau)
    return sp.simplify(sp.integrate(integrand, (tau, 0, t), conds="none"))


def conv_numeric(f, g, tv, breaks=()):
    """Numeric (f * g)(tv). Pass jump locations of g as breaks for accuracy."""
    import mpmath

    integrand = sp.lambdify(tau, (f.subs(t, tv - tau) * g.subs(t, tau)), "mpmath")
    points = [0] + [b for b in breaks if 0 < b < tv] + [tv]
    return mpmath.quad(integrand, points)


def assert_conv(f, g, expected):
    assert_same_function(conv(f, g), expected)


# ---------------------------------------------------------------- examples


def test_example_19_1_two_exponentials():
    assert_conv(ex(t), ex(2 * t), ex(2 * t) - ex(t))
    assert_inverse(1 / ((s - 1) * (s - 2)), ex(2 * t) - ex(t))


def test_example_19_2_running_integral():
    assert_conv(sp.Integer(1) + 0 * t, ex(-3 * t), (1 - ex(-3 * t)) / 3)
    assert_inverse(1 / (s * (s + 3)), (1 - ex(-3 * t)) / 3)


def test_example_19_3_with_a_step():
    expected = H(t - 1) * (1 - ex(-(t - 1)))
    for tv in [0.4, 0.9, 1.5, 2.5, 4.2]:
        num = conv_numeric(ex(-t), H(t - 1), tv, breaks=[1])
        assert abs(float(num) - float(expected.subs(t, tv))) < 1e-9
    assert_inverse(ex(-s) / (s * (s + 1)), expected)


def test_example_19_4_sin_sin():
    assert_conv(sin(t), sin(t), (sin(t) - t * cos(t)) / 2)
    assert_inverse(1 / (s**2 + 1) ** 2, (sin(t) - t * cos(t)) / 2)


def test_example_19_5_transform_of_integral():
    f = conv(ex(2 * t), t**2)
    assert_transform(f, (1 / (s - 2)) * (2 / s**3), 2)


def test_example_19_6_general_forcing():
    h = ex(-t) - ex(-2 * t)
    free = 2 * ex(-t) - ex(-2 * t)
    assert_inverse((s + 3) / ((s + 1) * (s + 2)), free)
    assert_inverse(1 / ((s + 1) * (s + 2)), h)
    # check the formula with g = 2: y should be identically 1
    y = free + conv(h, sp.Integer(2) + 0 * t)
    assert sp.simplify(y - 1) == 0
    assert_ivp_solution([1, 3, 2], 2, y, 1, 0, [])


def test_delta_identity():
    # delta * f = f, via the transform: L{delta} = 1
    f = cos(3 * t)
    F, _, _ = sp.laplace_transform(f, t, s)
    assert sp.simplify(1 * F - F) == 0


def test_commutative_example():
    assert sp.simplify(conv(t, ex(t)) - conv(ex(t), t)) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    assert_conv(sp.Integer(1) + 0 * t, t**2, t**3 / 3)


def test_A2():
    assert_conv(ex(t), sp.Integer(1) + 0 * t, ex(t) - 1)


def test_A3():
    assert_transform(conv(t**2, ex(4 * t)), (2 / s**3) / (s - 4), 4)


def test_A4():
    f = sp.integrate(sin(3 * tau), (tau, 0, t))
    assert_transform(f, (1 / s) * 3 / (s**2 + 9), 0)


def test_A5():
    G = (1 / (s + 2)) * (s / (s**2 + 1))
    assert_inverse(G, conv(ex(-2 * t), cos(t)))


def test_A6():
    # f * 1 is the running integral of f, not f itself
    assert sp.simplify(conv(t, sp.Integer(1) + 0 * t) - t) != 0


def test_B1():
    assert_conv(ex(-t), ex(-t), t * ex(-t))


def test_B2():
    assert_conv(t, ex(t), ex(t) - 1 - t)
    assert_inverse(1 / (s**2 * (s - 1)), ex(t) - 1 - t)


def test_B3():
    expected = H(t - 3) * (ex(2 * (t - 3)) - 1) / 2
    for tv in [1.0, 2.9, 3.4, 4.0, 5.5]:
        num = conv_numeric(ex(2 * t), H(t - 3), tv, breaks=[3])
        assert abs(float(num) - float(expected.subs(t, tv))) < 1e-7
    assert_inverse(ex(-3 * s) / (s * (s - 2)), expected)


def test_B4():
    assert_conv(sp.Integer(1) + 0 * t, sin(2 * t) / 2, (1 - cos(2 * t)) / 4)
    assert_inverse(1 / (s * (s**2 + 4)), (1 - cos(2 * t)) / 4)


def test_B5():
    assert_transform(conv(t**3, ex(-t)), 6 / (s**4 * (s + 1)), 0)


def test_B6():
    assert_conv(ex(t), ex(-3 * t), (ex(t) - ex(-3 * t)) / 4)
    assert_inverse(1 / ((s - 1) * (s + 3)), (ex(t) - ex(-3 * t)) / 4)


def test_C1_and_C2():
    h = ex(-t) * sin(2 * t) / 2
    assert_inverse(1 / (s**2 + 2 * s + 5), h)
    # C2: with g = 5 the formula gives 1 - e^{-t} cos 2t
    y = h + conv(h, sp.Integer(5) + 0 * t)
    assert sp.simplify(y - (1 - ex(-t) * cos(2 * t))) == 0
    assert_ivp_solution([1, 2, 5], 5, y, 0, 1, [])
    assert sp.simplify(conv(h, sp.Integer(5) + 0 * t)
                       - (1 - ex(-t) * cos(2 * t) - ex(-t) * sin(2 * t) / 2)) == 0


def test_C3():
    assert_conv(sin(t), cos(t), t * sin(t) / 2)
    assert_inverse(s / (s**2 + 1) ** 2, t * sin(t) / 2)


def test_C4():
    wrong = sp.integrate(t * tau, (tau, 0, t))
    assert sp.simplify(wrong - t**3 / 2) == 0
    assert_conv(t, t, t**3 / 6)


def test_C5():
    expected = H(t - 2) * (1 - cos(t - 2))
    for tv in [1.0, 2.5, 3.3, 6.0]:
        num = conv_numeric(sin(t), H(t - 2), tv, breaks=[2])
        assert abs(float(num) - float(expected.subs(t, tv))) < 1e-7
    assert_ivp_solution([1, 0, 1], H(t - 2), expected, 0, 0, [2])


def test_D1_volterra():
    y = 1 + t**2 / 2
    rhs = 1 + conv(y, sin(t))
    assert sp.simplify(rhs - y) == 0


def test_D2_repeated_ones():
    one = sp.Integer(1) + 0 * t
    a = conv(conv(one, one), one)
    b = conv(one, conv(one, one))
    assert sp.simplify(a - t**2 / 2) == 0 and sp.simplify(b - t**2 / 2) == 0
    for n in range(1, 6):
        assert_inverse(1 / s**n, t ** (n - 1) / sp.factorial(n - 1))


def test_D3():
    y = ex(-t)
    assert sp.simplify(y + sp.integrate(y.subs(t, tau), (tau, 0, t)) - 1) == 0


def test_D4():
    # f * f can be negative when f changes sign: (sin * sin)(2 pi) = -pi
    val = conv(sin(t), sin(t)).subs(t, 2 * sp.pi)
    assert sp.simplify(val + sp.pi) == 0
