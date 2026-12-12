# Practice 21 · Series Solutions Near Ordinary Points

> Notes: [Chapter 21](../../notes/4-power-series/21-series-solutions.md) · Solutions: [solutions/4-power-series/21-series-solutions.md](../../solutions/4-power-series/21-series-solutions.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Unless a problem says otherwise, find series about $x_0 = 0$, and write $y = a_0y_1 + a_1y_2$.

---

## A · Warm-up

**P21.A1.** Find all singular points of each equation. Is $x_0 = 0$ an ordinary point?

(a) $(x^2 - 4)y'' + xy' + y = 0$ (b) $xy'' + y' - y = 0$ (c) $(x^2 + 9)y'' - y = 0$

**P21.A2.** A series solution satisfies $a_{n+2} = \dfrac{a_n}{(n + 2)(n + 1)}$. Compute $a_2, \ldots, a_6$ for $(a_0, a_1) = (1, 0)$ and for $(0, 1)$, and recognize both functions.

**P21.A3.** Find the recurrence for $y'' + 4y = 0$, and show that the two series solutions are $\cos 2x$ and $\frac{1}{2}\sin 2x$.

**P21.A4.** Write $x^2$ in powers of $(x - 1)$.

## B · Core

**P21.B1.** Find the recurrence and two series solutions of $y'' - xy' - y = 0$. Give the general term of each, and identify the even solution in closed form.

**P21.B2.** Find the first three nonzero terms of each of two series solutions of $y'' + x^2y = 0$.

**P21.B3.** For $(1 - x^2)y'' - 2xy' + 6y = 0$, find the recurrence and show that one solution is a polynomial. Find the first three nonzero terms of the other.

**P21.B4.** Find the first three nonzero terms of two series solutions of $y'' - (x - 1)y = 0$ about $x_0 = 1$.

**P21.B5.** Solve $y'' + 2xy' + 2y = 0$, $y(0) = 1$, $y'(0) = 0$ by series, and find the solution in closed form.

<details>
<summary>Hint for B2</summary>

$x^2y = \sum_{n=2}^{\infty} a_{n-2}x^n$, so peel off **two** terms of $y''$. You should find $a_2 = a_3 = 0$ and a recurrence linking $a_{n+2}$ to $a_{n-2}$: four chains, two of which are zero.
</details>

## C · Exam-style

**P21.C1.** Consider $(1 - x)y'' + xy' - y = 0$.

(a) Show that $x_0 = 0$ is an ordinary point, and find the recurrence. (It involves $a_{n+2}$, $a_{n+1}$ and $a_n$.)

(b) Find the solutions with $(a_0, a_1) = (0, 1)$ and $(1, 1)$. Recognize both.

(c) Write the general solution in closed form, and check it by substitution.

**P21.C2 (spot the error).** For $y'' + x^2y = 0$, a student combines the sums as $\sum_{n=0}^{\infty}\big[(n + 2)(n + 1)a_{n+2} + a_{n-2}\big]x^n$ and concludes from $n = 0$ that $2a_2 + a_{-2} = 0$, "so $a_2 = -\frac{a_0}{2}$ since $a_{-2}$ must mean $a_0$." What went wrong? What are $a_2$ and $a_3$?

**P21.C3.** Solve $y'' + xy = 0$, $y(1) = 1$, $y'(1) = 0$ by a series about $x_0 = 1$, up to the $(x - 1)^4$ term.

**P21.C4.** Solve $y'' - 2y' + y = 0$ by series about $0$. Compute the first five coefficients for $(a_0, a_1) = (1, 1)$ and $(0, 1)$, and compare with the solutions from Chapter 09.

## D · Challenge

**P21.D1.** Prove by induction that the recurrence $a_{n+2} = -\frac{a_n}{n + 2}$ with $a_0 = 1$ gives $a_{2k} = \frac{(-1)^k}{2^kk!}$, and so $y_1 = e^{-x^2/2}$ (Example 21.1).

**P21.D2.** Consider $y'' - 2xy' + 2\lambda y = 0$.

(a) Find the recurrence.

(b) Show that if $\lambda$ is a non-negative integer, one of the two series terminates and gives a polynomial solution of degree $\lambda$.

(c) Find that polynomial for $\lambda = 4$ (with $a_0 = 1$).

**P21.D3.** For $y'' - 2xy = 0$ (Example 21.2), use the recurrence to show that each series converges for every $x$. (Apply the ratio test to consecutive nonzero terms of one chain.)

---

[Back to Chapter 21](../../notes/4-power-series/21-series-solutions.md) · [Solutions](../../solutions/4-power-series/21-series-solutions.md)
