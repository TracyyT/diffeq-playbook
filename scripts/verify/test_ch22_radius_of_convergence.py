"""Checks for Chapter 22: General Solutions and the Radius of Convergence.

Covers every worked example in notes/4-power-series/22-radius-of-convergence.md
and every problem in practice/4-power-series/22-radius-of-convergence.md.

Strategy:
- series solutions of IVPs are computed independently, by solving for the
  coefficients of a generic truncated series (any analytic coefficients);
- radius bounds are computed as the distance from x0 to the nearest
  complex zero of P;
- closed forms are substituted back into the equation.
"""

import sympy as sp

x = sp.symbols("x", real=True)
z = sp.symbols("z")  # complex variable for locating zeros
Q_ = sp.Rational
N = 10  # coefficients compared


def ivp_series(P, Q, R, y0, y1, x0=0, upto=N):
    """Coefficients a_0..a_{upto-1} of the series solution about x0.

    Works for any coefficients that are analytic at x0 with P(x0) != 0:
    expand P, Q, R in powers of t = x - x0, substitute a generic
    polynomial, and solve the coefficient equations one at a time.
    """
    t = sp.symbols("t")
    size = upto + 4
    a = list(sp.symbols(f"a0:{size}"))
    expand = lambda f: sp.series(sp.sympify(f).subs(x, t + x0), t, 0, size).removeO()
    Pt, Qt, Rt = expand(P), expand(Q), expand(R)
    y = sum(a[j] * t**j for j in range(size))
    L = sp.expand(Pt * sp.diff(y, t, 2) + Qt * sp.diff(y, t) + Rt * y)
    vals = {a[0]: sp.nsimplify(y0), a[1]: sp.nsimplify(y1)}
    for m in range(upto - 2):
        eq = L.coeff(t, m).subs(vals)
        vals[a[m + 2]] = sp.nsimplify(sp.solve(eq, a[m + 2])[0])
    return [vals[a[j]] for j in range(upto)]


def taylor(f, x0=0, upto=N):
    t = sp.symbols("t")
    s = sp.series(sp.sympify(f).subs(x, t + x0), t, 0, upto).removeO()
    return [sp.nsimplify(s.coeff(t, j)) for j in range(upto)]


def solves(P, Q, R, y):
    return sp.simplify(P * sp.diff(y, x, 2) + Q * sp.diff(y, x) + R * y) == 0


def bound(P, x0):
    """Distance from x0 to the nearest complex zero of the polynomial P."""
    roots = sp.Poly(sp.sympify(P).subs(x, z), z).all_roots()
    if not roots:
        return sp.oo
    return min(sp.nsimplify(sp.sqrt(sp.expand((sp.re(r) - x0) ** 2 + sp.im(r) ** 2)))
               for r in roots)


def wronskian_series(y1, y2, order):
    w = sp.expand(y1 * sp.diff(y2, x) - sp.diff(y1, x) * y2)
    return sum(w.coeff(x, j) * x**j for j in range(order))


def check_recurrence(P, Q, R, rule, size=N + 6):
    """rule(a, n) must equal the x^n coefficient of L[sum a_j x^j]."""
    a = sp.symbols(f"a0:{size}")
    y = sum(a[j] * x**j for j in range(size))
    L = sp.expand(P * sp.diff(y, x, 2) + Q * sp.diff(y, x) + R * y)
    for n in range(size - 4):
        assert sp.expand(L.coeff(x, n) - rule(a, n)) == 0, n


def poly(cs):
    return sum(c * x**j for j, c in enumerate(cs))


# ---------------------------------------------------------------- examples


def test_example_22_1_wronskian_standard_pair():
    y1 = poly(ivp_series(1, 0, -2 * x, 1, 0))
    y2 = poly(ivp_series(1, 0, -2 * x, 0, 1))
    # p = 0, so Abel says W is constant = W(0) = 1
    assert wronskian_series(y1, y2, N - 2) == 1
    # general pair formula W(0) = a0*b1 - a1*b0
    a0, a1, b0, b1 = sp.symbols("a0 a1 b0 b1")
    u, v = a0 + a1 * x, b0 + b1 * x
    assert sp.expand(u * sp.diff(v, x) - sp.diff(u, x) * v).subs(x, 0) == a0 * b1 - a1 * b0


def test_example_22_2_ivp():
    cs = ivp_series(1, 0, -2 * x, 2, -1)
    assert cs[:8] == [2, -1, 0, Q_(2, 3), -Q_(1, 6), 0, Q_(2, 45), -Q_(1, 126)]


def test_example_22_3_derivative_method():
    cs = ivp_series(1, 0, sp.exp(x), 1, 1)
    assert cs[:5] == [1, 1, -Q_(1, 2), -Q_(1, 3), -Q_(1, 12)]
    # the derivatives quoted in the text
    assert [sp.factorial(k) * cs[k] for k in range(5)] == [1, 1, -1, -2, -2]


def test_example_22_4_bound():
    P = x**2 - 2 * x + 5
    assert sp.solve(P.subs(x, z), z) == [1 - 2 * sp.I, 1 + 2 * sp.I]
    assert bound(P, 0) == sp.sqrt(5)
    assert bound(P, 1) == 2
    assert bound(P, -2) == sp.sqrt(13)
    assert solves(P, x, -1, x)


def test_example_22_5_sharp():
    P, Q, R = 1 + x**2, 4 * x, 2
    check_recurrence(P, Q, R, lambda a, n: (n + 2) * (n + 1) * (a[n + 2] + a[n]))
    assert ivp_series(P, Q, R, 1, 0) == taylor(1 / (1 + x**2))
    assert ivp_series(P, Q, R, 0, 1) == taylor(x / (1 + x**2))
    assert solves(P, Q, R, 1 / (1 + x**2)) and solves(P, Q, R, x / (1 + x**2))
    assert bound(P, 0) == 1
    # Example 21.4's arctangent solution also has radius exactly 1
    assert solves(1 + x**2, 0, -2, (x + (1 + x**2) * sp.atan(x)) / 2)


def test_example_22_6_non_polynomial():
    # q = sec x; cos has only real zeros pi/2 + k pi, nearest to 0 at distance pi/2
    assert sp.cos(sp.pi / 2) == 0
    assert set(sp.solveset(sp.cos(z), z, sp.Interval(-2, 2))) == {-sp.pi / 2, sp.pi / 2}


# ---------------------------------------------------------------- problems


def test_A1_wronskian_pairs():
    W = lambda p, q: p[0] * q[1] - p[1] * q[0]
    assert W((1, 2), (3, 1)) == -5
    assert W((2, -1), (-4, 2)) == 0


def test_A2_bounds():
    assert bound(x**2 - 9, 0) == 3
    assert bound(x**2 + 4, 0) == 2
    assert bound(x**2 + 2 * x + 2, 0) == sp.sqrt(2)
    assert bound(sp.Integer(1) + 0 * x, 0) == sp.oo


def test_A3_ivp_from_y1_y2():
    cs = ivp_series(1, x, 1, 2, -1)
    assert cs[:6] == [2, -1, -1, Q_(1, 3), Q_(1, 4), -Q_(1, 15)]
    y1, y2 = ivp_series(1, x, 1, 1, 0), ivp_series(1, x, 1, 0, 1)
    assert cs == [2 * u - v for u, v in zip(y1, y2)]


def test_A4_derivatives():
    cs = ivp_series(1, 0, -sp.exp(x), 1, 0)
    assert [sp.factorial(k) * cs[k] for k in range(4)] == [1, 0, 1, 1]
    assert cs[:4] == [1, 0, Q_(1, 2), Q_(1, 6)]


def test_B1_bounds_three_centers():
    P = x**2 - 4 * x + 13
    assert set(sp.solve(P.subs(x, z), z)) == {2 + 3 * sp.I, 2 - 3 * sp.I}
    assert bound(P, 0) == sp.sqrt(13)
    assert bound(P, 2) == 3
    assert bound(P, -2) == 5


def test_B2_complex_roots_win():
    P = 1 + x**3
    assert bound(P, 0) == 1
    assert bound(P, 1) == 1
    # about 1 the complex zeros are nearer than the real zero -1 (distance 2);
    # about -3 the real zero is nearer (2 < sqrt(7))
    assert sp.Abs(1 - (Q_(1, 2) + sp.sqrt(3) * sp.I / 2)) == 1
    assert sp.Abs(-3 - (Q_(1, 2) + sp.sqrt(3) * sp.I / 2)) == sp.sqrt(13)
    assert bound(P, -3) == 2


def test_B3_ivp():
    check_recurrence(1, -x, 2, lambda a, n: (n + 2) * (n + 1) * a[n + 2] - (n - 2) * a[n])
    cs = ivp_series(1, -x, 2, 1, 1)
    assert cs[:8] == [1, 1, -1, -Q_(1, 6), 0, -Q_(1, 120), 0, -Q_(1, 1680)]
    assert solves(1, -x, 2, 1 - x**2)


def test_B4_cos_coefficient():
    cs = ivp_series(1, 0, sp.cos(x), 1, 0)
    assert cs[:5] == [1, 0, -Q_(1, 2), 0, Q_(1, 12)]


def test_B5_bounds_for_ch21():
    assert bound(sp.Integer(1) + 0 * x, 1) == sp.oo  # y'' - (x-1) y = 0
    assert bound(x, 1) == 1  # x y'' + y = 0 about 1


def test_C1_four_minus_x2():
    P, Q, R = 4 - x**2, 0, 2
    check_recurrence(P, Q, R,
                     lambda a, n: 4 * (n + 2) * (n + 1) * a[n + 2] - (n - 2) * (n + 1) * a[n])
    assert bound(P, 0) == 2
    even = ivp_series(P, Q, R, 1, 0)
    assert even == taylor(1 - x**2 / 4)
    odd = ivp_series(P, Q, R, 0, 1)
    assert odd[:8] == [0, 1, 0, -Q_(1, 12), 0, -Q_(1, 240), 0, -Q_(1, 2240)]
    y2 = x / 2 + (4 - x**2) / 8 * sp.log((2 + x) / (2 - x))
    assert solves(P, Q, R, y2)
    assert taylor(y2) == odd
    # ratio of consecutive odd coefficients -> 1/4, so radius exactly 2
    k = sp.symbols("k", positive=True)
    assert sp.limit((k - 2) / (4 * (k + 2)), k, sp.oo) == Q_(1, 4)
    # IVP (c)
    assert ivp_series(P, Q, R, 2, 0) == taylor(2 - x**2 / 2)


def test_C2_log_coefficient():
    cs = ivp_series(1, 0, sp.log(x), 1, 0, x0=1)
    assert cs[:5] == [1, 0, 0, -Q_(1, 6), Q_(1, 24)]
    # ln x about 1 has radius 1 (singular at 0)
    assert taylor(sp.log(x), x0=1, upto=6) == [0, 1, -Q_(1, 2), Q_(1, 3), -Q_(1, 4), Q_(1, 5)]


def test_C3_lower_bound_only():
    assert bound(x**2 + 1, 0) == 1
    assert solves(1 + x**2, 0, -2, 1 + x**2)  # radius infinity, bound 1
    assert bound(x - 5, 0) == 5


def test_C4_shift_to_example_21_4():
    P = x**2 + 2 * x + 2
    assert solves(P, 0, -2, P)
    y2 = ((x + 1) + P * sp.atan(x + 1)) / 2
    assert solves(P, 0, -2, y2)
    assert bound(P, 0) == sp.sqrt(2)
    assert bound(P, -1) == 1
    # IVP y(0) = 2, y'(0) = 2 is exactly P
    assert ivp_series(P, 0, -2, 2, 2) == taylor(P)


def test_D1_abel_series():
    y1 = poly(ivp_series(1, x, 1, 1, 0, upto=12))
    y2 = poly(ivp_series(1, x, 1, 0, 1, upto=12))
    assert wronskian_series(y1, y2, 10) == poly(taylor(sp.exp(-(x**2) / 2), upto=10))
    # the low-order hand computation
    assert wronskian_series(1 - x**2 / 2, x - x**3 / 3, 3) == 1 - x**2 / 2


def test_D2_non_polynomial_bounds():
    assert sp.cos(sp.pi / 2) == 0  # tan x blows up at +-pi/2
    assert sp.simplify(1 + sp.exp(sp.I * sp.pi)) == 0  # 1 + e^z = 0 at z = i pi
    # all zeros of 1 + e^z are z = i pi (2k + 1); the nearest to 0 have modulus pi
    zeros = [sp.I * sp.pi * (2 * k + 1) for k in range(-4, 4)]
    assert all(sp.simplify(1 + sp.exp(w)) == 0 for w in zeros)
    assert min(sp.Abs(w) for w in zeros) == sp.pi
    # e^x and sin x are entire, so e^x y'' + (sin x) y = 0 has q = e^{-x} sin x entire
    assert sp.simplify(sp.exp(-x) * sp.sin(x) - sp.sin(x) / sp.exp(x)) == 0


def test_D3_leibniz_recovers_recurrence():
    cs = ivp_series(1, 0, -2 * x, 3, -2, upto=14)
    d = [sp.factorial(k) * c for k, c in enumerate(cs)]
    assert d[2] == 0
    for n in range(1, 12):
        assert d[n + 2] == 2 * n * d[n - 1]
