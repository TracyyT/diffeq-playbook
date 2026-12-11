# Practice 08 · Exact Equations

> Notes: [Chapter 08](../../notes/1-first-order/08-exact-equations.md) · Solutions: [solutions/1-first-order/08-exact-equations.md](../../solutions/1-first-order/08-exact-equations.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: show the exactness test, find $F$ with the four-step method, and check that $F_x = M$ and $F_y = N$.

---

## A · Warm-up

**P08.A1.** Which of these are exact?

(a) $`(3x^2 + y) + (x + 2y)\,y' = 0`$

(b) $`(y^2 + x) + (xy)\,y' = 0`$

(c) $`(\cos y) + (1 - x\sin y)\,y' = 0`$

(d) $`(x - y) + (x + y)\,y' = 0`$

**P08.A2.** Find the general solution of A1(a).

**P08.A3.** Find the general solution of A1(c).

**P08.A4.** Write the separable equation $y' = \dfrac{x}{y^2}$ in the form $M + Ny' = 0$, show it's exact, and find $F$.

## B · Core

**P08.B1.** Solve $`(2xy^3 + 1) + (3x^2y^2 - 2)\,y' = 0`$, $y(1) = 1$.

**P08.B2.** Solve $`(e^{2y} + 2x) + (2xe^{2y} - 1)\,y' = 0`$, $y(0) = 0$.

**P08.B3.** Find $b$ so that $`(3x^2 + bxy^2) + (2x^2y + 4y^3)\,y' = 0`$ is exact, then find its general solution.

**P08.B4.** Solve $`\left(\dfrac{y}{x} + 2x\right) + (\ln x + 3)\,y' = 0`$, $y(1) = 2$, for $x > 0$. Find $y$ explicitly and give the interval of validity.

**P08.B5.** Find the general solution of $`(1 + ye^{xy}) + (xe^{xy} + 2y)\,y' = 0`$.

<details>
<summary>Hint for B5</summary>

$\frac{\partial}{\partial x}e^{xy} = ye^{xy}$, so $`\int ye^{xy}\,dx = e^{xy}`$.
</details>

## C · Exam-style

**P08.C1.** Show that $`(2x\cos y - 3) + (2y - x^2\sin y)\,y' = 0`$ is exact and solve it with $y(1) = 0$.

**P08.C2.** Solve $`(3x^2 + 2y) + (2x + 2y)\,y' = 0`$, $y(0) = 1$, explicitly. Find the interval of validity (you may need a calculator for one endpoint).

**P08.C3 (spot the error).** For $`(2xy + 1) + (x^2 + 3)\,y' = 0`$, a student writes "$`\int M\,dx = x^2y + x`$ and $`\int N\,dy = x^2y + 3y`$, so $F = 2x^2y + x + 3y$." Show that this $F$ is wrong and find the correct one.

**P08.C4.** Show that $`(y + x^2) - x\,y' = 0`$ is **not** exact. Then solve it another way.

## D · Challenge

**P08.D1.** Show that every separable equation $y' = g(x)/f(y)$ can be written as an exact equation.

**P08.D2.** Explain why $M_y = N_x$ must hold if an equation is exact. Which theorem from Calculus III does the argument use?

**P08.D3.** The equation $`2y + x\,y' = 0`$ is not exact. Multiply it by $\mu = x$ and show the result is exact. Solve it, and check your answer by solving the original equation as a separable one.

---

[Back to Chapter 08](../../notes/1-first-order/08-exact-equations.md) · [Solutions](../../solutions/1-first-order/08-exact-equations.md)
