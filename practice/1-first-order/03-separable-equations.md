# Practice 03 · Separable Equations

> Notes: [Chapter 03](../../notes/1-first-order/03-separable-equations.md) · Solutions: [solutions/1-first-order/03-separable-equations.md](../../solutions/1-first-order/03-separable-equations.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: list the constant solutions first, and state the interval of validity for IVPs. Implicit answers are fine unless a problem asks for $y$ explicitly.

---

## A · Warm-up

**P03.A1.** Which of these are separable? For each one that is, write it as $g(t)h(y)$.

(a) $y' = t + y$ (b) $y' = te^{y}$ (c) $y' = t^2y + y$ (d) $y' = \sin(ty)$ (e) $y' = e^{t+y}$ (f) $y' = t + ty$

**P03.A2.** Find the general solution of $y' = y\cos t$.

**P03.A3.** Find the general solution of $y' = e^{t - y}$, solved for $y$.

**P03.A4.** Find all constant solutions of $y' = (y^2 - 9)\sin t$.

## B · Core

**P03.B1.** Solve $y' = 2t(1 + y^2)$, $y(0) = 1$, and find the largest interval of existence.

**P03.B2.** Solve $y' = \dfrac{3t^2 + 1}{2y}$, $y(1) = -2$, explicitly, and find the largest interval of existence.

**P03.B3.** Solve $y' = y(1 - y)$, $y(0) = \frac{1}{2}$. (You'll need partial fractions.)

**P03.B4.** Solve $y' = \dfrac{t + 1}{ty}$ for $t > 0$, with $y(1) = 2$. Find the interval of existence numerically.

**P03.B5.** Solve $y' = \dfrac{2t}{e^{y} + 1}$, $y(0) = 0$, in implicit form. Explain why it defines $y$ for every $t$.

<details>
<summary>Hint for B2</summary>

After solving for $y^2$, factor the cubic. One root is a small integer.
</details>

<details>
<summary>Hint for B4</summary>

Split $\frac{t+1}{t} = 1 + \frac{1}{t}$. The interval endpoint solves $t + \ln t + 1 = 0$, which you'll need to solve numerically.
</details>

## C · Exam-style

**P03.C1.** Solve $`y' = (1 - 2t)\,y`$, $y(0) = 2$. Find the maximum value of $y$ and justify that it is a global maximum.

**P03.C2.** Consider $y' = (y - 1)^2\cos t$.

(a) Find the constant solutions.

(b) Solve with $y(0) = 0$, and find the largest interval of existence.

(c) What is the solution with $y(0) = 1$?

**P03.C3 (spot the error).** A student solves $y' = y^2$, $y(0) = 0$ like this: "$-\frac{1}{y} = t + C$, and at $t = 0$, $-\frac{1}{0}$ is undefined, so this IVP has no solution." What's wrong?

**P03.C4.** Solve $y' = (y - 1)(y - 3)$, $y(0) = 2$. Find $\displaystyle\lim_{t\to\infty}y$ and $\displaystyle\lim_{t\to-\infty}y$, and explain why the solution stays between 1 and 3.

## D · Challenge

**P03.D1.** Suppose $y' = g(t)h(y)$ and $h(c) = 0$. Show that $y \equiv c$ is a solution. For $`y' = \sin(t)\,(y - 5)(y + 1)`$, list all constant solutions.

**P03.D2.** The equation $y' = (t + y)^2$ isn't separable. Substitute $v = t + y$ to get a separable equation for $v$, then solve the original equation with $y(0) = 0$. On what interval does the solution live?

**P03.D3.** Solve $y' = y^3$, $y(0) = y_0 > 0$. At what time does the solution blow up? What happens to that time as $y_0$ grows?

---

[Back to Chapter 03](../../notes/1-first-order/03-separable-equations.md) · [Solutions](../../solutions/1-first-order/03-separable-equations.md)
