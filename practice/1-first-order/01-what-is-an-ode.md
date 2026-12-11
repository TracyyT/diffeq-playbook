# Practice 01 · What an ODE Is

> Notes: [Chapter 01](../../notes/1-first-order/01-what-is-an-ode.md) · Solutions: [solutions/1-first-order/01-what-is-an-ode.md](../../solutions/1-first-order/01-what-is-an-ode.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

---

## A · Warm-up

For A1–A3, give the order and say whether the equation is linear. If it's linear, say whether it's homogeneous. Also say whether it's autonomous.

**P01.A1.** $y'' + 3y' + 2y = e^{t}$

**P01.A2.** $y' = y^3 - y$

**P01.A3.** $ty''' - y' = 0$

**P01.A4.** Verify that $y = 4e^{-3t}$ solves $y' + 3y = 0$.

**P01.A5.** Verify that $y = t^3$ solves $ty' - 3y = 0$.

**P01.A6.** Find the general solution of $y' = \cos t$.

## B · Core

**P01.B1.** Verify that $y = 2\cos 3t - \sin 3t$ solves $y'' + 9y = 0$. What are $y(0)$ and $y'(0)$?

**P01.B2.** Find all values of $r$ for which $y = e^{rt}$ solves $y'' - 4y' + 3y = 0$.

**P01.B3.** Find all values of $m$ for which $y = t^m$ solves $t^2y'' - 2ty' + 2y = 0$ for $t > 0$.

**P01.B4.** Solve the IVP $y' = e^{-t} + 2t$, $y(0) = 3$.

**P01.B5.** Solve the IVP $y'' = 6t$, $y(0) = 1$, $y'(0) = -2$.

**P01.B6.** Solve $y' = -3y + 12$, $y(0) = 1$. What value does $y$ approach as $t \to \infty$?

<details>
<summary>Hint for B5</summary>

Integrate twice. Use $y'(0)$ after the first integration and $y(0)$ after the second.
</details>

## C · Exam-style

**P01.C1.** A drug is infused at 5 mg/h and cleared at a rate of $0.25$ per hour times the amount present. The patient starts with none in the body.

(a) Name the independent variable, dependent variable, and parameters, with units, and write the IVP.

(b) Find the equilibrium amount and solve the IVP.

(c) How long until the amount reaches 15 mg? Give an exact answer and a decimal.

**P01.C2.** Let $y = \dfrac{1}{2 - t}$.

(a) Verify that $y$ solves $y' = y^2$.

(b) The same formula satisfies $y(0) = \frac{1}{2}$ and $y(3) = -1$. For each of these initial conditions, give the largest interval on which $y$ solves the IVP.

**P01.C3.** Show that the equation $t^2 + y^2 = 25$ defines solutions of $y' = -\dfrac{t}{y}$ by differentiating implicitly. Then find the explicit solution with $y(0) = 5$ and its largest interval.

**P01.C4.** Classify each equation (order; linear or not; if linear, homogeneous or not; autonomous or not).

(a) $y'' + ty = 0$ (b) $y' + y^2 = t$ (c) $y'' + 4y = 4$ (d) $e^{t}y' = y$ (e) $yy'' = 1$ (f) $y^{(4)} + y' = 0$

**P01.C5 (spot the error).** A student solves $y' = 2y$ like this: "$\frac{y'}{y} = 2$, so $\ln y = 2t + C$, so $y = e^{2t + C} = Ke^{2t}$ with $K > 0$." What's missing from the answer?

## D · Challenge

**P01.D1.** For *linear homogeneous* equations, any constant multiple of a solution is again a solution. Show that this fails for the nonlinear equation $y' = y^2$, using $y = \frac{1}{1-t}$.

**P01.D2.** Show that $y = \dfrac{y_0}{1 - y_0t}$ solves $y' = y^2$ with $y(0) = y_0$. For $y_0 > 0$, where does the solution blow up? What about for $y_0 < 0$? What's the largest interval containing $t = 0$ in each case?

**P01.D3.** Is $`y = t\,|t|`$ a solution of $y' = 2|t|$ on the whole real line? Be careful at $t = 0$.

---

[Back to Chapter 01](../../notes/1-first-order/01-what-is-an-ode.md) · [Solutions](../../solutions/1-first-order/01-what-is-an-ode.md)
