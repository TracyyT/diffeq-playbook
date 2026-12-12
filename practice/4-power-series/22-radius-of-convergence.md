# Practice 22 · General Solutions and the Radius of Convergence

> Notes: [Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md) · Solutions: [solutions/4-power-series/22-radius-of-convergence.md](../../solutions/4-power-series/22-radius-of-convergence.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

"Lower bound for the radius" means the bound from the zeros of $P$ (Section 22.3), or from $p$ and $q$ (Section 22.4).

---

## A · Warm-up

**P22.A1.** Two series solutions about $x_0 = 0$ start with the coefficients $(a_0, a_1)$ and $(b_0, b_1)$ below. Compute $W(0)$, and decide whether they form a fundamental set.

(a) $(1, 2)$ and $(3, 1)$ (b) $(2, -1)$ and $(-4, 2)$

**P22.A2.** Find a lower bound for the radius of convergence of series solutions about $x_0 = 0$.

(a) $(x^2 - 9)y'' + y = 0$ (b) $(x^2 + 4)y'' + xy' + y = 0$ (c) $(x^2 + 2x + 2)y'' - y = 0$ (d) $y'' + x^3y = 0$

**P22.A3.** For $y'' + xy' + y = 0$, Example 21.1 gives $y_1 = 1 - \frac{x^2}{2} + \frac{x^4}{8} - \cdots$ and $y_2 = x - \frac{x^3}{3} + \frac{x^5}{15} - \cdots$. Find the first five nonzero terms of the solution with $y(0) = 2$, $y'(0) = -1$.

**P22.A4.** For $y'' = e^xy$, $y(0) = 1$, $y'(0) = 0$, find $y''(0)$ and $y'''(0)$, and write the first three nonzero terms of the series.

## B · Core

**P22.B1.** Find a lower bound for the radius of convergence of series solutions of $(x^2 - 4x + 13)y'' + y' - y = 0$ about $x_0 = 0$, $x_0 = 2$ and $x_0 = -2$. For each center, give the interval of guaranteed convergence.

**P22.B2.** Consider $(1 + x^3)y'' + y = 0$.

(a) Find all zeros of $1 + x^3$. (Hint: $1 + x^3 = (1 + x)(1 - x + x^2)$.)

(b) Find a lower bound for the radius about $x_0 = 0$, $x_0 = 1$ and $x_0 = -3$.

(c) For which of these centers is the real zero the nearest one?

**P22.B3.** Solve $y'' - xy' + 2y = 0$, $y(0) = 1$, $y'(0) = 1$, through the $x^5$ term. What does the theorem say about the radius?

**P22.B4.** Use the derivative method to find the first three nonzero terms of the solution of $`y'' + (\cos x)\,y = 0`$, $y(0) = 1$, $y'(0) = 0$. What does the theorem say about the radius?

**P22.B5.** Find a lower bound for the radius of convergence of the series in

(a) P21.B4, $y'' - (x - 1)y = 0$ about $x_0 = 1$;

(b) Example 21.5, $xy'' + y = 0$ about $x_0 = 1$.

## C · Exam-style

**P22.C1.** Consider $(4 - x^2)y'' + 2y = 0$.

(a) Find a lower bound for the radius of convergence of series solutions about $x_0 = 0$.

(b) Find the recurrence relation.

(c) Solve the IVP with $y(0) = 2$, $y'(0) = 0$. Where does this solution converge?

(d) Find the first three nonzero terms of the solution with $y(0) = 0$, $y'(0) = 1$, and use the recurrence to find its exact radius.

**P22.C2.** Find the first three nonzero terms of the series solution of $`y'' + (\ln x)\,y = 0`$, $y(1) = 1$, $y'(1) = 0$, about $x_0 = 1$. Give a lower bound for its radius of convergence.

**P22.C3.** Each statement is false. Explain why.

(a) "$(x^2 + 1)y'' + y = 0$ has no singular points, so every series solution about $0$ converges for all $x$."

(b) "$(1 + x^2)y'' - 2y = 0$ has the solution $1 + x^2$, whose series converges everywhere. That contradicts the bound $\rho \ge 1$."

(c) "For $(x - 5)y'' + y = 0$ about $x_0 = 0$, the series converges for $\lvert x\rvert < 5$ and diverges for $\lvert x\rvert > 5$."

**P22.C4.** Consider $(x^2 + 2x + 2)y'' - 2y = 0$.

(a) Show that $t = x + 1$ turns the equation into Example 21.4, and write the general solution in terms of $x$.

(b) Find a lower bound for the radius of convergence of series solutions about $x_0 = 0$ and about $x_0 = -1$.

(c) Solve the IVP $y(0) = 2$, $y'(0) = 2$.

## D · Challenge

**P22.D1.** For $y'' + xy' + y = 0$, Abel's formula gives $`W(y_1, y_2) = W(0)\,e^{-x^2/2}`$ ([Section 10.5](../../notes/2-second-order/10-wronskian.md#105-abels-theorem)). Using the series from P22.A3, compute $y_1y_2' - y_1'y_2$ through the $x^2$ term and check that it agrees.

**P22.D2.** Find a lower bound for the radius of convergence of series solutions about $x_0 = 0$.

(a) $`y'' + (\tan x)\,y = 0`$ (b) $(1 + e^x)y'' + y = 0$ (c) $`e^xy'' + (\sin x)\,y = 0`$

**P22.D3.** For $y'' - 2xy = 0$, differentiate the equation $n$ times (use the Leibniz rule $(fg)^{(n)} = \sum_k \binom{n}{k}f^{(k)}g^{(n-k)}$) and set $x = 0$ to show that $`y^{(n+2)}(0) = 2n\,y^{(n-1)}(0)`$ for $n \ge 1$. Then use $a_n = \frac{y^{(n)}(0)}{n!}$ to recover the recurrence of Example 21.2.

---

[Back to Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md) · [Solutions](../../solutions/4-power-series/22-radius-of-convergence.md)
