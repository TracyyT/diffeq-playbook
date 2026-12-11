"""Shared checks for the verification suite.

Every worked example and practice solution in the playbook should have a
matching check here, so that a typo in a coefficient fails CI instead of
reaching a reader.
"""

import sympy as sp

t = sp.symbols("t", real=True)
s = sp.symbols("s", real=True)

# Sample points used for numeric comparisons. They avoid the integers and
# common multiples of pi so that no point lands exactly on a switch time.
SAMPLE_T = [0.37, 1.41, 2.73, 3.62, 4.58, 6.29, 7.77, 9.13]


def laplace(f):
    """Return (F(s), abscissa) where F is valid for s > abscissa."""
    F, a, _ = sp.laplace_transform(f, t, s)
    return sp.simplify(F), a


def assert_transform(f, expected_F, expected_abscissa):
    F, a = laplace(f)
    assert sp.simplify(F - expected_F) == 0, f"L{{{f}}} = {F}, expected {expected_F}"
    same = a == expected_abscissa or sp.simplify(a - expected_abscissa) == 0
    assert same, f"abscissa {a}, expected {expected_abscissa}"


def assert_same_function(f, g, points=SAMPLE_T, tol=1e-9):
    """Compare two functions of t numerically at sample points t > 0."""
    for p in points:
        fv = complex(sp.N(f.subs(t, p)))
        gv = complex(sp.N(g.subs(t, p)))
        assert abs(fv - gv) < tol, f"mismatch at t={p}: {fv} vs {gv}"


def assert_inverse(F, expected_f):
    f = sp.inverse_laplace_transform(F, s, t)
    assert_same_function(f, expected_f)


def on_interval(expr, point):
    """Replace every Heaviside(t - c) by its value at t = point."""
    return sp.sympify(expr).replace(
        sp.Heaviside,
        lambda arg, *rest: sp.Integer(1) if arg.subs(t, point) > 0 else sp.Integer(0),
    )


def assert_ivp_solution(coeffs, g, y, y0, dy0, switches):
    """Check that y solves sum(coeffs[k] * y^(k)) = g with the given ICs.

    coeffs: list [a, b, c] for a y'' + b y' + c y (or [a, b] for first order).
    switches: times where g changes formula. Checks the ODE on every
    interval, the initial conditions, and continuity of y (and y' for
    second-order problems) at each switch.
    """
    order = len(coeffs) - 1
    cuts = [0] + sorted(switches)
    mids = [(cuts[i] + cuts[i + 1]) / 2 for i in range(len(cuts) - 1)] + [cuts[-1] + 1]

    pieces = []
    for m in mids:
        yp = on_interval(y, m)
        gp = on_interval(g, m)
        lhs = sum(c * sp.diff(yp, t, order - k) for k, c in enumerate(coeffs))
        assert sp.simplify(lhs - gp) == 0, f"ODE fails near t={m}: residual {sp.simplify(lhs - gp)}"
        pieces.append(yp)

    first = pieces[0]
    assert sp.simplify(first.subs(t, 0) - y0) == 0, "y(0) is wrong"
    if order == 2:
        assert sp.simplify(sp.diff(first, t).subs(t, 0) - dy0) == 0, "y'(0) is wrong"

    for i, c in enumerate(sorted(switches)):
        left, right = pieces[i], pieces[i + 1]
        assert sp.simplify((left - right).subs(t, c)) == 0, f"y jumps at t={c}"
        if order == 2:
            assert sp.simplify(sp.diff(left - right, t).subs(t, c)) == 0, f"y' jumps at t={c}"


def assert_impulse_ivp(coeffs, g, impulses, y, y0, dy0, switches=()):
    """Check a solution of sum(coeffs[k] * y^(k)) = g + sum k_i delta(t - c_i).

    g:        the ordinary (non-delta) part of the forcing; may contain Heaviside.
    impulses: list of (c, k) pairs for the delta terms k * delta(t - c).
    switches: jump times of g (not of the deltas).

    Away from the impulse and switch times, y must satisfy the ODE with
    forcing g. At an impulse of strength k, the highest derivative below the
    order (y' for second order, y for first order) must jump by k / a, where
    a is the leading coefficient; everything lower stays continuous.
    """
    order = len(coeffs) - 1
    a = coeffs[0]
    kicks = dict(impulses)
    cuts = sorted(set([0, *switches, *kicks]))
    mids = [(cuts[i] + cuts[i + 1]) / 2 for i in range(len(cuts) - 1)] + [cuts[-1] + 1]

    pieces = []
    for m in mids:
        yp = on_interval(y, m)
        gp = on_interval(g, m)
        lhs = sum(c * sp.diff(yp, t, order - k) for k, c in enumerate(coeffs))
        assert sp.simplify(lhs - gp) == 0, f"ODE fails near t={m}: residual {sp.simplify(lhs - gp)}"
        pieces.append(yp)

    first = pieces[0]
    assert sp.simplify(first.subs(t, 0) - y0) == 0, "y(0) is wrong"
    if order == 2:
        assert sp.simplify(sp.diff(first, t).subs(t, 0) - dy0) == 0, "y'(0) is wrong"

    for i, c in enumerate(cuts[1:]):
        diff = pieces[i + 1] - pieces[i]
        expected = sp.Rational(0) if c not in kicks else sp.nsimplify(kicks[c]) / a
        if order == 1:
            assert sp.simplify(diff.subs(t, c) - expected) == 0, f"jump in y at t={c} is wrong"
        else:
            assert sp.simplify(diff.subs(t, c)) == 0, f"y jumps at t={c}"
            jump = sp.simplify(sp.diff(diff, t).subs(t, c))
            assert sp.simplify(jump - expected) == 0, f"jump in y' at t={c} is {jump}, expected {expected}"
