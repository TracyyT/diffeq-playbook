"""Checks for Chapter 13: Variation of Parameters.

Covers every worked example in notes/2-second-order/13-variation-of-parameters.md
and every problem in practice/2-second-order/13-variation-of-parameters.md.
"""

import sympy as sp

t = sp.symbols("t", positive=True)
s = sp.symbols("s", positive=True)
c1, c2 = sp.symbols("c1 c2")
ex, sin, cos, log = sp.exp, sp.sin, sp.cos, sp.log
R = sp.Rational


def wronskian(y1, y2):
    return sp.simplify(y1 * sp.diff(y2, t) - sp.diff(y1, t) * y2)


def vp(y1, y2, g):
    """Return (u1', u2') for standard-form right side g."""
    W = wronskian(y1, y2)
    return sp.simplify(-y2 * g / W), sp.simplify(y1 * g / W)


def residual(P, Q, Rr, y, g):
    return sp.simplify(P * sp.diff(y, t, 2) + Q * sp.diff(y, t) + Rr * y - g)


def same(a, b):
    return sp.simplify(a - b) == 0


def check_antiderivative(u, du):
    assert same(sp.diff(u, t), du), f"d/dt {u} != {du}"


def fit(y1, y2, Y, t0, y0, dy0):
    y = c1 * y1 + c2 * y2 + Y
    return sp.solve([y.subs(t, t0) - y0, sp.diff(y, t).subs(t, t0) - dy0], [c1, c2], dict=True)


# ---------------------------------------------------------------- examples


def test_example_13_1_compare():
    y1, y2, g = ex(t), ex(-t), 2 * ex(t)
    assert wronskian(y1, y2) == -2
    du1, du2 = vp(y1, y2, g)
    assert same(du1, 1) and same(du2, -ex(2 * t))
    u1, u2 = t, -ex(2 * t) / 2
    Y = u1 * y1 + u2 * y2
    assert same(Y, t * ex(t) - ex(t) / 2)
    assert residual(1, 0, -1, t * ex(t), g) == 0


def test_example_13_2_secant():
    y1, y2, g = cos(3 * t), sin(3 * t), 9 / cos(3 * t)
    assert wronskian(y1, y2) == 3
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -3 * sp.tan(3 * t)) and same(du2, 3)
    u1 = log(cos(3 * t))
    check_antiderivative(u1, du1)
    Y = cos(3 * t) * log(cos(3 * t)) + 3 * t * sin(3 * t)
    assert residual(1, 0, 9, Y, g) == 0
    assert Y.subs(t, 0) == 0 and sp.diff(Y, t).subs(t, 0) == 0
    # bounded at the ends of (-pi/6, pi/6) even though g blows up there
    assert same(sp.limit(Y, t, sp.pi / 6, "-"), sp.pi / 2)


def test_example_13_3_repeated():
    y1, y2, g = ex(-2 * t), t * ex(-2 * t), ex(-2 * t) / t**2
    assert same(wronskian(y1, y2), ex(-4 * t))
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -1 / t) and same(du2, t**-2)
    Y = -log(t) * y1 + (-1 / t) * y2
    assert same(Y, -ex(-2 * t) * log(t) - ex(-2 * t))
    assert residual(1, 4, 4, -ex(-2 * t) * log(t), g) == 0


def test_example_13_4_variable_coefficients():
    y1, y2 = t**2, t**2 * log(t)
    g = 1  # t^2 on the right, divided by t^2
    assert same(wronskian(y1, y2), t**3)
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -log(t) / t) and same(du2, 1 / t)
    u1, u2 = -log(t) ** 2 / 2, log(t)
    check_antiderivative(u1, du1)
    Y = sp.simplify(u1 * y1 + u2 * y2)
    assert same(Y, t**2 * log(t) ** 2 / 2)
    assert residual(t**2, -3 * t, 4, Y, t**2) == 0


def test_definite_integral_form():
    # Y(t) = int_0^t sinh(t - s) g(s) ds for y'' - y = g; here g = s
    Y = sp.integrate(sp.sinh(t - s) * s, (s, 0, t))
    assert same(Y, sp.sinh(t) - t)
    assert residual(1, 0, -1, Y, t) == 0


# ---------------------------------------------------------------- practice


def test_A2():
    y1, y2 = ex(t), ex(2 * t)
    assert same(wronskian(y1, y2), ex(3 * t))
    gg = sp.Function("g")(t)
    du1, du2 = vp(y1, y2, gg)
    assert same(du1, -ex(-t) * gg) and same(du2, ex(-2 * t) * gg)


def test_A3():
    y1, y2, g = sp.Integer(1), t, 6 * t
    assert wronskian(y1, y2) == 1
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -6 * t**2) and same(du2, 6 * t)
    Y = -2 * t**3 * y1 + 3 * t**2 * y2
    assert same(Y, t**3) and residual(1, 0, 0, Y, g) == 0


def test_B1():
    y1, y2, g = cos(2 * t), sin(2 * t), 4 / sin(2 * t)
    assert wronskian(y1, y2) == 2
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -2) and same(du2, 2 * cos(2 * t) / sin(2 * t))
    check_antiderivative(log(sin(2 * t)), du2)
    Y = -2 * t * cos(2 * t) + sin(2 * t) * log(sin(2 * t))
    assert residual(1, 0, 4, Y, g) == 0


def test_B2():
    y1, y2, g = ex(t), ex(2 * t), ex(3 * t) / (1 + ex(t))
    du1, du2 = vp(y1, y2, g)
    u1 = -ex(t) + log(1 + ex(t))
    u2 = log(1 + ex(t))
    check_antiderivative(u1, du1)
    check_antiderivative(u2, du2)
    assert same(u1 * y1 + u2 * y2, -ex(2 * t) + (ex(t) + ex(2 * t)) * log(1 + ex(t)))
    Y = (ex(t) + ex(2 * t)) * log(1 + ex(t))
    assert residual(1, -3, 2, Y, g) == 0


def test_B3():
    y1, y2, g = ex(-t), t * ex(-t), ex(-t) * log(t)
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -t * log(t)) and same(du2, log(t))
    u1 = -(t**2 * log(t) / 2 - t**2 / 4)
    u2 = t * log(t) - t
    check_antiderivative(u1, du1)
    check_antiderivative(u2, du2)
    Y = t**2 / 4 * (2 * log(t) - 3) * ex(-t)
    assert same(u1 * y1 + u2 * y2, Y)
    assert residual(1, 2, 1, Y, g) == 0


def test_B4():
    y1, y2 = t**2, 1 / t
    for y in (y1, y2):
        assert residual(t**2, 0, -2, y, 0) == 0
    assert wronskian(y1, y2) == -3
    du1, du2 = vp(y1, y2, 3 / t)  # standard form: 3t / t^2
    assert same(du1, t**-2) and same(du2, -t)
    Y = (-1 / t) * y1 + (-t**2 / 2) * y2
    assert same(Y, -R(3, 2) * t)
    assert residual(t**2, 0, -2, Y, 3 * t) == 0


def test_B5():
    y1, y2, g = ex(t), t * ex(t), ex(t) / t
    du1, du2 = vp(y1, y2, g)
    assert same(du1, -1) and same(du2, 1 / t)
    Y = t * ex(t) * log(t)
    assert residual(1, -2, 1, Y, g) == 0
    assert fit(y1, y2, Y, 1, 0, 0) == [{c1: 1, c2: -1}]


def test_C1():
    y1, y2 = ex(-t), t - 1
    assert same(wronskian(y1, y2), t * ex(-t))
    du1, du2 = vp(y1, y2, t)  # t^2 on the right, divided by t
    assert same(du1, -(t - 1) * ex(t)) and same(du2, 1)
    check_antiderivative(-(t - 2) * ex(t), du1)
    Y = sp.expand(-(t - 2) * ex(t) * y1 + t * y2)
    assert same(Y, t**2 - 2 * t + 2)
    assert residual(t, t - 1, -1, Y, t**2) == 0


def test_C2():
    y1, y2, g = ex(2 * t), ex(-t), 3 * ex(-t)
    assert same(wronskian(y1, y2), -3 * ex(t))
    du1, du2 = vp(y1, y2, g)
    assert same(du1, ex(-3 * t)) and same(du2, -1)
    Y = (-ex(-3 * t) / 3) * y1 + (-t) * y2
    assert same(Y, -ex(-t) / 3 - t * ex(-t))
    assert residual(1, -1, -2, -t * ex(-t), g) == 0


def test_C3_spot_error():
    y1, y2 = t**2, 1 / t
    # wrong: g taken as 2t^4 instead of 2t^4 / t^2
    du1, du2 = vp(y1, y2, 2 * t**4)
    wrong = sp.integrate(du1, t) * y1 + sp.integrate(du2, t) * y2
    assert same(wrong, t**6 / 14)
    assert residual(t**2, 0, -2, wrong, 2 * t**4) != 0
    du1, du2 = vp(y1, y2, 2 * t**2)
    right = sp.integrate(du1, t) * y1 + sp.integrate(du2, t) * y2
    assert same(right, t**4 / 5)
    assert residual(t**2, 0, -2, right, 2 * t**4) == 0


def test_C4_sinh_kernel():
    y1, y2 = ex(t), ex(-t)
    W = wronskian(y1, y2)
    # Y = -y1 int y2 g / W + y2 int y1 g / W; pull the t-factors inside the integral
    lhs = sp.simplify((-y1 * y2.subs(t, s) / W + y2 * y1.subs(t, s) / W).rewrite(sp.exp))
    assert same(lhs, sp.sinh(t - s).rewrite(sp.exp))
    # concrete check with g = e^{2s}
    Yc = sp.integrate(sp.sinh(t - s) * ex(2 * s), (s, 0, t))
    assert residual(1, 0, -1, Yc, ex(2 * t)) == 0
    assert same(Yc.subs(t, 0), 0) and same(sp.diff(Yc, t).subs(t, 0), 0)
    assert same(Yc, ex(2 * t) / 3 - ex(t) / 2 + ex(-t) / 6)
    assert residual(1, 0, -1, ex(2 * t) / 3, ex(2 * t)) == 0  # undetermined coefficients


def test_D3_sine_kernel():
    w = sp.symbols("omega", positive=True)
    y1, y2 = cos(w * t), sin(w * t)
    assert same(wronskian(y1, y2), w)
    lhs = sp.simplify(-y1 * y2.subs(t, s) / w + y2 * y1.subs(t, s) / w)
    assert same(lhs, sin(w * (t - s)) / w)
    # concrete: g = 1 gives (1 - cos wt) / w^2
    Yc = sp.integrate(sin(w * (t - s)) / w, (s, 0, t))
    assert same(Yc, (1 - cos(w * t)) / w**2)
    assert residual(1, 0, w**2, Yc, 1) == 0
