"""Checks for Chapter 15: The Laplace Transform.

Covers every worked example in notes/3-laplace/15-laplace-transform.md and
every problem in practice/3-laplace/15-laplace-transform.md.
"""

import sympy as sp

from helpers import assert_transform, s, t

E, oo = sp.E, sp.oo
A = sp.symbols("A", positive=True)


def from_definition(f, lo=0):
    """Integral of e^{-st} f(t) from lo to A, as a function of A."""
    return sp.integrate(sp.exp(-s * t) * f, (t, lo, A), conds="none")


def assert_formula_only(f, expected_F):
    """Compare transforms without checking the domain.

    SymPy reports a conservative abscissa for functions that vanish after a
    finite time. Those transforms exist for every s (the integral runs over a
    finite interval), which the text states and the tests check separately.
    """
    F, _, _ = sp.laplace_transform(f, t, s)
    assert sp.simplify(F - expected_F) == 0, f"{F} vs {expected_F}"


# ---------------------------------------------------------------- examples


def test_example_15_1_constant():
    partial = from_definition(sp.Integer(1))
    assert sp.simplify(partial - (1 - sp.exp(-s * A)) / s) == 0
    assert_transform(sp.Integer(1), 1 / s, 0)


def test_example_15_2_exponential():
    a = sp.symbols("a", real=True)
    assert_transform(sp.exp(a * t), 1 / (s - a), a)


def test_example_15_3_t_by_parts():
    partial = from_definition(t)
    expected = -A * sp.exp(-s * A) / s - sp.exp(-s * A) / s**2 + 1 / s**2
    assert sp.simplify(partial - expected) == 0
    assert_transform(t, 1 / s**2, 0)


def test_example_15_4_cos_twice_by_parts():
    b = sp.symbols("b", positive=True)
    assert_transform(sp.cos(b * t), s / (s**2 + b**2), 0)
    # the "solve for I" step: I = 1/s - (b^2/s^2) I
    I = sp.symbols("I")
    sol = sp.solve(sp.Eq(I, 1 / s - b**2 / s**2 * I), I)[0]
    assert sp.simplify(sol - s / (s**2 + b**2)) == 0


def test_example_15_5_finite_window():
    f = sp.Piecewise((2, t < 3), (0, True))
    F = 2 * (1 - sp.exp(-3 * s)) / s
    direct = sp.integrate(2 * sp.exp(-s * t), (t, 0, 3), conds="none")
    assert sp.simplify(direct - F) == 0
    assert sp.limit(F, s, 0) == 6
    assert sp.integrate(2, (t, 0, 3)) == 6
    assert_formula_only(f, F)


def test_example_15_6_linearity():
    f = 3 - 4 * sp.exp(2 * t) + 5 * sp.sin(3 * t)
    assert_transform(f, 3 / s - 4 / (s - 2) + 15 / (s**2 + 9), 2)


def test_example_15_7_algebra_first():
    # (a) expand a square
    assert_transform((2 * t - 1) ** 2, 8 / s**3 - 4 / s**2 + 1 / s, 0)
    # (b) cos^2 identity
    assert sp.simplify(sp.cos(t) ** 2 - (1 + sp.cos(2 * t)) / 2) == 0
    assert_transform(sp.cos(t) ** 2, 1 / (2 * s) + s / (2 * (s**2 + 4)), 0)
    assert sp.simplify(1 / (2 * s) + s / (2 * (s**2 + 4)) - (s**2 + 2) / (s * (s**2 + 4))) == 0
    # (c) cosh from exponentials
    b = sp.symbols("b", positive=True)
    F = (1 / (s - b) + 1 / (s + b)) / 2
    assert sp.simplify(F - s / (s**2 - b**2)) == 0
    assert_transform(sp.cosh(b * t), s / (s**2 - b**2), b)


def test_example_15_8_no_transform():
    # exponent t^2 - s t -> +oo for every fixed s
    assert sp.limit(t**2 - s * t, t, oo) == oo
    # t^3 <= e^t for t >= 5 (exponential order check used in the text)
    for tv in [5, 6, 10, 20]:
        assert tv**3 <= sp.exp(tv)


def test_example_15_9_derivative_rule():
    b = sp.symbols("b", positive=True)
    # check the rule on f = sin(3t)
    f = sp.sin(3 * t)
    F, _, _ = sp.laplace_transform(f, t, s)
    Fp, _, _ = sp.laplace_transform(sp.diff(f, t), t, s)
    assert sp.simplify(Fp - (s * F - f.subs(t, 0))) == 0
    # second-derivative rule on f = e^{2t}
    g = sp.exp(2 * t)
    G, _, _ = sp.laplace_transform(g, t, s)
    Gpp, _, _ = sp.laplace_transform(sp.diff(g, t, 2), t, s)
    assert sp.simplify(Gpp - (s**2 * G - s * g.subs(t, 0) - sp.diff(g, t).subs(t, 0))) == 0
    # cos from sin via the derivative rule
    lhs = s * b / (s**2 + b**2) - 0
    assert sp.simplify(lhs / b - s / (s**2 + b**2)) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    assert_transform(sp.Integer(5), 5 / s, 0)


def test_A2():
    assert_transform(sp.exp(-4 * t), 1 / (s + 4), -4)


def test_A3():
    assert_transform(t**3, 6 / s**4, 0)


def test_A4():
    assert_transform(sp.cos(6 * t), s / (s**2 + 36), 0)


def test_A5():
    assert_transform(sp.sinh(2 * t), 2 / (s**2 - 4), 2)


def test_A6():
    assert_transform(sp.exp(3 * t) + 7, 1 / (s - 3) + 7 / s, 3)


def test_B1():
    partial = from_definition(sp.exp(-2 * t))
    assert sp.simplify(partial - (1 - sp.exp(-(s + 2) * A)) / (s + 2)) == 0
    assert_transform(sp.exp(-2 * t), 1 / (s + 2), -2)


def test_B2():
    f = sp.Piecewise((4, t < 2), (0, True))
    F = 4 * (1 - sp.exp(-2 * s)) / s
    direct = sp.integrate(4 * sp.exp(-s * t), (t, 0, 2), conds="none")
    assert sp.simplify(direct - F) == 0
    assert_formula_only(f, F)
    assert sp.limit(F, s, 0) == 8


def test_B3():
    f = 2 * t**2 - 3 * sp.cos(4 * t) + sp.exp(5 * t)
    assert_transform(f, 4 / s**3 - 3 * s / (s**2 + 16) + 1 / (s - 5), 5)


def test_B4():
    assert_transform((t - 1) ** 2, 2 / s**3 - 2 / s**2 + 1 / s, 0)


def test_B5():
    F = 1 / (2 * s) - s / (2 * (s**2 + 36))
    assert_transform(sp.sin(3 * t) ** 2, F, 0)
    assert sp.simplify(F - 18 / (s * (s**2 + 36))) == 0


def test_B6():
    f = sp.exp(2 * t) * t**2 - sp.exp(-t) * sp.sin(2 * t)
    assert_transform(f, 2 / (s - 2) ** 3 - 2 / ((s + 1) ** 2 + 4), 2)


def test_B7():
    f = (sp.exp(t) + sp.exp(-t)) ** 2
    assert sp.expand(f) == sp.exp(2 * t) + 2 + sp.exp(-2 * t)
    assert_transform(f, 1 / (s - 2) + 2 / s + 1 / (s + 2), 2)


def test_C1():
    partial = from_definition(t * sp.exp(-t))
    k = s + 1
    expected = -A * sp.exp(-k * A) / k - sp.exp(-k * A) / k**2 + 1 / k**2
    assert sp.simplify(partial - expected) == 0
    assert_transform(t * sp.exp(-t), 1 / (s + 1) ** 2, -1)


def test_C2():
    f = sp.Piecewise((sp.exp(t), t < 2), (0, True))
    F = (1 - sp.exp(-2 * (s - 1))) / (s - 1)
    direct = sp.integrate(sp.exp(-(s - 1) * t), (t, 0, 2), conds="none")
    assert sp.simplify(direct - F) == 0
    assert sp.limit(F, s, 1) == 2
    assert_formula_only(f, F)


def test_C3():
    assert_transform(t**5 * sp.exp(3 * t), 120 / (s - 3) ** 6, 3)
    # sin(e^t) is bounded by 1, so the transform exists for s > 0
    F, a, _ = sp.laplace_transform(sp.sin(sp.exp(t)), t, s)
    assert a <= 0


def test_C4():
    F = sp.Function("F")(s)
    f0, fp0 = 2, -1
    L_fpp = s**2 * F - s * f0 - fp0
    L_fp = s * F - f0
    expr = sp.expand(L_fpp - 3 * L_fp + 2 * F)
    assert sp.simplify(expr - ((s**2 - 3 * s + 2) * F - 2 * s + 7)) == 0
    # sanity check with an actual function having f(0)=2, f'(0)=-1
    f = 2 * sp.cos(t) - sp.sin(t)
    Ff, _, _ = sp.laplace_transform(f, t, s)
    lhs, _, _ = sp.laplace_transform(sp.diff(f, t, 2) - 3 * sp.diff(f, t) + 2 * f, t, s)
    assert sp.simplify(lhs - ((s**2 - 3 * s + 2) * Ff - 2 * s + 7)) == 0


def test_C5():
    # for s < 2 the integral of e^{(2-s)t} diverges; at s = 2 it is the integral of 1
    assert sp.integrate(sp.exp((2 - sp.Rational(1)) * t), (t, 0, oo)) == oo
    assert sp.integrate(sp.Integer(1), (t, 0, oo)) == oo
    assert_transform(sp.exp(2 * t), 1 / (s - 2), 2)


def test_D1():
    n = sp.symbols("n", integer=True, positive=True)
    for k in range(1, 7):
        Fk, _, _ = sp.laplace_transform(t**k, t, s)
        Fk1, _, _ = sp.laplace_transform(t ** (k - 1), t, s)
        assert sp.simplify(Fk - sp.Rational(k) / s * Fk1) == 0
        assert sp.simplify(Fk - sp.factorial(k) / s ** (k + 1)) == 0


def test_D2():
    # e^{-st} e^{t^2} >= 1 once t >= s, so the tail integral diverges
    sv = 7
    assert all(sp.exp(-sv * tv + tv**2) >= 1 for tv in [7, 8, 12])


def test_D3():
    b = sp.symbols("b", positive=True)
    # f = cosh(bt), f' = b sinh(bt): L{b sinh} = s * s/(s^2-b^2) - 1
    lhs = s * s / (s**2 - b**2) - 1
    assert sp.simplify(lhs / b - b / (s**2 - b**2)) == 0
    assert_transform(sp.sinh(b * t), b / (s**2 - b**2), b)


def test_D4():
    one = sp.Integer(1)
    L1, _, _ = sp.laplace_transform(one, t, s)
    assert sp.simplify(L1 * L1 - 1 / s**2) == 0
    assert sp.simplify(L1 - 1 / s) == 0
    assert sp.simplify(L1 * L1 - L1) != 0
