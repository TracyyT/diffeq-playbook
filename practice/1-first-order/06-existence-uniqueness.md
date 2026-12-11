# Practice 06 · Existence and Uniqueness

> Notes: [Chapter 06](../../notes/1-first-order/06-existence-uniqueness.md) · Solutions: [solutions/1-first-order/06-existence-uniqueness.md](../../solutions/1-first-order/06-existence-uniqueness.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Unless a problem says to solve, **don't solve**. Use the templates from Sections 6.1 and 6.2 and write every step.

---

## A · Warm-up

**P06.A1.** Without solving, find the interval of existence for $(t - 3)y' + y = \sin t$, $y(0) = 1$.

**P06.A2.** Without solving, find the interval of existence for $`y' + \dfrac{1}{t + 2}\,y = \sqrt{9 - t^2}`$, $y(1) = 0$.

**P06.A3.** For $f(t, y) = \sqrt{y - t}$, describe the region of the $ty$-plane where both $f$ and $\partial f/\partial y$ are continuous.

**P06.A4.** Can two different solution curves of $y' = ty^2 + \sin y$ cross? Explain.

## B · Core

**P06.B1.** For $(t^2 - 1)y' + 2y = \sqrt{t}$, find the guaranteed interval of existence for (a) $`y\!\left(\frac{1}{2}\right) = 3`$ and (b) $y(4) = 0$.

**P06.B2.** For $`(\cos t)\,y' + y = t`$, $y(\pi) = 0$, find the guaranteed interval of existence.

**P06.B3.** Apply the nonlinear theorem to $y' = \dfrac{y + t}{y - t}$, $y(0) = 2$. Name a specific rectangle.

**P06.B4.** For $y' = t^2 + y^2$, $y(0) = 0$: what does the nonlinear theorem guarantee? A numerical solve shows the solution blows up near $t \approx 2.0$. Does that contradict the theorem?

**P06.B5.** Find two different solutions of $y' = 2\sqrt{|y|}$, $y(0) = 0$, for $t \ge 0$. Which hypothesis of the theorem fails?

## C · Exam-style

**P06.C1.** Without solving, find the interval of existence for

```math
(t^2 + t - 6)\,y' + \ln(t + 5)\,y = \frac{1}{t - 1}
```

with (a) $y(0) = 1$ and (b) $y(1.5) = -2$. Write the full justification for (a).

**P06.C2.** Solve $y' = 1 + y^2$, $y(0) = y_0$. Show that every solution exists on an interval of length exactly $\pi$, and explain how the interval's position depends on $y_0$.

**P06.C3 (spot the error).** A student writes: "For $ty' - 2y = 0$, $y(1) = 1$, the linear theorem gives the interval $(0, \infty)$, so the solution must blow up as $t \to 0^+$." Solve the IVP and explain what's wrong with the reasoning. What's special about $t = 0$?

**P06.C4.** For $y' = (y - 1)(y - 4)e^{ty/10}$, $y(0) = 2$, show without solving that $1 < y(t) < 4$ for as long as the solution exists.

## D · Challenge

**P06.D1.** For $y' = |y|$, $y(0) = 0$, show that the nonlinear theorem doesn't apply, but the solution is still unique.

**P06.D2.** Compare $y' = y$ and $y' = y^2$, both with $y(0) = 1$. Find the interval of existence of each, and explain the difference using the two theorems.

**P06.D3.** Show that for every $c \ge 0$, the function equal to $0$ for $t < c$ and $(t - c)^3$ for $t \ge c$ solves $y' = 3y^{2/3}$, including at $t = c$.

---

[Back to Chapter 06](../../notes/1-first-order/06-existence-uniqueness.md) · [Solutions](../../solutions/1-first-order/06-existence-uniqueness.md)
