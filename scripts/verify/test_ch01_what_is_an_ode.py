"""Checks for Chapter 01: What an ODE Is.

Covers every worked example in notes/1-first-order/01-what-is-an-ode.md and
every computational problem in practice/1-first-order/01-what-is-an-ode.md.
Classification answers are checked by a small helper that tests linearity
directly, rather than by trusting a table.
"""

import sympy as sp

from helpers import t

ex, cos, sin, log = sp.exp, sp.cos, sp.sin, sp.log
R = sp.Rational
C, k = sp.symbols("C k", real=True)


def ode(expr_builder, y):
    """expr_builder(y) returns LHS - RHS with y a SymPy expression in t."""
    return sp.simplify(expr_builder(y))


d = lambda f, n=1: sp.diff(f, t, n)


def is_linear(builder, order):
    """An ODE F(t, y, y', ...) = 0 is linear iff F is affine in (y, y', ...)."""
    ys = sp.symbols(f"y0:{order + 1}")
    F = builder(*ys)
    for a in ys:
        for b in ys:
            if sp.simplify(sp.diff(F, a, b)) != 0:
                return False
    return all(not sp.diff(F, a).has(*ys) for a in ys)


def is_autonomous(builder, order):
    ys = sp.symbols(f"y0:{order + 1}")
    return not builder(*ys).has(t)


def is_homogeneous(builder, order):
    ys = sp.symbols(f"y0:{order + 1}")
    F = builder(*ys)
    return sp.simplify(F.subs({y: 0 for y in ys})) == 0


# ---------------------------------------------------------------- examples


def test_example_1_2_verify():
    y = 3 * ex(2 * t) - ex(-t)
    assert ode(lambda y: d(y, 2) - d(y) - 2 * y, y) == 0


def test_example_1_3_interval():
    y = 1 / (1 - t)
    assert ode(lambda y: d(y) - y**2, y) == 0
    assert y.subs(t, 0) == 1
    assert sp.limit(y, t, 1, "-") == sp.oo


def test_example_1_4_find_r():
    r = sp.symbols("r")
    roots = sp.solve(r**2 + r - 6, r)
    assert set(roots) == {2, -3}
    for rv in roots:
        assert ode(lambda y: d(y, 2) + d(y) - 6 * y, ex(rv * t)) == 0


def test_example_1_5_direct_integration():
    y = 2 * t**3 - 4 * t + 5
    assert ode(lambda y: d(y) - (6 * t**2 - 4), y) == 0
    assert y.subs(t, 1) == 3


def test_example_1_6_exponential():
    y = C * ex(k * t)
    assert ode(lambda y: d(y) - k * y, y) == 0
    y = 50 * ex(-R(1, 5) * t)
    assert ode(lambda y: d(y) + R(1, 5) * y, y) == 0 and y.subs(t, 0) == 50


def test_example_1_7_affine():
    y = 3 - 2 * ex(2 * t)
    assert ode(lambda y: d(y) - (2 * y - 6), y) == 0 and y.subs(t, 0) == 1
    a, b, y0 = sp.symbols("a b y0", nonzero=True)
    y = b / a + (y0 - b / a) * ex(a * t)
    assert sp.simplify(d(y) - (a * y - b)) == 0 and sp.simplify(y.subs(t, 0) - y0) == 0


def test_example_1_8_classification():
    table = {
        # name: (builder(y, y', y'', ...), order, linear, homogeneous, autonomous)
        "a": (lambda y, y1, y2: t**2 * y2 + t * y1 - y, 2, True, True, False),
        "b": (lambda y, y1: y1 - y * (1 - y), 1, False, None, True),
        "c": (lambda y, y1, y2, y3: y3 + y - sin(t), 3, True, False, False),
        "d": (lambda y, y1: y1**2 + y - 1, 1, False, None, True),
        "e": (lambda y, y1, y2: y2 + sin(y), 2, False, None, True),
        "f": (lambda y, y1: y1 + ex(t) * y - 2, 1, True, False, False),
    }
    for name, (b, order, lin, hom, aut) in table.items():
        assert is_linear(b, order) == lin, name
        assert is_autonomous(b, order) == aut, name
        if lin:
            assert is_homogeneous(b, order) == hom, name


# ---------------------------------------------------------------- practice


def test_A1_to_A3_classification():
    assert is_linear(lambda y, y1, y2: y2 + 3 * y1 + 2 * y - ex(t), 2)
    assert not is_homogeneous(lambda y, y1, y2: y2 + 3 * y1 + 2 * y - ex(t), 2)
    assert not is_linear(lambda y, y1: y1 - (y**3 - y), 1)
    assert is_autonomous(lambda y, y1: y1 - (y**3 - y), 1)
    b = lambda y, y1, y2, y3: t * y3 - y1
    assert is_linear(b, 3) and is_homogeneous(b, 3) and not is_autonomous(b, 3)


def test_A4():
    assert ode(lambda y: d(y) + 3 * y, 4 * ex(-3 * t)) == 0


def test_A5():
    assert ode(lambda y: t * d(y) - 3 * y, t**3) == 0


def test_A6():
    assert ode(lambda y: d(y) - cos(t), sin(t) + C) == 0


def test_B1():
    y = 2 * cos(3 * t) - sin(3 * t)
    assert ode(lambda y: d(y, 2) + 9 * y, y) == 0
    assert y.subs(t, 0) == 2 and d(y).subs(t, 0) == -3


def test_B2():
    r = sp.symbols("r")
    assert set(sp.solve(r**2 - 4 * r + 3, r)) == {1, 3}


def test_B3():
    m = sp.symbols("m")
    assert set(sp.solve(m * (m - 1) - 2 * m + 2, m)) == {1, 2}
    for mv in [1, 2]:
        assert ode(lambda y: t**2 * d(y, 2) - 2 * t * d(y) + 2 * y, t**mv) == 0


def test_B4():
    y = -ex(-t) + t**2 + 4
    assert ode(lambda y: d(y) - (ex(-t) + 2 * t), y) == 0 and y.subs(t, 0) == 3


def test_B5():
    y = t**3 - 2 * t + 1
    assert ode(lambda y: d(y, 2) - 6 * t, y) == 0
    assert y.subs(t, 0) == 1 and d(y).subs(t, 0) == -2


def test_B6():
    y = 4 - 3 * ex(-3 * t)
    assert ode(lambda y: d(y) - (-3 * y + 12), y) == 0 and y.subs(t, 0) == 1


def test_C1():
    A = 20 - 20 * ex(-t / 4)
    assert ode(lambda y: d(y) - (5 - R(1, 4) * y), A) == 0 and A.subs(t, 0) == 0
    T = sp.solve(sp.Eq(A, 15), t)[0]
    assert sp.simplify(T - 4 * log(4)) == 0
    assert abs(float(T) - 5.545) < 1e-3


def test_C2():
    y = 1 / (2 - t)
    assert ode(lambda y: d(y) - y**2, y) == 0
    assert y.subs(t, 0) == R(1, 2) and y.subs(t, 3) == -1


def test_C3():
    y = sp.sqrt(25 - t**2)
    assert ode(lambda y: d(y) + t / y, y) == 0 and y.subs(t, 0) == 5
    # implicit differentiation of t^2 + y^2 = 25 gives y' = -t/y
    Y = sp.Function("Y")
    dy = sp.solve(sp.diff(t**2 + Y(t) ** 2 - 25, t), sp.diff(Y(t), t))[0]
    assert sp.simplify(dy + t / Y(t)) == 0


def test_C4_classification():
    cases = [
        (lambda y, y1, y2: y2 + t * y, 2, True, True, False),
        (lambda y, y1: y1 + y**2 - t, 1, False, None, False),
        (lambda y, y1, y2: y2 + 4 * y - 4, 2, True, False, True),
        (lambda y, y1: ex(t) * y1 - y, 1, True, True, False),
        (lambda y, y1, y2: y * y2 - 1, 2, False, None, True),
        (lambda y, y1, y2, y3, y4: y4 + y1, 4, True, True, True),
    ]
    for b, order, lin, hom, aut in cases:
        assert is_linear(b, order) == lin
        assert is_autonomous(b, order) == aut
        if lin:
            assert is_homogeneous(b, order) == hom


def test_C5():
    for kv in [-3, 0, 2]:
        assert ode(lambda y: d(y) - 2 * y, kv * ex(2 * t)) == 0


def test_D1():
    y = 1 / (1 - t)
    assert ode(lambda y: d(y) - y**2, y) == 0
    assert ode(lambda y: d(y) - y**2, 2 * y) != 0
    assert sp.simplify(d(2 * y) - (2 * y) ** 2 + 2 * y**2) == 0  # residual is -2y^2


def test_D2():
    y0 = sp.symbols("y0", positive=True)
    y = y0 / (1 - y0 * t)
    assert ode(lambda y: d(y) - y**2, y) == 0 and y.subs(t, 0) == y0
    assert sp.solve(1 - y0 * t, t) == [1 / y0]
    yn = sp.symbols("yn", negative=True)
    y = yn / (1 - yn * t)
    assert ode(lambda y: d(y) - y**2, y) == 0
    assert sp.solve(1 - yn * t, t) == [1 / yn]  # blow-up time is negative


def test_D3():
    # y = t|t| has y' = 2|t| for every t, including t = 0
    y = t * sp.Abs(t)
    for tv in [-2, -0.5, 0.5, 3]:
        assert abs(float(d(y).subs(t, tv)) - 2 * abs(tv)) < 1e-12
    h = sp.symbols("h", positive=True)
    right = sp.limit((y.subs(t, h) - 0) / h, h, 0)
    left = sp.limit((y.subs(t, -h) - 0) / (-h), h, 0)
    assert right == 0 and left == 0
