"""Plot the direction field of y' = f(t, y), with optional solution curves.

A small, self-contained tool for students. It only needs NumPy and
Matplotlib.

Quick start (from the repository root):

    python visualizations/direction_field.py

shows an example. To plot your own equation, import the function:

    from direction_field import plot_direction_field

    plot_direction_field(
        lambda t, y: t - 2 * y,            # the right-hand side f(t, y)
        t_range=(-3, 3), y_range=(-3, 3),  # the window
        initial_points=[(0, 1), (0, -2)],  # optional: curves through these points
        title="y' = t - 2y",
    )

How it works: at each grid point (t, y) it draws a short segment with slope
f(t, y). Every segment has the same length, so steep and shallow slopes are
equally easy to read. Solution curves are traced numerically with the
classical Runge-Kutta method, forward and backward from each initial point.
"""

import numpy as np


def segment_directions(f, T, Y):
    """Unit vectors (U, V) pointing along slope f(t, y) at each grid point.

    The direction (1, m) is scaled to length 1. Where f is undefined or
    infinite, the segment is drawn vertical.
    """
    with np.errstate(divide="ignore", invalid="ignore"):
        M = np.asarray(f(T, Y), dtype=float) * np.ones_like(T)
    U = np.ones_like(M)
    V = M.copy()
    bad = ~np.isfinite(M)
    U[bad], V[bad] = 0.0, 1.0
    length = np.hypot(U, V)
    return U / length, V / length


def rk4_curve(f, t0, y0, t_end, steps=400, y_limit=1e6):
    """Trace a solution of y' = f(t, y) from (t0, y0) to t_end.

    Stops early if the solution leaves a huge box (blow-up) or f becomes
    undefined. Returns arrays (t, y).
    """
    ts = np.linspace(t0, t_end, steps + 1)
    h = ts[1] - ts[0]
    ys = [float(y0)]
    for t in ts[:-1]:
        y = ys[-1]
        with np.errstate(all="ignore"):
            k1 = f(t, y)
            k2 = f(t + h / 2, y + h * k1 / 2)
            k3 = f(t + h / 2, y + h * k2 / 2)
            k4 = f(t + h, y + h * k3)
            y_next = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if not np.isfinite(y_next) or abs(y_next) > y_limit:
            break
        ys.append(float(y_next))
    return ts[: len(ys)], np.array(ys)


def plot_direction_field(
    f,
    t_range=(-3, 3),
    y_range=(-3, 3),
    density=21,
    initial_points=(),
    ax=None,
    title=None,
    segment_color="#6e7781",
    curve_color="#1f5fae",
):
    """Draw the direction field of y' = f(t, y) on a Matplotlib axis.

    f              function of (t, y) that works on NumPy arrays
    t_range        (t_min, t_max) for the window
    y_range        (y_min, y_max) for the window
    density        number of grid points along each axis
    initial_points list of (t0, y0); a solution curve is drawn through each
    ax             an existing Matplotlib axis (a new figure is made if None)

    Returns the axis.
    """
    import matplotlib.pyplot as plt

    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))

    t = np.linspace(*t_range, density)
    y = np.linspace(*y_range, density)
    T, Y = np.meshgrid(t, y)
    U, V = segment_directions(f, T, Y)
    ax.quiver(T, Y, U, V, angles="xy", pivot="middle", headwidth=0, headlength=0,
              headaxislength=0, color=segment_color, width=0.004, scale=density * 1.3)

    for t0, y0 in initial_points:
        for t_end in (t_range[1], t_range[0]):
            ts, ys = rk4_curve(f, t0, y0, t_end)
            ax.plot(ts, ys, color=curve_color, lw=2)
        ax.plot(t0, y0, "o", color="#1f2328", ms=5, zorder=5)

    ax.set_xlim(*t_range)
    ax.set_ylim(*y_range)
    ax.axhline(0, color="#d0d7de", lw=0.8, zorder=0)
    ax.axvline(0, color="#d0d7de", lw=0.8, zorder=0)
    ax.set_xlabel("t")
    ax.set_ylabel("y")
    if title:
        ax.set_title(title)
    return ax


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    plot_direction_field(
        lambda t, y: 2 * t - y,
        t_range=(-3, 3),
        y_range=(-4, 4),
        initial_points=[(0, 2), (0, 0), (0, -2), (-1, 3)],
        title="y' = 2t - y",
    )
    plt.show()
