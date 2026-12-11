"""Checks for Chapter 20: Power Series Review.

Covers every worked example in notes/4-power-series/20-power-series.md and
every problem in practice/4-power-series/20-power-series.md.
"""

import sympy as sp

x = sp.symbols("x", real=True)
n = sp.symbols("n", integer=True, nonnegative=True)
k = sp.symbols("k", integer=True, nonnegative=True)
N = 12  # number of coefficients compared in truncated checks


def radius(coeff):
    """1 / limsup |a_n|^(1/n) via the ratio |a_n / a_{n+1}|, as a limit in n."""
    return sp.limit(sp.Abs(coeff / coeff.subs(n, n + 1)), n, sp.oo)


def series_coeffs(f, order=N):
    s = sp.series(f, x, 0, order).removeO()
    return [s.coeff(x, j) for j in range(order)]


def converges(term):
    return sp.Sum(term, (n, 1, sp.oo)).is_convergent()


# ---------------------------------------------------------------- examples


def test_example_20_1_ratio():
    assert radius(n / 3**n) == 3
    # endpoints: |n (+-1)^n| does not go to 0
    assert sp.limit(n, n, sp.oo) == sp.oo


def test_example_20_2_centered():
    assert radius(1 / (n * 4**n)) == 4
    assert not converges(1 / n)  # x = 6
    assert converges((-1) ** n / n)  # x = -2


def test_example_20_3_extremes():
    assert radius(1 / sp.factorial(n)) == sp.oo
    assert radius(sp.factorial(n)) == 0


def test_example_20_4_geometric_substitution():
    c = series_coeffs(1 / (1 + x**2))
    assert c == [(-1) ** (j // 2) if j % 2 == 0 else 0 for j in range(N)]
    assert sp.solve(1 + x**2, x) == []  # no real singularity
    assert set(sp.solve(1 + sp.Symbol("z") ** 2)) == {sp.I, -sp.I}


def test_example_20_5_termwise_derivative():
    a = [1 / sp.factorial(j) for j in range(N)]
    y = sum(a[j] * x**j for j in range(N))
    dy = sum(j * a[j] * x ** (j - 1) for j in range(1, N))
    assert sp.expand(sp.diff(y, x) - dy) == 0
    # e^x: derivative series equals the series itself up to the truncation
    assert sp.expand(dy - (y - a[N - 1] * x ** (N - 1))) == 0


def test_example_20_6_shift():
    a = sp.IndexedBase("a")
    lhs = sum(m * (m - 1) * a[m] * x ** (m - 2) for m in range(2, 10))
    rhs = sum((m + 2) * (m + 1) * a[m + 2] * x**m for m in range(0, 8))
    assert sp.expand(lhs - rhs) == 0


def combine_check(op, coeff_rule, terms=10):
    """Apply op to a generic truncated series and compare low coefficients."""
    a = sp.symbols(f"a0:{terms + 4}")
    y = sum(a[j] * x**j for j in range(terms + 4))
    expr = sp.expand(op(y))
    for m in range(terms):
        assert sp.expand(expr.coeff(x, m) - coeff_rule(a, m)) == 0, m


def test_example_20_7_combine_no_leftover():
    combine_check(lambda y: sp.diff(y, x, 2) + x * sp.diff(y, x) + y,
                  lambda a, m: (m + 2) * (m + 1) * a[m + 2] + (m + 1) * a[m])


def test_example_20_8_combine_leftover():
    def rule(a, m):
        if m < 2:
            return (m + 2) * (m + 1) * a[m + 2]
        return (m + 2) * (m + 1) * a[m + 2] + a[m - 2]
    combine_check(lambda y: sp.diff(y, x, 2) + x**2 * y, rule)


def test_example_20_9_identity_principle():
    # a_{n+1} = a_n / (n + 1) gives a_n = a_0 / n!
    a = [sp.Integer(1)]
    for j in range(N - 1):
        a.append(a[j] / (j + 1))
    assert a == [1 / sp.factorial(j) for j in range(N)]


def test_figure_partial_sums():
    S10 = sum((-1) ** j * x ** (2 * j) for j in range(6))
    assert abs(float(S10.subs(x, 0.5)) - 1 / 1.25) < 1e-3
    assert abs(float(S10.subs(x, 1.2))) > 3  # far from 1 / (1 + 1.44)


# ---------------------------------------------------------------- practice


def test_A1():
    assert radius(1 / (n + 1)) == 1
    assert radius((-2) ** n) == sp.Rational(1, 2)
    assert radius(1 / (2**n * sp.factorial(n))) == sp.oo


def test_A2():
    c = series_coeffs(sp.exp(-(x**2)))
    expected = [((-1) ** (j // 2) / sp.factorial(j // 2)) if j % 2 == 0 else 0 for j in range(N)]
    assert c == expected


def test_A3_A4_shifts():
    a = sp.IndexedBase("a")
    lhs = sum(m * a[m] * x ** (m - 1) for m in range(1, 10))
    rhs = sum((m + 1) * a[m + 1] * x**m for m in range(0, 9))
    assert sp.expand(lhs - rhs) == 0
    lhs = sum(a[m] * x ** (m + 2) for m in range(0, 10))
    rhs = sum(a[m - 2] * x**m for m in range(2, 12))
    assert sp.expand(lhs - rhs) == 0


def test_B1():
    assert radius(1 / (n**2 * 2**n)) == 2
    assert converges(1 / n**2) and converges((-1) ** n / n**2)


def test_B2():
    assert radius(1 / sp.sqrt(n)) == 1
    assert not converges(1 / sp.sqrt(n))  # x = 4
    assert converges((-1) ** n / sp.sqrt(n))  # x = 2


def test_B3():
    combine_check(lambda y: sp.diff(y, x, 2) - y,
                  lambda a, m: (m + 2) * (m + 1) * a[m + 2] - a[m])


def test_B4():
    combine_check(lambda y: sp.diff(y, x, 2) - x * sp.diff(y, x) + 3 * y,
                  lambda a, m: (m + 2) * (m + 1) * a[m + 2] + (3 - m) * a[m])


def test_B5():
    def rule(a, m):
        if m == 0:
            return a[1]
        return (m + 1) * a[m + 1] - 2 * a[m - 1]
    combine_check(lambda y: sp.diff(y, x) - 2 * x * y, rule)
    c = series_coeffs(sp.exp(x**2))
    a = [sp.Integer(1), sp.Integer(0)]
    for m in range(1, N - 1):
        a.append(2 * a[m - 1] / (m + 1))
    assert a == c


def test_C1():
    combine_check(lambda y: (1 + x**2) * sp.diff(y, x, 2) + 2 * x * sp.diff(y, x) - 2 * y,
                  lambda a, m: (m + 2) * (m + 1) * a[m + 2] + (m + 2) * (m - 1) * a[m])
    # odd solution: y = x; even solution: 1 + x arctan x
    for y in (x, 1 + x * sp.atan(x)):
        res = (1 + x**2) * sp.diff(y, x, 2) + 2 * x * sp.diff(y, x) - 2 * y
        assert sp.simplify(res) == 0
    c = series_coeffs(1 + x * sp.atan(x))
    a = [sp.Integer(1), sp.Integer(0)]
    for m in range(0, N - 2):
        a.append(-sp.Rational(m - 1, m + 1) * a[m])
    assert a[:N] == c
    assert c[:8] == [1, 0, 1, 0, -sp.Rational(1, 3), 0, sp.Rational(1, 5), 0]


def test_C2_spot_error():
    a = sp.IndexedBase("a")
    lhs = sum(m * (m - 1) * a[m] * x ** (m - 2) for m in range(2, 10))
    wrong = sum(m * (m - 1) * a[m] * x**m for m in range(0, 8))
    assert sp.expand(lhs - wrong) != 0


def test_C3():
    c = series_coeffs(sp.log(1 + x))
    assert c == [0] + [(-1) ** (j + 1) * sp.Rational(1, j) for j in range(1, N)]
    assert radius((-1) ** (n + 1) / (n + 1)) == 1
    assert sp.Sum((-1) ** (n + 1) / n, (n, 1, sp.oo)).doit() == sp.log(2)


def test_C4():
    c = series_coeffs(sp.exp(x) * sp.sin(x), 6)
    assert c == [0, 1, 1, sp.Rational(1, 3), 0, -sp.Rational(1, 30)]


def test_D2():
    assert sp.limit(sp.Abs((x**2 / 4)), x, 2) == 1
    # every-other-term series: |x^2 / 4| < 1 iff |x| < 2
    assert sp.solve(sp.Eq(x**2, 4), x) == [-2, 2]


def test_D3_cosine():
    terms = 8
    y = sum((-1) ** j * x ** (2 * j) / sp.factorial(2 * j) for j in range(terms))
    # y'' + y leaves only the truncation tail
    tail = (-1) ** (terms - 1) * x ** (2 * terms - 2) / sp.factorial(2 * terms - 2)
    assert sp.expand(sp.diff(y, x, 2) + y - tail) == 0
    assert series_coeffs(sp.cos(x)) == [sp.expand(y).coeff(x, j) for j in range(N)]
