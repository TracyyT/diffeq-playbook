# Practice 09 · Homogeneous Equations with Constant Coefficients

> Notes: [Chapter 09](../../notes/2-second-order/09-constant-coefficients.md) · Solutions: [solutions/2-second-order/09-constant-coefficients.md](../../solutions/2-second-order/09-constant-coefficients.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: write the characteristic equation and its roots, name the case, then write the general solution.

---

## A · Warm-up

**P09.A1.** Find the characteristic equation and roots of $2y'' - 5y' + 3y = 0$.

**P09.A2.** Find the general solution of $y'' - 9y = 0$.

**P09.A3.** Find the general solution of $y'' + 16y = 0$.

**P09.A4.** Find the general solution of $y'' - 8y' + 16y = 0$.

**P09.A5.** The characteristic roots of an equation $y'' + by' + cy = 0$ are $2 \pm 5i$. Find $b$ and $c$, and write the general solution.

## B · Core

**P09.B1.** Solve $y'' + y' - 2y = 0$, $y(0) = 0$, $y'(0) = 3$.

**P09.B2.** Solve $y'' - 4y' + 13y = 0$, $y(0) = 1$, $y'(0) = 0$.

**P09.B3.** Solve $9y'' - 12y' + 4y = 0$, $y(0) = 3$, $y'(0) = 1$.

**P09.B4.** Find the general solution of $y'' + 2y' - y = 0$. Do all solutions decay?

**P09.B5.** Solve $y'' - y = 0$, $y(1) = 0$, $y'(1) = 2$. (Writing the solution in terms of $t - 1$ saves work.)

<details>
<summary>Hint for B2</summary>

The roots are $2 \pm 3i$. Differentiate $e^{2t}(c_1\cos 3t + c_2\sin 3t)$ with the product rule, then set $t = 0$.
</details>

## C · Exam-style

**P09.C1.** Solve $y'' + 4y' + 5y = 0$, $y(0) = 1$, $y'(0) = 0$. Describe the long-term behavior, and find the first time $t > 0$ at which $y = 0$.

**P09.C2.** For which values of $b$ do the solutions of $y'' + by' + 9y = 0$ oscillate? For which values do they oscillate *and* decay?

**P09.C3 (spot the error).** For roots $1 \pm 2i$, a student writes $y = c_1e^{t}\cos t + c_2e^{2t}\sin t$. What's wrong? Write the correct general solution.

**P09.C4.** Solve $y'' + 2y' + y = 0$, $y(0) = 1$, $y'(0) = 2$. Find the maximum value of $y$ for $t \ge 0$, and show that $y$ never reaches zero for $t > 0$.

**P09.C5.** Find the general solution of the third-order equation $y''' - y' = 0$.

## D · Challenge

**P09.D1.** Suppose $b^2 = 4ac$ and $r = -\frac{b}{2a}$. Show by direct substitution that $y = te^{rt}$ solves $ay'' + by' + cy = 0$. Which step uses the fact that the root is repeated?

**P09.D2.** Show that $e^{\lambda t}\cos\mu t$ and $e^{\lambda t}\sin\mu t$ both solve $y'' - 2\lambda y' + (\lambda^2 + \mu^2)y = 0$, whose characteristic roots are $\lambda \pm i\mu$.

**P09.D3.** Consider $y'' + 4y = 0$ with **boundary** conditions instead of initial conditions.

(a) Show that $y(0) = 0$, $y(\pi) = 0$ has infinitely many solutions.

(b) Show that $y(0) = 0$, $`y\!\left(\frac{\pi}{2}\right) = 1`$ has no solution.

---

[Back to Chapter 09](../../notes/2-second-order/09-constant-coefficients.md) · [Solutions](../../solutions/2-second-order/09-constant-coefficients.md)
