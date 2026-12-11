# Practice 02 · Direction Fields

> Notes: [Chapter 02](../../notes/1-first-order/02-direction-fields.md) · Solutions: [solutions/1-first-order/02-direction-fields.md](../../solutions/1-first-order/02-direction-fields.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every sketch: mark the nullcline, label the sign of $f$ in each region, cover all four quadrants unless told otherwise, and draw a few solution curves. Then check your sketch with [the Python tool](../../visualizations/direction_field.py).

---

## A · Warm-up

**P02.A1.** For $y' = t - 2y$, find the slope at $(0, 0)$, $(1, 0)$, $(0, 1)$, and $(-1, 2)$.

**P02.A2.** Find all equilibrium solutions of $y' = (y - 1)(y + 3)$.

**P02.A3.** Find the isoclines of $y' = t + 2y$. Which one is the nullcline?

**P02.A4.** For $y' = t^2 - 4$, where are the segments horizontal? Explain why every solution curve is a vertical shift of every other, and find the general solution.

## B · Core

**P02.B1.** Sketch the direction field of $y' = 3 - y$. What happens to every solution as $t \to \infty$? Confirm with the solution formula from Chapter 01.

**P02.B2.** For $y' = t - 3y$, find the straight-line solution $y = at + b$. Show it's one of the isoclines.

**P02.B3.** Sketch the direction field of $y' = -\dfrac{t}{y}$. Where is it horizontal? Where is it undefined? Which symmetries does it have? Show that $y = \sqrt{c - t^2}$ is a solution for each $c > 0$, and describe the solution curves.

**P02.B4.** For $y' = y(t - 1)$, find the nullclines and the sign of $f$ in each of the four regions they create. Sketch, then verify that $y = Ce^{t^2/2 - t}$ solves the equation.

**P02.B5.** Use `plot_direction_field` to plot $y' = \sin t - y$ on $-4 \le t \le 6$, $-3 \le y \le 3$, with solution curves through $(0, -2)$, $(0, 0)$, and $(0, 2)$. Describe what all solutions do for large $t$.

<details>
<summary>Hint for B2</summary>

Substitute $y = at + b$, so $y' = a$. Compare the coefficients of $t$ and the constant terms.
</details>

## C · Exam-style

**P02.C1.** For $y' = t^2 + y^2 - 4$:

(a) Find the nullcline and the sign of $f$ inside and outside it.

(b) Which symmetry from the table in Section 2.3 does the field have?

(c) Sketch the field in all four quadrants, with the solution through $(0, 0)$.

**P02.C2.** For $y' = 1 - ty$:

(a) Find the nullcline and sketch it (it has two branches).

(b) What is the slope at every point of the $t$-axis? Of the $y$-axis?

(c) Show the field is symmetric under 180° rotation, and explain what that says about the solution through the origin.

**P02.C3.** For $y' = 2 - y$, explain without solving why a solution starting below 2 can never rise above 2. Then confirm using $y = 2 + Ce^{-t}$.

**P02.C4 (spot the error).** A student writes: "For $y' = t^2 - y^2$ we have $f(-t, y) = f(t, y)$, so the direction field is a mirror image across the $y$-axis." Explain what's wrong, and state the symmetry the field actually has.

**P02.C5.** Find all straight-line solutions $y = at + b$ of $y' = y - 2t + 1$.

## D · Challenge

**P02.D1.** Suppose $f(-t, -y) = f(t, y)$ for all $t, y$. Prove that if $y(t)$ solves $y' = f(t, y)$, then so does $z(t) = -y(-t)$. Conclude that for $y' = t^2 - y^2$ the solution with $y(0) = 0$ is an odd function.

**P02.D2.** For $y' = t + y$:

(a) Show that the isocline of slope $m$ is the line $y = m - t$.

(b) Which isocline is also a solution? Why is it the only one?

(c) Verify that $y = -t - 1 + Ce^{t}$ solves the equation. What happens to solutions that start above or below that line?

---

[Back to Chapter 02](../../notes/1-first-order/02-direction-fields.md) · [Solutions](../../solutions/1-first-order/02-direction-fields.md)
