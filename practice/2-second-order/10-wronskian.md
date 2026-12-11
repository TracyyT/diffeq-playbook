# Practice 10 · The Wronskian and Fundamental Sets of Solutions

> Notes: [Chapter 10](../../notes/2-second-order/10-wronskian.md) · Solutions: [solutions/2-second-order/10-wronskian.md](../../solutions/2-second-order/10-wronskian.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For interval questions, write the equation in standard form first. For Wronskians, write $W = y_1y_2' - y_1'y_2$ before substituting.

---

## A · Warm-up

**P10.A1.** Compute $W[e^{3t}, e^{-3t}]$.

**P10.A2.** Compute $W[e^{t}\cos 2t,\ e^{t}\sin 2t]$.

**P10.A3.** Compute $W[t,\ t\ln t]$ for $t > 0$.

**P10.A4.** Find the largest interval on which the IVP $(t^2 - 9)y'' + y = \cos t$, $y(0) = 1$, $y'(0) = 0$ is guaranteed to have a unique solution.

## B · Core

**P10.B1.** Show that $e^{t}$ and $te^{t}$ form a fundamental set for $y'' - 2y' + y = 0$, then solve the IVP with $y(0) = 1$, $y'(0) = 3$.

**P10.B2.** Consider $t^2y'' - 3ty' + 3y = 0$ for $t > 0$.

(a) Check that $y_1 = t$ and $y_2 = t^3$ are solutions, and compute their Wronskian.

(b) Solve the IVP with $y(1) = 0$, $y'(1) = 4$.

**P10.B3.** Both $e^{2t}$ and $5e^{2t}$ solve $y'' - 4y = 0$. Is $`\{e^{2t}, 5e^{2t}\}`$ a fundamental set? Explain using the Wronskian.

**P10.B4.** Without solving, use Abel's theorem to find the Wronskian of two solutions, up to a constant, of

(a) $ty'' + 2y' + t^3y = 0$ for $t > 0$;

(b) $`y'' + (\sin t)\,y' + y = 0`$.

**P10.B5.** Consider $`(t + 1)y'' - ty' + \ln(4 - t)\,y = 0`$.

(a) Find the largest interval on which a solution with $y(2) = 1$, $y'(2) = 0$ is guaranteed to exist and be unique.

(b) What does the theorem say about initial conditions at $t_0 = 5$?

<details>
<summary>Hint for B4</summary>

Divide by the coefficient of $y''$ first, so that the equation reads $y'' + p(t)y' + q(t)y = 0$. Then $`W = Ce^{-\int p\,dt}`$.
</details>

## C · Exam-style

**P10.C1.** Consider $t^2y'' + ty' + y = 0$ for $t > 0$.

(a) Show that $y_1 = \cos(\ln t)$ and $y_2 = \sin(\ln t)$ are solutions.

(b) Show that they form a fundamental set.

(c) Solve the IVP with $y(1) = 2$, $y'(1) = -1$.

**P10.C2.** For the equation in P10.C1, use Abel's theorem to predict the form of the Wronskian of any two solutions. Check that your answer to P10.C1(b) fits, and find the constant $C$.

**P10.C3 (spot the error).** A student writes: "$e^{t}$ and $e^{t + 2}$ are different functions, so they form a fundamental set for $y'' - y = 0$, and the general solution is $y = c_1e^{t} + c_2e^{t + 2}$." What's wrong? Give a correct general solution.

**P10.C4.** Consider $t^2y'' - ty' + y = 0$ for $t > 0$.

(a) Show that $y_1 = t$ and $y_2 = t\ln t$ form a fundamental set.

(b) Confirm the Wronskian using Abel's theorem.

(c) Solve the IVP with $y(1) = 1$, $y'(1) = 0$.

## D · Challenge

**P10.D1.** Let $y_1$, $y_2$ solve $y'' + p(t)y' + q(t)y = 0$ on an interval $I$ where $p$ and $q$ are continuous, and suppose their Wronskian is zero at some point $t_0$ in $I$. Show that $y_1$ and $y_2$ are linearly dependent on $I$. (Use the uniqueness part of the theorem.)

**P10.D2.** Let $f(t) = t^3$ and $g(t) = \lvert t\rvert^3$.

(a) Show that the Wronskian $W = fg' - f'g$ is zero for every real $t$. (Treat $t > 0$, $t < 0$ and $t = 0$ separately.)

(b) Show that $f$ and $g$ are linearly independent on $(-\infty, \infty)$.

(c) Why doesn't this contradict P10.D1?

**P10.D3.** Derive Abel's theorem: for two solutions of $y'' + p(t)y' + q(t)y = 0$, show that $`W' = -p(t)\,W`$, and solve this equation for $W$.

---

[Back to Chapter 10](../../notes/2-second-order/10-wronskian.md) · [Solutions](../../solutions/2-second-order/10-wronskian.md)
