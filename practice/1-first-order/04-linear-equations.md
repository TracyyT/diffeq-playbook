# Practice 04 · Linear Equations and Integrating Factors

> Notes: [Chapter 04](../../notes/1-first-order/04-linear-equations.md) · Solutions: [solutions/1-first-order/04-linear-equations.md](../../solutions/1-first-order/04-linear-equations.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: write the standard form and $p(t)$ first, and state the interval of validity for IVPs.

---

## A · Warm-up

**P04.A1.** Write $t^2y' + ty = e^{t}$ in standard form and identify $p(t)$ and $g(t)$. Where is the standard form valid?

**P04.A2.** Find an integrating factor for $`y' + \dfrac{2}{t}\,y = g(t)`$ on $t > 0$.

**P04.A3.** Find an integrating factor for $`y' + (\tan t)\,y = g(t)`$ on $-\frac{\pi}{2} < t < \frac{\pi}{2}$.

**P04.A4.** Find the general solution of $y' + 4y = 8$.

**P04.A5.** Find the general solution of $y' - y = e^{2t}$.

## B · Core

**P04.B1.** Solve $y' + 2y = te^{-2t}$, $y(0) = 1$.

**P04.B2.** Solve $ty' + 4y = 3t$, $y(1) = 1$, on $t > 0$.

**P04.B3.** Solve $`y' + (\cot t)\,y = 2\cos t`$, $`y\!\left(\frac{\pi}{2}\right) = 1`$, on $0 < t < \pi$. Simplify as far as you can.

**P04.B4.** Solve $y' - 3y = 6$, $y(0) = 0$.

**P04.B5.** Find the general solution of $y' + 2ty = 2t$ in two ways: as a linear equation and as a separable one.

<details>
<summary>Hint for B3</summary>

$`\int\cot t\,dt = \ln|\sin t|`$. At the end, $1 - \cos 2t = 2\sin^2 t$.
</details>

## C · Exam-style

**P04.C1.** Solve $(t - 3)y' + y = t$, $y(0) = 1$. Give the largest interval of validity. (Look for a shortcut before computing $\mu$.)

**P04.C2.** Solve $y' + y = \cos 2t$, $y(0) = 0$. Identify the transient and the steady state, and give the amplitude of the steady state.

**P04.C3.** Solve $y' - 2ty = 2te^{t^2}$, $y(0) = 1$.

**P04.C4 (spot the error).** A student solves $ty' + 2y = 1$ by taking $p = 2$ and $\mu = e^{2t}$. Show that multiplying by $e^{2t}$ does *not* turn the left side into $(e^{2t}y)'$, then solve the equation correctly on $t > 0$.

**P04.C5.** Find the general solution of $y' + \frac{1}{2}y = 1 + t$. What does every solution look like for large $t$?

## D · Challenge

**P04.D1.** Show directly that if $P'(t) = p(t)$, then $\big(e^{P}y\big)' = e^{P}\big(y' + py\big)$ for any differentiable $y$. Explain in one sentence why this is the whole integrating-factor method.

**P04.D2.** Solve $y' + 2ty = 1$, $y(0) = 0$, leaving an integral in your answer. Without evaluating the integral, find $y'(0)$.

**P04.D3.** The equation $y' + y = y^2$ is nonlinear. Substitute $v = \dfrac{1}{y}$ to get a *linear* equation for $v$, solve it, and find $y$. (This is a Bernoulli equation.)

---

[Back to Chapter 04](../../notes/1-first-order/04-linear-equations.md) · [Solutions](../../solutions/1-first-order/04-linear-equations.md)
