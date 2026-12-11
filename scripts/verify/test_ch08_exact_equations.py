"""Checks for Chapter 08: Exact Equations.

Covers every worked example in notes/1-first-order/08-exact-equations.md and
every problem in practice/1-first-order/08-exact-equations.md. Exactness is
checked with M_y = N_x, and every potential F is checked by F_x = M, F_y = N.
"""

import sympy as sp

x, y = sp.symbols("x y", real=True)
ex, ln, sin, cos, sqrt = sp.exp, sp.log, sp.sin, sp.cos, sp.sqrt


def exact(M, N):
    return sp.simplify(sp.diff(M, y) - sp.diff(N, x)) == 0


def potential_ok(M, N, F):
    return sp.simplify(sp.diff(F, x) - M) == 0 and sp.simplify(sp.diff(F, y) - N) == 0


def explicit_solves(M, N, yx):
    """y = yx(x) solves M + N y' = 0."""
    return sp.simplify((M + N * sp.diff(yx, x)).subs(y, yx)) == 0


# ---------------------------------------------------------------- examples


def test_example_8_1_given_potential():
    M, N = 2 * x * y + 3, x**2 - 4 * y
    assert potential_ok(M, N, x**2 * y + 3 * x - 2 * y**2)


def test_example_8_2():
    M, N = ex(x) * y + 2 * x, ex(x) + 3 * y**2
    assert exact(M, N)
    F = ex(x) * y + x**2 + y**3
    assert potential_ok(M, N, F) and F.subs({x: 0, y: 1}) == 2


def test_example_8_3():
    M, N = y * cos(x * y) + 1, x * cos(x * y) + 2 * y
    assert exact(M, N)
    F = sin(x * y) + x + y**2
    assert potential_ok(M, N, F) and F.subs({x: 0, y: 2}) == 4


def test_example_8_4_parameter():
    k = sp.symbols("k")
    M, N = k * x * y**2 + y, 2 * x**2 * y + x
    cond = sp.simplify(sp.diff(M, y) - sp.diff(N, x))
    assert sp.solve(cond, k) == [2]
    assert potential_ok(M.subs(k, 2), N, x**2 * y**2 + x * y)


def test_example_8_5_not_exact():
    assert not exact(2 * y + x, x + y)
    # separable equations are exact
    assert exact(x**2, -1 / y)


def test_example_8_6_explicit():
    M, N = 2 * x + y, x + 2 * y
    assert exact(M, N)
    F = x**2 + x * y + y**2
    assert potential_ok(M, N, F) and F.subs({x: 1, y: 1}) == 3
    sol = (-x + sqrt(12 - 3 * x**2)) / 2
    assert sp.simplify(F.subs(y, sol) - 3) == 0 and sol.subs(x, 1) == 1
    assert explicit_solves(M, N, sol)
    assert sp.solve(12 - 3 * x**2, x) == [-2, 2]
    # at x = +-2, N = x + 2y = 0 (vertical tangent)
    for xv in (-2, 2):
        assert sp.simplify(N.subs(y, sol).subs(x, xv)) == 0


# ---------------------------------------------------------------- practice


def test_A1():
    assert exact(3 * x**2 + y, x + 2 * y)
    assert not exact(y**2 + x, x * y)
    assert exact(cos(y), -x * sin(y) + 1)
    assert not exact(x - y, x + y)


def test_A2_A3():
    assert potential_ok(3 * x**2 + y, x + 2 * y, x**3 + x * y + y**2)
    assert potential_ok(cos(y), -x * sin(y) + 1, x * cos(y) + y)


def test_A4():
    M, N = -x, y**2
    assert exact(M, N) and potential_ok(M, N, -(x**2) / 2 + y**3 / 3)


def test_B1():
    M, N = 2 * x * y**3 + 1, 3 * x**2 * y**2 - 2
    F = x**2 * y**3 + x - 2 * y
    assert exact(M, N) and potential_ok(M, N, F) and F.subs({x: 1, y: 1}) == 0


def test_B2():
    M, N = ex(2 * y) + 2 * x, 2 * x * ex(2 * y) - 1
    F = x * ex(2 * y) + x**2 - y
    assert exact(M, N) and potential_ok(M, N, F) and F.subs({x: 0, y: 0}) == 0


def test_B3():
    b = sp.symbols("b")
    M, N = 3 * x**2 + b * x * y**2, 2 * x**2 * y + 4 * y**3
    assert sp.solve(sp.diff(M, y) - sp.diff(N, x), b) == [2]
    assert potential_ok(M.subs(b, 2), N, x**3 + x**2 * y**2 + y**4)


def test_B4():
    xp = sp.symbols("xp", positive=True)
    M, N = y / xp + 2 * xp, ln(xp) + 3
    assert sp.simplify(sp.diff(M, y) - sp.diff(N, xp)) == 0
    F = y * ln(xp) + xp**2 + 3 * y
    assert sp.simplify(sp.diff(F, xp) - M) == 0 and sp.simplify(sp.diff(F, y) - N) == 0
    assert F.subs({xp: 1, y: 2}) == 7
    sol = (7 - xp**2) / (ln(xp) + 3)
    assert sp.simplify((M + N * sp.diff(sol, xp)).subs(y, sol)) == 0
    assert sp.solve(ln(xp) + 3, xp) == [ex(-3)]


def test_B5():
    M, N = 1 + y * ex(x * y), x * ex(x * y) + 2 * y
    assert exact(M, N) and potential_ok(M, N, x + ex(x * y) + y**2)


def test_C1():
    M, N = 2 * x * cos(y) - 3, 2 * y - x**2 * sin(y)
    F = x**2 * cos(y) - 3 * x + y**2
    assert exact(M, N) and potential_ok(M, N, F) and F.subs({x: 1, y: 0}) == -2


def test_C2():
    M, N = 3 * x**2 + 2 * y, 2 * x + 2 * y
    F = x**3 + 2 * x * y + y**2
    assert exact(M, N) and potential_ok(M, N, F) and F.subs({x: 0, y: 1}) == 1
    sol = -x + sqrt(x**2 - x**3 + 1)
    assert explicit_solves(M, N, sol) and sol.subs(x, 0) == 1
    root = sp.nsolve(x**3 - x**2 - 1, x, 1.5)
    assert abs(float(root) - 1.4656) < 1e-4


def test_C3():
    M, N = 2 * x * y + 1, x**2 + 3
    assert exact(M, N)
    wrong = 2 * x**2 * y + x + 3 * y
    assert not potential_ok(M, N, wrong)
    assert potential_ok(M, N, x**2 * y + x + 3 * y)


def test_C4():
    M, N = y + x**2, -x
    assert not exact(M, N)
    C = sp.symbols("C")
    assert explicit_solves(M, N, x**2 + C * x)


def test_D3_integrating_factor():
    M, N = 2 * y, x
    assert not exact(M, N)
    assert exact(x * M, x * N) and potential_ok(x * M, x * N, x**2 * y)
