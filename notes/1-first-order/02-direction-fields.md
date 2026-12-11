# 02 · Direction Fields

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 01](01-what-is-an-ode.md) (what a solution is). Slopes of lines from algebra.
>
> **After this chapter you can:**
> - sketch the direction field of $y' = f(t, y)$ by hand, in all four quadrants;
> - use nullclines, isoclines, sign regions, and symmetry to sketch quickly and correctly;
> - draw solution curves through given points and predict long-term behavior without solving;
> - plot a direction field with Python and adapt the code to any equation.

---

## The idea in one paragraph

You can learn a lot about an ODE without solving it. The equation $y' = f(t, y)$ tells you, at every point $(t, y)$, **the slope a solution must have if it passes through that point**. Draw a short line segment with that slope at many points and you get a **direction field** (or slope field). A solution curve is then any curve that follows the segments everywhere, like a leaf floating on a current. This picture shows equilibria, growth and decay, and how the outcome depends on the starting point, all before any algebra. And it's often the fastest way to check whether a formula you've found is believable.

## When to use this chapter

- A problem asks you to "sketch the direction field" or "sketch some solution curves".
- You want to predict the behavior of solutions (do they level off, blow up, oscillate?) before or instead of solving.
- You've solved an equation and want to check the answer's shape.
- You need to plot a field for homework, with Python.

---

## 2.1 What a direction field is

For a first-order ODE in standard form,

```math
y' = f(t, y),
```

the **direction field** is a grid of short segments: at each grid point $(t, y)$ you draw a segment with slope $f(t, y)$.

> [!IMPORTANT]
> A solution curve passing through $(t_0, y_0)$ has slope $f(t_0, y_0)$ there. So **solution curves are tangent to the segments at every point.**

The independent variable $t$ is on the horizontal axis and $y$ on the vertical axis. Segments have no arrowheads, but solutions are read left to right, in the direction of increasing $t$.

**A tiny example by hand.** For $y' = t - 2y$, a few slopes:

| Point $(t, y)$ | $(0, 0)$ | $(1, 0)$ | $(0, 1)$ | $(-1, 2)$ |
|---|---|---|---|---|
| Slope $t - 2y$ | $0$ | $1$ | $-2$ | $-5$ |

So at the origin the segment is flat, at $(1, 0)$ it rises at 45°, and at $(-1, 2)$ it's steeply downhill.

## 2.2 Sketching by hand, step by step

Computing slopes at 50 random points is slow and error-prone. Organize the work like this:

1. **Nullcline.** Find where $f(t, y) = 0$. Every segment on this curve is horizontal. Draw it first.
2. **Sign regions.** The nullcline (and any curve where $f$ is undefined) splits the plane into regions. In each region $f$ is all positive (segments rise) or all negative (segments fall). Test one point per region.
3. **Isoclines.** The curve $f(t, y) = m$ is where every segment has the same slope $m$. Sketch two or three (say $m = 1$, $m = -1$) and draw matching segments along them.
4. **Where $f$ is undefined,** like $y = 0$ in $y' = t/y$, draw vertical segments or leave a gap, and mark it.
5. **Symmetry.** If the field has a symmetry (Section 2.3), sketch one half and reflect it.
6. **Draw solution curves** that follow the segments. Two solution curves never cross (more on this below).

### Example 2.1: an autonomous equation

Sketch the direction field of $y' = 2 - y$ and some solution curves.

**Step 1: nullcline.** $2 - y = 0$ when $y = 2$. Along the horizontal line $y = 2$ every segment is flat.

**Step 2: sign regions.** Above the line ($y > 2$), $2 - y < 0$: segments fall. Below it ($y < 2$), they rise.

**Step 3: isoclines.** $2 - y = m$ means $y = 2 - m$, a horizontal line. So the slope depends only on the height $y$. This is the key feature of an **autonomous** equation: **every column of the field looks the same**. Sketch one column and copy it across.

The steepness grows with distance from $y = 2$: slope $-1$ at $y = 3$, slope $-2$ at $y = 4$, slope $+1$ at $y = 1$, and so on.

**Step 4: solution curves.** The line $y = 2$ is itself a solution, the **equilibrium solution**, since it has slope 0 and lies where the slope is 0. Curves above it fall toward it; curves below rise toward it.

![Direction field of y' = 2 − y for −2 ≤ t ≤ 4 and −1 ≤ y ≤ 5. Segments are horizontal along the dashed line y = 2, slope down above it and up below it, and every column looks the same. Four solution curves start at t = 0 from heights 4.5, 3.2, 0.8, and −0.5; all of them approach the line y = 2 as t increases.](../../assets/figures/ch02-autonomous.svg)

**What the picture predicts:** every solution tends to 2 as $t \to \infty$, whatever its starting value. Chapter 01 gives the formula $y = 2 + Ce^{-t}$, which agrees exactly, but the field told us without solving.

### Example 2.2: isoclines, and a line that is also a solution

Sketch the direction field of $y' = 2t - y$.

**Step 1: nullcline.** $2t - y = 0$ is the line $y = 2t$. Horizontal segments along it.

**Step 2: sign regions.** Below the line ($y < 2t$) the slope is positive; above it, negative.

**Step 3: isoclines.** $2t - y = m$ means

```math
y = 2t - m,
```

a family of **parallel lines of slope 2**. Along the isocline $y = 2t - m$, all segments have slope $m$.

**A special isocline.** Look at $m = 2$: the line $y = 2t - 2$. Its own slope is 2, and the segments on it also have slope 2. So the line follows the field everywhere, which means **the isocline is itself a solution**. Check: $y = 2t - 2$ gives $y' = 2$ and $2t - y = 2t - (2t - 2) = 2$ ✓.

![Direction field of y' = 2t − y for −3 ≤ t ≤ 3. Two dotted parallel lines mark the isoclines m = 0 (y = 2t) and m = −2. A dashed line marks the isocline m = 2, y = 2t − 2, which is also a solution. Three solution curves, from (0, 3), (−2, 4), and (0, −4), all bend toward the dashed line and run alongside it for large t.](../../assets/figures/ch02-isoclines.svg)

**What the picture predicts:** every solution approaches the line $y = 2t - 2$ as $t$ grows. (In [Chapter 04](04-linear-equations.md) you'll find the general solution $y = 2t - 2 + Ce^{-t}$, which shows exactly that.)

> [!NOTE]
> Isoclines are usually **not** solution curves. A solution crosses an isocline at slope $m$; it doesn't run along it, unless the isocline happens to have slope $m$ itself, as here. The nullcline is a solution only in the same special situation (for example, an equilibrium of an autonomous equation).

### Example 2.3: all four quadrants

Sketch the direction field of $y' = t^2 - y^2$ on $-3 \le t \le 3$, $-3 \le y \le 3$.

**Step 1: nullclines.** $t^2 - y^2 = (t - y)(t + y) = 0$ on the two diagonals $y = t$ and $y = -t$.

**Step 2: sign regions.** The diagonals cut the plane into four wedges. Test one point in each:
- right wedge, $(2, 0)$: $4 - 0 > 0$, rising;
- left wedge, $(-2, 0)$: $4 > 0$, rising;
- top wedge, $(0, 2)$: $0 - 4 < 0$, falling;
- bottom wedge, $(0, -2)$: $-4 < 0$, falling.

So segments rise in the left and right wedges (where $|t| > |y|$) and fall in the top and bottom wedges.

**Step 3: steepness.** Far from the diagonals the slope is large: on the $t$-axis the slope is $t^2$, and on the $y$-axis it's $-y^2$.

**Step 4: symmetry** (next section). Replacing $(t, y)$ by $(-t, -y)$ doesn't change $t^2 - y^2$, so the picture looks the same after a **180° rotation about the origin**. Sketch the right half carefully and rotate it to get the left.

![Direction field of y' = t² − y² on the square −3 ≤ t, y ≤ 3. Dashed diagonals y = t and y = −t carry horizontal segments. Plus signs mark the left and right wedges, where segments rise; minus signs mark the top and bottom wedges, where they fall. Solution curves pass through the origin (flattening there), start from (−3, 1.5), and pass through (0, 2) and (0, −2). Several curves approach the diagonal y = t from above as t increases.](../../assets/figures/ch02-four-quadrants.svg)

**Reading it:** a solution starting in the top wedge falls until it hits the diagonal $y = t$ (where it's momentarily flat), then rises. For large $t$, many solutions hug the line $y = t$ from above. The curve through the origin is flat there and climbs on the right; by the rotation symmetry it's the reflection of itself through the origin, an odd function.

## 2.3 Symmetry shortcuts

Symmetry halves the work, but the rules are easy to get backwards, so here's where they come from. Reflecting a picture in the $y$-axis maps a segment of slope $m$ to one of slope $-m$. A 180° rotation keeps every slope the same.

| If $f$ satisfies | the direction field is | so if $y(t)$ is a solution, so is |
|---|---|---|
| $f(-t, y) = -f(t, y)$ | mirror-symmetric across the $y$-axis | $y(-t)$ |
| $f(t, -y) = -f(t, y)$ | mirror-symmetric across the $t$-axis | $-y(t)$ |
| $f(-t, -y) = f(t, y)$ | symmetric under 180° rotation about the origin | $-y(-t)$ |

**Why the first row works.** If $f(-t, y) = -f(t, y)$ and $y(t)$ is a solution, let $z(t) = y(-t)$. Then $z'(t) = -y'(-t) = -f(-t, z) = f(t, z)$, so $z$ is a solution too.

> [!WARNING]
> $f(-t, y) = f(t, y)$ (an *even* function of $t$, like $t^2 - y^2$) does **not** give mirror symmetry across the $y$-axis. Mirror symmetry needs the slope to **flip sign**. Test with the table, not with intuition.

Examples: $y' = -t/y$ satisfies both of the first two rows, so its field is symmetric across both axes (its solutions are circles). $y' = t^2 - y^2$ satisfies only the third row.

## 2.4 Reading a field

Once the field is drawn, look for:

- **Equilibrium solutions** (horizontal lines that are solutions). For autonomous equations, these are the roots of $f(y)$.
- **Long-term behavior.** Do the solution curves approach a line or curve, spread apart, or shoot off to infinity?
- **Dependence on the start.** In Example 2.1 the start doesn't change the long-run limit. For other equations it does. For $y' = y(y - 1)$, for example, starting just above 1 sends the solution off to infinity, while starting just below 1 sends it toward 0.
- **Places to be careful:** curves where $f$ is undefined, and regions where segments are nearly vertical.

**Solution curves don't cross.** If two solution curves met at a point, there would be two different solutions through the same initial condition. For the equations in this course (whenever $f$ and $\partial f/\partial y$ are continuous), that can't happen. [Chapter 06](06-existence-uniqueness.md) makes this precise. When sketching, this rule is a strong check: curves can get close, but they never cross or touch.

## 2.5 Plotting with Python

For homework you'll often need an accurate plot. This repository includes a small tool, [visualizations/direction_field.py](../../visualizations/direction_field.py), which needs only NumPy and Matplotlib. Typical use:

```python
import matplotlib.pyplot as plt
from direction_field import plot_direction_field

plot_direction_field(
    lambda t, y: t**2 - y**2,         # f(t, y): the right side of y' = f(t, y)
    t_range=(-3, 3),                   # horizontal window
    y_range=(-3, 3),                   # vertical window
    initial_points=[(0, 0), (0, 2)],   # optional: draw solutions through these
    title="y' = t^2 - y^2",
)
plt.show()
```

Run it from the `visualizations/` folder, or copy the file next to your own script. Running `python visualizations/direction_field.py` from the repository root shows a ready-made example.

**What the code does, in plain words:**

1. `np.meshgrid` builds a grid of $(t, y)$ points.
2. At every point it computes the slope $m = f(t, y)$ and turns it into a direction $(1, m)$.
3. It **rescales every direction to the same length**. Without this, steep segments would be enormous and nearly flat ones would be invisible dots. Equal lengths make every slope readable.
4. `quiver` draws a short segment centered at each point. Where $f$ is undefined (division by zero), it draws a vertical segment.
5. For each initial point, it traces the solution forward and backward with a standard numerical method (fourth-order Runge–Kutta) and stops if the solution blows up.

**Adapting it** means changing one line, the `lambda`. Write the right-hand side using `t`, `y`, `+ - * /`, `**` for powers, and `np.sin`, `np.exp`, etc. for functions. For example, $y' = \sin(t) - y$ becomes `lambda t, y: np.sin(t) - y`.

> [!TIP]
> Always sketch by hand first, then plot. If the plot disagrees with your sketch, find out why. Usually it's a sign error in one of them, and that's exactly what exams test.

---

## Common mistakes

1. **Putting $y$ on the horizontal axis.** In $y' = f(t, y)$, $t$ is horizontal and $y$ vertical.
2. **Treating isoclines or nullclines as solution curves.** Solutions *cross* isoclines at the isocline's slope value; only in special cases do they coincide (Example 2.2).
3. **Drawing solution curves that cross.** Two solution curves never cross (Chapter 06), so redraw if yours do.
4. **Sketching only the first quadrant** when the problem asks for all four. Use sign regions and symmetry to fill in the rest quickly.
5. **Getting symmetry backwards.** Mirror symmetry needs the slope to change sign; see the warning in Section 2.3.
6. **Forgetting where $f$ is undefined.** Mark it; solutions can't pass through it with a finite slope.
7. **Unnormalized arrows in Python.** Scale each direction to the same length, or shallow slopes disappear.

## Special cases worth knowing

- **Autonomous ($y' = f(y)$):** every column is identical, and the equilibria are horizontal lines. [Chapter 07](07-autonomous-equations.md) turns this into the phase line.
- **No $y$ at all ($y' = f(t)$):** every row is identical, and all solutions are vertical shifts of one another ($y = \int f + C$).
- **Linear in $y$:** isoclines are easy to solve for. When an isocline is a straight line whose slope equals its $m$ value, it's a straight-line solution (Example 2.2).
- **Homogeneous-type fields** like $y' = y/t$ or $y' = -t/y$: isoclines are lines through the origin, since the slope depends only on $y/t$.

## Exam strategy

- **Draw the nullcline first and label the sign of $f$ in each region.** That alone earns most of the credit and makes everything else fast.
- **Add two isoclines** ($m = \pm 1$) for shape.
- **Check symmetry with the table** before sketching the second half.
- **Sketch three or four solution curves**, including any equilibrium, and describe in words what happens as $t \to \infty$.
- **Label axes and mark special lines.** Unlabeled sketches lose points.

## Summary

- The direction field of $y' = f(t, y)$ shows a segment of slope $f(t, y)$ at each point; solution curves are tangent to it everywhere.
- Sketch with nullclines ($f = 0$, flat segments), sign regions, isoclines ($f = m$), and undefined curves.
- Symmetry: $f(-t, y) = -f(t, y)$ means mirror symmetry across the $y$-axis; $f(t, -y) = -f(t, y)$ means across the $t$-axis; $f(-t, -y) = f(t, y)$ means 180° rotation symmetry.
- Autonomous equations have identical columns; equilibria are horizontal solution lines.
- Solution curves don't cross. Use the Python tool to check hand sketches.

## Practice

Problems sorted by difficulty: [practice/1-first-order/02-direction-fields.md](../../practice/1-first-order/02-direction-fields.md)
Full solutions: [solutions/1-first-order/02-direction-fields.md](../../solutions/1-first-order/02-direction-fields.md)

---

[Chapter index](../README.md) · Previous: [01 What an ODE Is](01-what-is-an-ode.md) · Next: [03 Separable Equations](03-separable-equations.md)
