"""Checks for Chapter 10: The Wronskian and Fundamental Sets of Solutions.

Covers every worked example in notes/2-second-order/10-wronskian.md and
every problem in practice/2-second-order/10-wronskian.md.
"""

import sympy as sp

from helpers import t

tp = sp.symbols("tp", positive=True)  # for equations posed on t > 0
c1, c2, C = sp.symbols("c1 c2 C")
ex, sin, cos, log = sp.exp, sp.sin, sp.cos, sp.log
R = sp.Rational


def wronskian(y1, y2, var=t):
    return sp.simplify(y1 * sp.diff(y2, var) - sp.diff(y1, var) * y2)


def residual(P, Q, Rr, y, var=t):
    """P y'' + Q y' + R y for the given y."""
    return sp.simplify(P * sp.diff(y, var, 2) + Q * sp.diff(y, var) + Rr * y)


def abel(p, var=t):
    """W = C exp(-integral of p)."""
    return C * ex(-sp.integrate(p, var))


def fit(y1, y2, t0, y0, dy0, var=t):
    """Solve c1 y1 + c2 y2 = y0, (c1 y1 + c2 y2)' = dy0 at t0."""
    y = c1 * y1 + c2 * y2
    sol = sp.solve([y.subs(var, t0) - y0, sp.diff(y, var).subs(var, t0) - dy0], [c1, c2], dict=True)
    return sol


def bad_set(expr_list, var, interval):
    """True if every expression is defined and finite at sample points of the interval."""
    lo, hi = interval
    pts = [lo + (hi - lo) * k / 10 for k in range(1, 10)]
    for e in expr_list:
        for p in pts:
            v = complex(sp.N(e.subs(var, p)))
            if v != v or abs(v) == float("inf"):  # nan or inf
                return True
    return False


# ---------------------------------------------------------------- examples


def test_example_10_1_interval():
    P, Q, Rr, g = t - 3, log(t), ex(t), 1 / (t - 5)
    # divided form: p = Q/P, q = R/P, g/P; trouble at t <= 0, t = 3, t = 5
    assert sp.solve(P, t) == [3]
    assert sp.solve(1 / g, t) == [5]
    # continuous on each claimed interval
    for interval in ((0, 3), (3, 5), (5, 9)):
        assert not bad_set([Q / P, Rr / P, g / P], t, interval)


def test_example_10_2_wronskians():
    assert sp.simplify(wronskian(ex(2 * t), ex(-t)) + 3 * ex(t)) == 0
    assert wronskian(cos(3 * t), sin(3 * t)) == 3
    assert sp.simplify(wronskian(ex(2 * t), t * ex(2 * t)) - ex(4 * t)) == 0


def test_example_10_3_euler_equation():
    y1, y2 = tp**2, tp**-2
    for y in (y1, y2):
        assert residual(tp**2, tp, -4, y, tp) == 0
    assert sp.simplify(wronskian(y1, y2, tp) + 4 / tp) == 0
    assert fit(y1, y2, 1, 3, 2, tp) == [{c1: 2, c2: 1}]
    y = 2 * tp**2 + tp**-2
    assert residual(tp**2, tp, -4, y, tp) == 0


def test_example_10_4_dependent_pair():
    y1, y2 = ex(t), 3 * ex(t)
    assert wronskian(y1, y2) == 0
    assert fit(y1, y2, 0, 1, 0) == []  # c1 + 3c2 = 1 and c1 + 3c2 = 0: no solution
    y = sp.cosh(t)  # the actual solution of that IVP
    assert residual(1, 0, -1, y) == 0 and y.subs(t, 0) == 1 and sp.diff(y, t).subs(t, 0) == 0
    # the system matrix has determinant W(t0)
    M = sp.Matrix([[y1, y2], [sp.diff(y1, t), sp.diff(y2, t)]])
    assert sp.simplify(M.det() - wronskian(y1, y2)) == 0


def test_example_10_5_abel():
    W = abel(1 / tp, tp)  # t^2 y'' + t y' - 4y: p = 1/t
    assert sp.simplify(W - C / tp) == 0
    assert sp.simplify(W.subs(C, -4) - wronskian(tp**2, tp**-2, tp)) == 0


def test_figure_areas():
    # state vectors at t0 = 0 for e^{2t}, e^{-t}: (1, 2) and (1, -1)
    assert sp.Matrix([[1, 1], [2, -1]]).det() == -3
    assert sp.Matrix([[1, 3], [1, 3]]).det() == 0


# ---------------------------------------------------------------- practice


def test_special_cases_constant_p():
    # e^{2t}, e^{-t} solve y'' - y' - 2y = 0 (p = -1): W = C e^{t}
    for y in (ex(2 * t), ex(-t)):
        assert residual(1, -1, -2, y) == 0
    assert sp.simplify(abel(-1).subs(C, -3) - wronskian(ex(2 * t), ex(-t))) == 0
    # cos 3t, sin 3t solve y'' + 9y = 0 (p = 0): W constant
    for y in (cos(3 * t), sin(3 * t)):
        assert residual(1, 0, 9, y) == 0


def test_A1():
    assert sp.simplify(wronskian(ex(3 * t), ex(-3 * t)) + 6) == 0


def test_A2():
    assert sp.simplify(wronskian(ex(t) * cos(2 * t), ex(t) * sin(2 * t)) - 2 * ex(2 * t)) == 0
    lam, mu = sp.symbols("lam mu", real=True)
    W = wronskian(ex(lam * t) * cos(mu * t), ex(lam * t) * sin(mu * t))
    assert sp.simplify(W - mu * ex(2 * lam * t)) == 0


def test_A3():
    assert sp.simplify(wronskian(tp, tp * log(tp), tp) - tp) == 0


def test_A4():
    assert sorted(sp.solve(t**2 - 9, t)) == [-3, 3]
    assert not bad_set([1 / (t**2 - 9), cos(t) / (t**2 - 9)], t, (-3, 3))


def test_B1():
    y1, y2 = ex(t), t * ex(t)
    for y in (y1, y2):
        assert residual(1, -2, 1, y) == 0
    assert sp.simplify(wronskian(y1, y2) - ex(2 * t)) == 0
    assert fit(y1, y2, 0, 1, 3) == [{c1: 1, c2: 2}]


def test_B2():
    y1, y2 = tp, tp**3
    for y in (y1, y2):
        assert residual(tp**2, -3 * tp, 3, y, tp) == 0
    assert sp.simplify(wronskian(y1, y2, tp) - 2 * tp**3) == 0
    assert fit(y1, y2, 1, 0, 4, tp) == [{c1: -2, c2: 2}]
    assert sp.simplify(abel(-3 / tp, tp) - C * tp**3) == 0


def test_B3():
    assert wronskian(ex(2 * t), 5 * ex(2 * t)) == 0
    assert residual(1, 0, -4, 5 * ex(2 * t)) == 0
    assert fit(ex(2 * t), 5 * ex(2 * t), 0, 0, 1) == []
    assert wronskian(ex(2 * t), ex(-2 * t)) == -4


def test_B4():
    assert sp.simplify(abel(2 / tp, tp) - C / tp**2) == 0
    assert sp.simplify(abel(sin(t)) - C * ex(cos(t))) == 0


def test_B5():
    P, Q, Rr = t + 1, -t, log(4 - t)
    assert sp.solve(P, t) == [-1] and sp.solve(4 - t, t) == [4]
    assert not bad_set([Q / P, Rr / P], t, (-1, 4))


def test_C1_C2():
    y1, y2 = cos(log(tp)), sin(log(tp))
    for y in (y1, y2):
        assert residual(tp**2, tp, 1, y, tp) == 0
    assert sp.simplify(wronskian(y1, y2, tp) - 1 / tp) == 0
    assert fit(y1, y2, 1, 2, -1, tp) == [{c1: 2, c2: -1}]
    assert sp.simplify(abel(1 / tp, tp) - C / tp) == 0


def test_C3():
    assert wronskian(ex(t), ex(t + 2)) == 0
    assert sp.simplify(ex(t + 2) - ex(2) * ex(t)) == 0
    assert residual(1, 0, -1, ex(t + 2)) == 0 and residual(1, 0, -1, ex(-t)) == 0


def test_C4():
    y1, y2 = tp, tp * log(tp)
    for y in (y1, y2):
        assert residual(tp**2, -tp, 1, y, tp) == 0
    assert sp.simplify(wronskian(y1, y2, tp) - tp) == 0
    assert sp.simplify(abel(-1 / tp, tp) - C * tp) == 0
    assert fit(y1, y2, 1, 1, 0, tp) == [{c1: 1, c2: -1}]


def test_D2_cubes():
    # t^3 and |t|^3: W = 0 on each side of 0, yet no single constant works on all of R
    for sign in (1, -1):
        y2 = sign * t**3
        assert wronskian(t**3, y2) == 0
    # if both solved y'' + p y' + q y = 0 with p, q continuous, then at t0 = 0
    # both would have y = y' = 0 there, forcing both to be the zero solution
    for y in (t**3, -(t**3)):
        assert y.subs(t, 0) == 0 and sp.diff(y, t).subs(t, 0) == 0
    # independence on R: k1 + k2 = 0 (t = 1) and -k1 + k2 = 0 (t = -1)
    k1, k2 = sp.symbols("k1 k2")
    g = sp.Abs(t) ** 3
    eqs = [(k1 * t**3 + k2 * g).subs(t, v) for v in (1, -1)]
    assert sp.solve(eqs, [k1, k2]) == {k1: 0, k2: 0}


def test_D3_abel_derivation():
    p, q = sp.Function("p")(t), sp.Function("q")(t)
    u, v = sp.Function("u")(t), sp.Function("v")(t)
    W = u * v.diff(t) - u.diff(t) * v
    dW = sp.diff(W, t).subs({u.diff(t, 2): -p * u.diff(t) - q * u,
                             v.diff(t, 2): -p * v.diff(t) - q * v})
    assert sp.simplify(dW + p * W) == 0
