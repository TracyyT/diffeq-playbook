"""Checks for Chapter 23: Systems of ODEs and a Matrix Review.

Covers every worked example in notes/5-systems/23-systems.md and every
problem in practice/5-systems/23-systems.md.

Strategy: matrix facts are recomputed with SymPy; claimed solutions are
substituted into x' = A x (+ g); systems built from higher-order equations
are checked by substituting x = (y, y', ...) back in; elimination results
are checked against the general identity x1'' - tr(A) x1' + det(A) x1 = 0.
"""

import sympy as sp

t, lam = sp.symbols("t lambda")
R = sp.Rational
Mat = sp.Matrix


def solves(A, X, g=None):
    """Every column of X solves x' = A x + g."""
    g = sp.zeros(A.rows, 1) if g is None else g
    for j in range(X.cols):
        col = X[:, j]
        assert sp.simplify(col.diff(t) - A * col - g) == sp.zeros(A.rows, 1), j
    return True


def companion_ok(A, g, coeffs, rhs):
    """x = (y, y', ..., y^(n-1)) turns x' = A x + g into
    y^(n) + coeffs[n-1] y^(n-1) + ... + coeffs[0] y = rhs."""
    n = A.rows
    y = sp.Function("y")
    ders = [y(t).diff(t, k) for k in range(n + 1)]
    x = Mat(ders[:n])
    lhs = x.diff(t) - A * x - g
    # first n-1 rows are identities x_k' = x_{k+1}
    assert all(sp.simplify(lhs[k]) == 0 for k in range(n - 1))
    ode = ders[n] + sum(coeffs[k] * ders[k] for k in range(n)) - rhs
    return sp.simplify(lhs[n - 1] - ode) == 0


# ---------------------------------------------------------------- examples


TANK = Mat([[-R(1, 5), R(1, 10)], [R(1, 5), -R(3, 10)]])


def test_example_23_1_tanks():
    V1, V2 = 150, 100
    r_in, r12, r21, r_out = 20, 30, 10, 20
    assert r_in + r21 == r12 and r12 == r21 + r_out  # volumes stay constant
    A = Mat([[-R(r12, V1), R(r21, V2)], [R(r12, V1), -R(r21 + r_out, V2)]])
    assert A == TANK
    assert R(3) * r_in == 60  # brine 3 g/L at 20 L/min


def test_example_23_2_second_order():
    A = Mat([[0, 1], [-2, -3]])
    assert companion_ok(A, sp.zeros(2, 1), [2, 3], 0)


def test_example_23_3_third_order():
    A = Mat([[0, 1, 0], [0, 0, 1], [5, -1, 2]])
    g = Mat([0, 0, sp.sin(t)])
    assert companion_ok(A, g, [-5, 1, -2], sp.sin(t))


def test_example_23_4_inverse():
    A = Mat([[2, 1], [5, 3]])
    assert A.det() == 1
    assert A.inv() == Mat([[3, -1], [-5, 2]])
    assert A.inv() * Mat([4, 7]) == Mat([5, -6])
    assert A * Mat([5, -6]) == Mat([4, 7])


def test_example_23_5_singular():
    A = Mat([[2, -4], [-1, 2]])
    assert A.det() == 0
    assert A * Mat([2, 1]) == sp.zeros(2, 1)


def test_example_23_6_equilibrium():
    g = Mat([60, 0])
    assert TANK.det() == R(1, 25)
    assert TANK.inv() == Mat([[-R(15, 2), -R(5, 2)], [-5, -5]])
    xe = -TANK.inv() * g
    assert xe == Mat([450, 300])
    assert xe == 3 * Mat([150, 100])  # 3 g/L in both tanks
    assert TANK * xe + g == sp.zeros(2, 1)


SYS = Mat([[1, 2], [3, 2]])


def test_example_23_7_fundamental_set_and_ivp():
    X = Mat([[2 * sp.exp(4 * t), sp.exp(-t)], [3 * sp.exp(4 * t), -sp.exp(-t)]])
    assert solves(SYS, X)
    assert sp.simplify(X.det() + 5 * sp.exp(3 * t)) == 0
    c = X.subs(t, 0).solve(Mat([1, 4]))
    assert c == Mat([1, -1])
    # superposition: any combination solves
    c1, c2 = sp.symbols("c1 c2")
    assert solves(SYS, X * Mat([c1, c2]))


def test_example_23_8_elimination():
    x1 = sp.Function("x1")(t)
    x2 = (x1.diff(t) - x1) / 2  # from the first equation
    eq = sp.expand(x2.diff(t) - (3 * x1 + 2 * x2))
    target = (x1.diff(t, 2) - 3 * x1.diff(t) - 4 * x1) / 2
    assert sp.simplify(eq - target) == 0
    assert sp.factor((SYS - lam * sp.eye(2)).det()) == (lam - 4) * (lam + 1)
    # x2 recovered from x1 = c1 e^{4t} + c2 e^{-t}
    c1, c2 = sp.symbols("c1 c2")
    X1 = c1 * sp.exp(4 * t) + c2 * sp.exp(-t)
    X2 = sp.expand((X1.diff(t) - X1) / 2)
    assert sp.simplify(X2 - (R(3, 2) * c1 * sp.exp(4 * t) - c2 * sp.exp(-t))) == 0


def test_example_23_9_tank_solution():
    x = 100 * sp.exp(-t / 10) * Mat([1, 1]) + 50 * sp.exp(-2 * t / 5) * Mat([1, -2])
    assert solves(TANK, x)
    assert x.subs(t, 0) == Mat([150, 0])
    # tank 2 peaks when x2' = 0
    tp = sp.solve(sp.diff(x[1], t), t)
    assert len(tp) == 1 and sp.simplify(tp[0] - R(10, 3) * sp.log(4)) == 0
    assert sp.simplify(x[1].subs(t, tp[0]) - 100 * (4 ** R(-1, 3) - 4 ** R(-4, 3))) == 0


# ---------------------------------------------------------------- problems


def test_A1_matrix_form():
    x1, x2 = sp.symbols("x1 x2")
    A, g = Mat([[2, -1], [1, 3]]), Mat([t, 0])
    rhs = A * Mat([x1, x2]) + g
    assert rhs == Mat([2 * x1 - x2 + t, x1 + 3 * x2])


def test_A2_conversions():
    assert companion_ok(Mat([[0, 1], [-6, 5]]), sp.zeros(2, 1), [6, -5], 0)
    assert companion_ok(Mat([[0, 1], [1, -t]]), Mat([0, sp.cos(t)]), [-1, t], sp.cos(t))


def test_A3_matrix_arithmetic():
    A, B = Mat([[1, 2], [0, -1]]), Mat([[3, -1], [1, 4]])
    assert A * B == Mat([[5, 7], [-1, -4]])
    assert B * A == Mat([[3, 7], [1, -2]])
    assert A.det() == -1
    assert A.inv() == A


def test_A4_check_solution():
    A, v = Mat([[3, 1], [1, 3]]), Mat([1, -1])
    assert A * v == 2 * v
    assert solves(A, sp.exp(2 * t) * v)
    # and a non-solution, for contrast
    w = Mat([1, 2])
    assert A * w != 2 * w


def test_B1_elimination():
    A = Mat([[3, -2], [2, -2]])
    assert sp.factor((A - lam * sp.eye(2)).det()) == (lam - 2) * (lam + 1)
    c1, c2 = sp.symbols("c1 c2")
    X = Mat([c1 * sp.exp(2 * t) + c2 * sp.exp(-t),
             c1 * sp.exp(2 * t) / 2 + 2 * c2 * sp.exp(-t)])
    assert solves(A, X)
    # vector form after renaming c1 -> 2 c1
    assert solves(A, Mat([[2 * sp.exp(2 * t), sp.exp(-t)], [sp.exp(2 * t), 2 * sp.exp(-t)]]))


def test_B2_fundamental_set_and_ivp():
    A = Mat([[-3, 1], [2, -2]])
    X = Mat([[sp.exp(-t), sp.exp(-4 * t)], [2 * sp.exp(-t), -sp.exp(-4 * t)]])
    assert solves(A, X)
    assert sp.simplify(X.det() + 3 * sp.exp(-5 * t)) == 0
    assert X.subs(t, 0).solve(Mat([3, 0])) == Mat([1, 2])


def test_B3_three_by_three():
    k = sp.symbols("k")
    M = Mat([[1, 2, 0], [0, 1, -1], [2, 0, k]])
    assert sp.expand(M.det()) == k - 4
    v = Mat([-2, 1, 1])
    assert M.subs(k, 4) * v == sp.zeros(3, 1)


def test_B4_tank_equilibrium():
    VA, VB = 100, 200
    r_in, rAB, rBA, r_out = 10, 30, 20, 10
    assert r_in + rBA == rAB and rAB == rBA + r_out
    A = Mat([[-R(rAB, VA), R(rBA, VB)], [R(rAB, VA), -R(rBA + r_out, VB)]])
    assert A == Mat([[-R(3, 10), R(1, 10)], [R(3, 10), -R(3, 20)]])
    g = Mat([4 * r_in, 0])
    xe = -A.inv() * g
    assert xe == Mat([400, 800]) == 4 * Mat([VA, VB])


def test_B5_third_order_ivp():
    A = Mat([[0, 1, 0], [0, 0, 1], [2, 1, -2]])
    g = Mat([0, 0, sp.exp(t)])
    assert companion_ok(A, g, [-2, -1, 2], sp.exp(t))


def test_C1_two_masses():
    A = Mat([[0, 1, 0, 0], [-5, 0, 2, 0], [0, 0, 0, 1], [2, 0, -2, 0]])
    w = sp.sqrt(6)
    for X1, X2 in [(sp.cos(t), 2 * sp.cos(t)), (2 * sp.cos(w * t), -sp.cos(w * t))]:
        u = Mat([X1, X1.diff(t), X2, X2.diff(t)])
        assert solves(A, u)
        # the original second-order equations
        assert sp.simplify(X1.diff(t, 2) - (-5 * X1 + 2 * X2)) == 0
        assert sp.simplify(X2.diff(t, 2) - (2 * X1 - 2 * X2)) == 0
    # derived from m x'' with m1 = m2 = 1, k1 = 3, k2 = 2
    k1, k2 = 3, 2
    assert (-(k1 + k2), k2, k2, -k2) == (-5, 2, 2, -2)


def test_C2_elimination_complex():
    A = Mat([[1, -5], [1, -3]])
    assert sp.expand((A - lam * sp.eye(2)).det()) == lam**2 + 2 * lam + 2
    x = sp.exp(-t) * Mat([sp.cos(t) - 3 * sp.sin(t), sp.cos(t) - sp.sin(t)])
    assert solves(A, x)
    assert x.subs(t, 0) == Mat([1, 1])


def test_C3_matrix_pitfalls():
    a, b, c, d = sp.symbols("a b c d")
    A = Mat([[a, b], [c, d]])
    assert sp.expand((2 * A).det() - 4 * A.det()) == 0
    assert sp.simplify(A.inv() - Mat([[d, -b], [-c, a]]) / A.det()) == sp.zeros(2, 2)
    P, Q = Mat([[1, 1], [1, 1]]), Mat([[1, -1], [-1, 1]])
    assert P * Q == sp.zeros(2, 2) and P != sp.zeros(2, 2) and Q != sp.zeros(2, 2)
    # (A + B)^{-1} != A^{-1} + B^{-1} in general
    I = sp.eye(2)
    assert (I + I).inv() == I / 2 != I.inv() + I.inv()


def test_C4_fundamental_matrix():
    A = Mat([[1, 1], [2, 0]])
    Psi = Mat([[sp.exp(2 * t), sp.exp(-t)], [sp.exp(2 * t), -2 * sp.exp(-t)]])
    assert solves(A, Psi)
    assert sp.simplify(Psi.det() + 3 * sp.exp(t)) == 0
    P0 = Psi.subs(t, 0)
    assert P0.inv() == Mat([[R(2, 3), R(1, 3)], [R(1, 3), -R(1, 3)]])
    assert P0.inv() * Mat([0, 3]) == Mat([1, -1])


def test_D1_abel_for_systems():
    X = Mat([[2 * sp.exp(4 * t), sp.exp(-t)], [3 * sp.exp(4 * t), -sp.exp(-t)]])
    W = X.det()
    assert sp.simplify(W.diff(t) - SYS.trace() * W) == 0
    # general 2x2: W' = tr(A) W for any two solutions
    a, b, c, d = sp.symbols("a b c d")
    A = Mat([[a, b], [c, d]])
    p, q, r, s = [sp.Function(n)(t) for n in "pqrs"]
    X = Mat([[p, q], [r, s]])
    Xp = A * X  # columns are solutions: X' = A X
    Wp = Xp[0, 0] * X[1, 1] + X[0, 0] * Xp[1, 1] - Xp[0, 1] * X[1, 0] - X[0, 1] * Xp[1, 0]
    assert sp.expand(Wp - (a + d) * X.det()) == 0


def test_D2_general_elimination():
    a, b, c, d = sp.symbols("a b c d")
    x1 = sp.Function("x1")(t)
    x2 = (x1.diff(t) - a * x1) / b
    resid = sp.expand(b * (x2.diff(t) - (c * x1 + d * x2)))
    target = x1.diff(t, 2) - (a + d) * x1.diff(t) + (a * d - b * c) * x1
    assert sp.expand(resid - target) == 0
    A = Mat([[a, b], [c, d]])
    assert sp.expand((A - lam * sp.eye(2)).det() - (lam**2 - (a + d) * lam + (a * d - b * c))) == 0


def test_D3_companion_characteristic():
    b, c, d = sp.symbols("b c d")
    A2 = Mat([[0, 1], [-c, -b]])
    assert sp.expand((A2 - lam * sp.eye(2)).det()) == lam**2 + b * lam + c
    A3 = Mat([[0, 1, 0], [0, 0, 1], [-d, -c, -b]])
    assert sp.expand((A3 - lam * sp.eye(3)).det()) == -(lam**3 + b * lam**2 + c * lam + d)
