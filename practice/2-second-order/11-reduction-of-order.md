# Practice 11 · Reduction of Order

> Notes: [Chapter 11](../../notes/2-second-order/11-reduction-of-order.md) · Solutions: [solutions/2-second-order/11-reduction-of-order.md](../../solutions/2-second-order/11-reduction-of-order.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Unless a problem says otherwise, use either the substitution $`y = v\,y_1`$ or the formula $`v' = e^{-\int p\,dt}/y_1^2`$. Always end with $y_2$ simplified and the general solution.

---

## A · Warm-up

**P11.A1.** The equation $y'' + 10y' + 25y = 0$ has the solution $y_1 = e^{-5t}$. Substitute $y = ve^{-5t}$ and show that the equation reduces to $v'' = 0$. What is $y_2$?

**P11.A2.** Solve the reduced equation $`t\,v'' + 3v' = 0`$ for $v$ ($t > 0$). (Set $w = v'$ first.)

**P11.A3.** The standard form of an equation has $p(t) = -\frac{2}{t}$, and $y_1 = t$ is a solution on $t > 0$. Use the formula to find $v$ and $y_2$.

## B · Core

**P11.B1.** Show that $y_1 = t$ solves $t^2y'' + 2ty' - 2y = 0$ for $t > 0$, and find a second solution. Compute the Wronskian of the pair.

**P11.B2.** Show that $y_1 = e^{-t}$ solves $ty'' + (t - 1)y' - y = 0$ for $t > 0$, and use the substitution $y = ve^{-t}$ to find a second solution.

**P11.B3.** Given that $y_1 = t^{-2}$ solves $t^2y'' + 5ty' + 4y = 0$ for $t > 0$, find a second solution and solve the IVP with $y(1) = 1$, $y'(1) = 0$.

**P11.B4.** Use reduction of order with $y_1 = \sin 2t$ to find a second solution of $y'' + 4y = 0$ on $0 < t < \frac{\pi}{2}$. Does the answer look familiar?

**P11.B5.** Show that $y_1 = e^{t}$ solves $ty'' - (2t + 1)y' + (t + 1)y = 0$ for $t > 0$, and find a second solution.

<details>
<summary>Hint for B2</summary>

After dividing by $e^{-t}$, the reduced equation is $tv'' - (t + 1)v' = 0$. With $w = v'$, separate: $\frac{w'}{w} = 1 + \frac{1}{t}$. You'll need integration by parts for $v$.
</details>

## C · Exam-style

**P11.C1.** Consider $t^2y'' - 5ty' + 9y = 0$ for $t > 0$.

(a) Check that $y_1 = t^3$ is a solution, and use reduction of order to find a second solution $y_2$.

(b) Compute $W[y_1, y_2]$ and compare with Abel's theorem.

(c) Solve the IVP with $y(1) = 0$, $y'(1) = 2$.

**P11.C2.** Show that $y_1 = \frac{\sin t}{t}$ solves $ty'' + 2y' + ty = 0$ on $0 < t < \pi$, and use the formula to find a second solution.

**P11.C3 (spot the error).** For $t^2y'' - 3ty' + 4y = 0$ with $y_1 = t^2$, a student writes "$p = -3t$, so $`v' = e^{\int 3t\,dt}/t^4 = e^{3t^2/2}/t^4`$" and gets stuck on the integral. Find the mistake and finish the problem correctly.

**P11.C4.** In P10.C4 you were *given* $t\ln t$ as a second solution of $t^2y'' - ty' + y = 0$. Now **derive** it from $y_1 = t$. Then solve the IVP with $y(1) = 3$, $y'(1) = 1$, and find the largest value of the solution for $t > 0$.

## D · Challenge

**P11.D1.** Let $y_1$ be a nonzero solution of $y'' + p(t)y' + q(t)y = 0$. Substitute $`y = v\,y_1`$ and show that the equation becomes $y_1v'' + (2y_1' + py_1)v' = 0$. Then derive the formula $`v' = e^{-\int p\,dt}/y_1^2`$.

**P11.D2.** Show that $`W[y_1, vy_1] = y_1^2\,v'`$ for any functions $y_1$ and $v$. Use it to explain why the $y_2$ from reduction of order is never a constant multiple of $y_1$.

**P11.D3.** Suppose $b^2 = 4ac$, so $ay'' + by' + cy = 0$ has the repeated root $r = -\frac{b}{2a}$. Use reduction of order with $y_1 = e^{rt}$ to show that the reduced equation is $v'' = 0$, and conclude that $y_2 = te^{rt}$.

---

[Back to Chapter 11](../../notes/2-second-order/11-reduction-of-order.md) · [Solutions](../../solutions/2-second-order/11-reduction-of-order.md)
