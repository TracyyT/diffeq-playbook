"""Checks for Chapter 12: Undetermined Coefficients.

Covers every worked example in notes/2-second-order/12-undetermined-coefficients.md
and every problem in practice/2-second-order/12-undetermined-coefficients.md.
"""

import sympy as sp

from helpers import assert_ivp_solution, t

A, B, C, D, E, F = sp.symbols("A B C D E F")
ex, sin, cos = sp.exp, sp.sin, sp.cos
R = sp.Rational


def L(coeffs, y):
    a, b, c = coeffs
    return sp.expand(a * sp.diff(y, t, 2) + b * sp.diff(y, t) + c * y)


def solve_guess(coeffs, g, guess, unknowns):
    """Solve for the coefficients of the guess; return Y, or None if impossible."""
    resid = sp.expand(L(coeffs, guess) - g)
    # match coefficients at enough sample points to pin down the unknowns
    pts = [R(k, 7) for k in range(1, 2 * len(unknowns) + 4)]
    eqs = [sp.expand(resid.subs(t, p)) for p in pts]
    sol = sp.solve(eqs, unknowns, dict=True)
    if not sol:
        return None
    Y = guess.subs(sol[0])
    if sp.simplify(L(coeffs, Y) - g) != 0:
        return None
    return sp.simplify(Y)


def is_particular(coeffs, g, Y):
    return sp.simplify(L(coeffs, Y) - g) == 0


def same(a, b):
    return sp.simplify(a - b) == 0


# ---------------------------------------------------------------- examples


def test_example_12_1_polynomial():
    Y = solve_guess([1, -1, -2], 4 * t**2, A * t**2 + B * t + C, [A, B, C])
    assert same(Y, -2 * t**2 + 2 * t - 3)


def test_example_12_2_exponential_ivp():
    Y = solve_guess([1, 2, -3], 5 * ex(2 * t), A * ex(2 * t), [A])
    assert same(Y, ex(2 * t))
    y = -R(5, 4) * ex(t) + R(1, 4) * ex(-3 * t) + ex(2 * t)
    assert_ivp_solution([1, 2, -3], 5 * ex(2 * t), y, 0, 0, [])


def test_example_12_3_trig():
    Y = solve_guess([1, 3, 2], 10 * sin(t), A * cos(t) + B * sin(t), [A, B])
    assert same(Y, -3 * cos(t) + sin(t))
    # sine alone cannot work here
    assert solve_guess([1, 3, 2], 10 * sin(t), B * sin(t), [B]) is None


def test_example_12_4_product():
    Y = solve_guess([1, 0, -4], t * ex(t), (A * t + B) * ex(t), [A, B])
    assert same(Y, (-t / 3 - R(2, 9)) * ex(t))


def test_example_12_5_modification():
    assert solve_guess([1, -1, -6], 5 * ex(3 * t), A * ex(3 * t), [A]) is None
    Y = solve_guess([1, -1, -6], 5 * ex(3 * t), A * t * ex(3 * t), [A])
    assert same(Y, t * ex(3 * t))


def test_example_12_6_double_modification():
    for guess in (A * ex(3 * t), A * t * ex(3 * t)):
        assert solve_guess([1, -6, 9], 2 * ex(3 * t), guess, [A]) is None
    Y = solve_guess([1, -6, 9], 2 * ex(3 * t), A * t**2 * ex(3 * t), [A])
    assert same(Y, t**2 * ex(3 * t))


def test_example_12_7_resonance():
    g = 6 * cos(3 * t)
    assert solve_guess([1, 0, 9], g, A * cos(3 * t) + B * sin(3 * t), [A, B]) is None
    Y = solve_guess([1, 0, 9], g, t * (A * cos(3 * t) + B * sin(3 * t)), [A, B])
    assert same(Y, t * sin(3 * t))


def test_example_12_8_two_pieces():
    coeffs = [1, -2, 0]
    Y1 = solve_guess(coeffs, 4, A * t, [A])
    Y2 = solve_guess(coeffs, ex(2 * t), B * t * ex(2 * t), [B])
    assert same(Y1, -2 * t) and same(Y2, t * ex(2 * t) / 2)
    assert solve_guess(coeffs, 4, A, [A]) is None
    assert is_particular(coeffs, 4 + ex(2 * t), Y1 + Y2)


def test_example_12_9_guess_only():
    coeffs = [1, 4, 13]  # roots -2 +- 3i
    assert set(sp.solve(sp.Symbol("r") ** 2 + 4 * sp.Symbol("r") + 13)) == {-2 + 3 * sp.I, -2 - 3 * sp.I}
    cases = [
        (t**3, A * t**3 + B * t**2 + C * t + D, [A, B, C, D]),
        (ex(-2 * t), A * ex(-2 * t), [A]),
        (ex(-2 * t) * cos(3 * t), t * ex(-2 * t) * (A * cos(3 * t) + B * sin(3 * t)), [A, B]),
        (t * sin(3 * t), (A * t + B) * cos(3 * t) + (C * t + D) * sin(3 * t), [A, B, C, D]),
    ]
    for g, guess, unk in cases:
        assert solve_guess(coeffs, g, guess, unk) is not None
    # the unmodified guess fails for the resonant term
    naive = ex(-2 * t) * (A * cos(3 * t) + B * sin(3 * t))
    assert solve_guess(coeffs, ex(-2 * t) * cos(3 * t), naive, [A, B]) is None


def test_figure_resonance():
    y_res = t * sin(3 * t)
    assert_ivp_solution([1, 0, 9], 6 * cos(3 * t), y_res, 0, 0, [])
    y_off = R(6, 5) * (cos(2 * t) - cos(3 * t))
    assert_ivp_solution([1, 0, 9], 6 * cos(2 * t), y_off, 0, 0, [])


def test_exponential_formula():
    a, b, c, r = sp.symbols("a b c r")
    P = a * r**2 + b * r + c
    for y, expected in ((ex(r * t), P), (t * ex(r * t), P * t + sp.diff(P, r)),
                        (t**2 * ex(r * t), P * t**2 + 2 * sp.diff(P, r) * t + sp.diff(P, r, 2))):
        lhs = a * sp.diff(y, t, 2) + b * sp.diff(y, t) + c * y
        assert sp.simplify(lhs - expected * ex(r * t)) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    Y = solve_guess([1, 0, 4], 8 * t**2, A * t**2 + B * t + C, [A, B, C])
    assert same(Y, 2 * t**2 - 1)


def test_A2():
    assert same(solve_guess([1, -3, 2], 6 * ex(-t), A * ex(-t), [A]), ex(-t))


def test_A3():
    Y = solve_guess([1, 0, 1], 3 * cos(2 * t), A * cos(2 * t) + B * sin(2 * t), [A, B])
    assert same(Y, -cos(2 * t))


def test_A4_guess_only():
    coeffs = [1, -5, 4]  # roots 1, 4
    cases = [
        (t**2 + 1, A * t**2 + B * t + C, [A, B, C]),
        (ex(4 * t), A * t * ex(4 * t), [A]),
        (t * ex(t), t * (A * t + B) * ex(t), [A, B]),
        (sin(t), A * cos(t) + B * sin(t), [A, B]),
        (ex(2 * t) * cos(t), ex(2 * t) * (A * cos(t) + B * sin(t)), [A, B]),
    ]
    for g, guess, unk in cases:
        assert solve_guess(coeffs, g, guess, unk) is not None
    assert solve_guess(coeffs, ex(4 * t), A * ex(4 * t), [A]) is None
    assert solve_guess(coeffs, t * ex(t), (A * t + B) * ex(t), [A, B]) is None


def test_B1():
    g = 4 * ex(t) + 1
    Y = solve_guess([1, 2, 1], g, A * ex(t) + B, [A, B])
    assert same(Y, ex(t) + 1)
    y = -(2 + 3 * t) * ex(-t) + ex(t) + 1
    assert_ivp_solution([1, 2, 1], g, y, 0, 0, [])


def test_B2():
    g = 8 * sin(2 * t)
    Y = solve_guess([1, 0, 4], g, t * (A * cos(2 * t) + B * sin(2 * t)), [A, B])
    assert same(Y, -2 * t * cos(2 * t))


def test_B3():
    assert solve_guess([1, 1, 0], 2 * t + 1, A * t + B, [A, B]) is None
    Y = solve_guess([1, 1, 0], 2 * t + 1, t * (A * t + B), [A, B])
    assert same(Y, t**2 - t)


def test_B4():
    g = 6 * ex(t) * cos(t)
    Y = solve_guess([1, -2, 5], g, ex(t) * (A * cos(t) + B * sin(t)), [A, B])
    assert same(Y, 2 * ex(t) * cos(t))


def test_B5():
    g = t + ex(t)
    Y = solve_guess([1, 0, 1], g, A * t + B + C * ex(t), [A, B, C])
    assert same(Y, t + ex(t) / 2)
    y = -cos(t) / 2 - R(3, 2) * sin(t) + t + ex(t) / 2
    assert_ivp_solution([1, 0, 1], g, y, 0, 0, [])


def test_C1():
    g = 6 * ex(t)
    Y = solve_guess([1, 1, -2], g, A * t * ex(t), [A])
    assert same(Y, 2 * t * ex(t))
    assert_ivp_solution([1, 1, -2], g, ex(-2 * t) + 2 * t * ex(t), 1, 0, [])


def test_C2_guess_only():
    coeffs = [1, 2, 5]  # roots -1 +- 2i
    cases = [
        (ex(-t) * sin(2 * t), t * ex(-t) * (A * cos(2 * t) + B * sin(2 * t)), [A, B]),
        (ex(-t), A * ex(-t), [A]),
        (t * cos(2 * t), (A * t + B) * cos(2 * t) + (C * t + D) * sin(2 * t), [A, B, C, D]),
        (ex(-t) * cos(t), ex(-t) * (A * cos(t) + B * sin(t)), [A, B]),
    ]
    for g, guess, unk in cases:
        assert solve_guess(coeffs, g, guess, unk) is not None
    naive = ex(-t) * (A * cos(2 * t) + B * sin(2 * t))
    assert solve_guess(coeffs, ex(-t) * sin(2 * t), naive, [A, B]) is None


def test_C3_spot_error():
    g = ex(2 * t) + sin(t)
    assert solve_guess([1, 0, -4], g, A * ex(2 * t) + B * sin(t), [A, B]) is None
    Y = solve_guess([1, 0, -4], g, A * t * ex(2 * t) + B * cos(t) + C * sin(t), [A, B, C])
    assert same(Y, t * ex(2 * t) / 4 - sin(t) / 5)


def test_C4():
    g = 6 * t * ex(t)
    assert solve_guess([1, -2, 1], g, t * (A * t + B) * ex(t), [A, B]) is None
    Y = solve_guess([1, -2, 1], g, t**2 * (A * t + B) * ex(t), [A, B])
    assert same(Y, t**3 * ex(t))


def test_D1_difference():
    p, q = sp.symbols("p q")
    Y1, Y2, g = (sp.Function(n)(t) for n in ("Y1", "Y2", "g"))
    Lf = lambda y: sp.diff(y, t, 2) + p * sp.diff(y, t) + q * y
    diff = sp.expand(Lf(Y1 - Y2))
    assert sp.expand(diff - (Lf(Y1) - Lf(Y2))) == 0  # L(Y1 - Y2) = g - g = 0


def test_D3_near_resonance():
    w, w0 = sp.symbols("omega omega0", positive=True)
    Y = cos(w0 * t) / (w**2 - w0**2)
    assert sp.simplify(sp.diff(Y, t, 2) + w**2 * Y - cos(w0 * t)) == 0
    y = (cos(w0 * t) - cos(w * t)) / (w**2 - w0**2)
    assert sp.simplify(sp.diff(y, t, 2) + w**2 * y - cos(w0 * t)) == 0
    assert y.subs(t, 0) == 0 and sp.diff(y, t).subs(t, 0) == 0
    limit = sp.limit(y, w0, w)
    assert sp.simplify(limit - t * sin(w * t) / (2 * w)) == 0
