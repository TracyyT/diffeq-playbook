"""Checks for Chapter 02: Direction Fields.

Covers the worked examples in notes/1-first-order/02-direction-fields.md, the
practice problems, and the student plotting tool visualizations/direction_field.py.
"""

import sys
from pathlib import Path

import numpy as np
import sympy as sp

from helpers import t

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "visualizations"))
from direction_field import rk4_curve, segment_directions  # noqa: E402

y, m, C = sp.symbols("y m C", real=True)
ex = sp.exp
d = lambda f: sp.diff(f, t)


def solves(rhs, sol):
    """sol(t) solves y' = rhs(t, y)."""
    return sp.simplify(d(sol) - rhs.subs(y, sol)) == 0


# symmetry tests on the slope function f(t, y)
def mirror_t_axis(f):  # picture symmetric under reflection y -> -y
    return sp.simplify(f.subs(y, -y) + f) == 0


def mirror_y_axis(f):  # picture symmetric under reflection t -> -t
    return sp.simplify(f.subs(t, -t) + f) == 0


def point_symmetric(f):  # picture symmetric under 180-degree rotation
    return sp.simplify(f.subs({t: -t, y: -y}, simultaneous=True) - f) == 0


# ---------------------------------------------------------------- examples


def test_example_2_1_autonomous():
    f = 2 - y
    assert sp.solve(f, y) == [2]
    assert solves(f, 2 + C * ex(-t))
    # slope independent of t
    assert not f.has(t)


def test_example_2_2_isoclines_and_line():
    f = 2 * t - y
    iso = sp.solve(sp.Eq(f, m), y)[0]
    assert sp.simplify(iso - (2 * t - m)) == 0
    assert solves(f, 2 * t - 2)
    assert solves(f, 2 * t - 2 + C * ex(-t))


def test_example_2_3_four_quadrants():
    f = t**2 - y**2
    assert set(sp.solve(f, y)) == {t, -t}
    assert point_symmetric(f)
    assert not mirror_y_axis(f) and not mirror_t_axis(f)
    # signs in the four regions cut by y = t and y = -t
    assert f.subs({t: 2, y: 0}) > 0 and f.subs({t: -2, y: 0}) > 0
    assert f.subs({t: 0, y: 2}) < 0 and f.subs({t: 0, y: -2}) < 0


def test_symmetry_rules_on_known_fields():
    assert mirror_y_axis(-t / y) and mirror_t_axis(-t / y)
    assert mirror_t_axis(t * y) and mirror_y_axis(t * y)
    assert not mirror_t_axis(2 - y)


# ---------------------------------------------------------------- the tool


def test_tool_unit_segments():
    T, Y = np.meshgrid(np.linspace(-2, 2, 5), np.linspace(-2, 2, 5))
    U, V = segment_directions(lambda t, y: t - 2 * y, T, Y)
    assert np.allclose(np.hypot(U, V), 1)
    assert np.allclose(V / U, T - 2 * Y)


def test_tool_vertical_where_undefined():
    T, Y = np.meshgrid(np.array([1.0]), np.array([0.0]))
    U, V = segment_directions(lambda t, y: -t / y, T, Y)
    assert U[0, 0] == 0 and V[0, 0] == 1


def test_tool_rk4_accuracy():
    ts, ys = rk4_curve(lambda t, y: 2 * t - y, 0.0, 0.0, 3.0)
    exact = 2 * ts - 2 + 2 * np.exp(-ts)
    assert np.max(np.abs(ys - exact)) < 1e-8
    ts, ys = rk4_curve(lambda t, y: 2 - y, 0.0, 5.0, -2.0)  # backward in time
    exact = 2 + 3 * np.exp(-ts)
    assert np.max(np.abs(ys - exact)) < 1e-6


def test_tool_stops_at_blowup():
    ts, ys = rk4_curve(lambda t, y: y**2, 0.0, 1.0, 2.0)
    assert ts[-1] < 1.01  # y = 1/(1-t) blows up at t = 1


# ---------------------------------------------------------------- practice


def test_A1():
    f = t - 2 * y
    pts = {(0, 0): 0, (1, 0): 1, (0, 1): -2, (-1, 2): -5}
    for (tv, yv), slope in pts.items():
        assert f.subs({t: tv, y: yv}) == slope


def test_A2():
    assert set(sp.solve((y - 1) * (y + 3), y)) == {1, -3}


def test_A3():
    f = t + 2 * y
    assert sp.simplify(sp.solve(sp.Eq(f, m), y)[0] - (m - t) / 2) == 0


def test_A4():
    f = t**2 - 4
    assert set(sp.solve(f, t)) == {-2, 2}
    assert solves(f, t**3 / 3 - 4 * t + C)


def test_B1():
    assert solves(3 - y, 3 + C * ex(-t))


def test_B2():
    assert solves(t - 3 * y, t / 3 - sp.Rational(1, 9))


def test_B3():
    f = -t / y
    for c in [1, 4, 9]:
        assert solves(f, sp.sqrt(c - t**2))
    assert mirror_y_axis(f) and mirror_t_axis(f)


def test_B4():
    f = y * (t - 1)
    assert solves(f, C * ex(t**2 / 2 - t))
    assert f.subs({t: 2, y: 1}) > 0 and f.subs({t: 0, y: 1}) < 0
    assert f.subs({t: 2, y: -1}) < 0 and f.subs({t: 0, y: -1}) > 0


def test_B5_runs():
    import matplotlib

    matplotlib.use("Agg")
    from direction_field import plot_direction_field

    ax = plot_direction_field(lambda t, y: np.sin(t) - y, initial_points=[(0, 1)])
    assert ax is not None
    # the common long-run curve is (sin t - cos t)/2, amplitude 1/sqrt(2)
    wave = (sp.sin(t) - sp.cos(t)) / 2
    assert sp.simplify(sp.diff(wave, t) - (sp.sin(t) - wave)) == 0
    assert solves(sp.sin(t) - y, wave + C * ex(-t))


def test_C1():
    f = t**2 + y**2 - 4
    assert point_symmetric(f)
    assert f.subs({t: 0, y: 0}) == -4
    assert f.subs({t: 3, y: 0}) > 0
    # solution through the origin: minimum on the circle, then blow-up near t = 3.4
    ts, ys = rk4_curve(lambda t, y: t**2 + y**2 - 4, 0.0, 0.0, 4.0, steps=4000)
    i = int(np.argmin(ys))
    assert abs(np.hypot(ts[i], ys[i]) - 2) < 1e-2 and abs(ts[i] - 0.94) < 0.01
    assert 3.3 < ts[-1] < 3.5  # integration stopped because the solution blew up


def test_C2():
    f = 1 - t * y
    assert point_symmetric(f)
    assert f.subs({t: 0, y: 5}) == 1
    # the solution through the origin is odd: check with a numerical solve
    ts, ys = rk4_curve(lambda t, y: 1 - t * y, 0.0, 0.0, 2.0)
    tb, yb = rk4_curve(lambda t, y: 1 - t * y, 0.0, 0.0, -2.0)
    assert np.allclose(ys, -yb, atol=1e-9)


def test_C3():
    for c1, c2 in [(1, 3), (-2, 5)]:
        a, b = 2 + c1 * ex(-t), 2 + c2 * ex(-t)
        assert sp.solve(sp.Eq(a, b), t) == []


def test_C5():
    a, b = sp.symbols("a b")
    line = a * t + b
    eqs = sp.Poly(sp.expand(d(line) - (line - 2 * t + 1)), t).all_coeffs()
    assert sp.solve(eqs, [a, b]) == {a: 2, b: 1}
    assert solves(y - 2 * t + 1, 2 * t + 1)


def test_D1():
    f = t**2 - y**2
    # if y(t) solves y' = f with point symmetry, so does -y(-t)
    ts, ys = rk4_curve(lambda t, y: t**2 - y**2, 0.0, 0.7, 1.5)
    tb, yb = rk4_curve(lambda t, y: t**2 - y**2, 0.0, -0.7, -1.5)
    assert np.allclose(ys, -yb, atol=1e-9)
    assert point_symmetric(f)


def test_D2():
    f = t + y
    assert solves(f, -t - 1)
    assert solves(f, -t - 1 + C * ex(t))
    # the isocline of slope m is y = m - t; it is a solution only when m = -1
    for mv in [-1, 0, 1, 2]:
        line = mv - t
        assert solves(f, line) == (mv == -1)
