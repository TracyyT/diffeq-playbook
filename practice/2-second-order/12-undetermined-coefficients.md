# Practice 12 · Undetermined Coefficients

> Notes: [Chapter 12](../../notes/2-second-order/12-undetermined-coefficients.md) · Solutions: [solutions/2-second-order/12-undetermined-coefficients.md](../../solutions/2-second-order/12-undetermined-coefficients.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: find the characteristic roots **first**, then write the guess, checking each test number against the roots.

---

## A · Warm-up

**P12.A1.** Find a particular solution of $y'' + 4y = 8t^2$.

**P12.A2.** Find a particular solution of $y'' - 3y' + 2y = 6e^{-t}$.

**P12.A3.** Find a particular solution of $y'' + y = 3\cos 2t$.

**P12.A4 (guess only).** The roots of $y'' - 5y' + 4y = 0$ are $1$ and $4$. Write the form of a particular solution of $y'' - 5y' + 4y = g(t)$ for each $g$. Don't solve for the coefficients.

(a) $t^2 + 1$ (b) $e^{4t}$ (c) $te^{t}$ (d) $\sin t$ (e) $e^{2t}\cos t$

## B · Core

**P12.B1.** Solve $y'' + 2y' + y = 4e^{t} + 1$, $y(0) = 0$, $y'(0) = 0$.

**P12.B2.** Find a particular solution of $y'' + 4y = 8\sin 2t$. What happens to it as $t \to \infty$?

**P12.B3.** Find a particular solution of $y'' + y' = 2t + 1$.

**P12.B4.** Find a particular solution of $y'' - 2y' + 5y = 6e^{t}\cos t$.

**P12.B5.** Solve $y'' + y = t + e^{t}$, $y(0) = 0$, $y'(0) = 0$.

<details>
<summary>Hint for B3</summary>

The roots of $r^2 + r = 0$ are $0$ and $-1$. A polynomial has test number $0$, so the polynomial guess must be multiplied by $t$.
</details>

## C · Exam-style

**P12.C1.** Solve $y'' + y' - 2y = 6e^{t}$, $y(0) = 1$, $y'(0) = 0$.

**P12.C2 (guess only).** For $y'' + 2y' + 5y = g(t)$, write the form of a particular solution for each $g$. Explain each choice in one line.

(a) $e^{-t}\sin 2t$ (b) $e^{-t}$ (c) $t\cos 2t$ (d) $e^{-t}\cos t$

**P12.C3 (spot the error).** For $y'' - 4y = e^{2t} + \sin t$, a student guesses $Y = Ae^{2t} + B\sin t$ and gets stuck. What went wrong? Find a correct particular solution.

**P12.C4.** Find a particular solution of $y'' - 2y' + y = 6te^{t}$.

## D · Challenge

**P12.D1.** Let $Y$ be a particular solution of $ay'' + by' + cy = g(t)$ and let $`\{y_1, y_2\}`$ be a fundamental set for the homogeneous equation. Show that **every** solution has the form $c_1y_1 + c_2y_2 + Y$.

**P12.D2.** Let $P(r) = ar^2 + br + c$ and $L[y] = ay'' + by' + cy$.

(a) Show that $L[e^{rt}] = P(r)e^{rt}$, $L[te^{rt}] = \big(P(r)t + P'(r)\big)e^{rt}$, and $L[t^2e^{rt}] = \big(P(r)t^2 + 2P'(r)t + P''(r)\big)e^{rt}$.

(b) Deduce the shortcut: $L[y] = ke^{\alpha t}$ has $Y = \frac{k}{P(\alpha)}e^{\alpha t}$ if $P(\alpha) \ne 0$, $Y = \frac{k}{P'(\alpha)}te^{\alpha t}$ if $\alpha$ is a simple root, and $Y = \frac{k}{2a}t^2e^{\alpha t}$ if $\alpha$ is a double root.

**P12.D3 (near resonance).** Let $\omega > 0$ and $\omega_0 > 0$ with $\omega_0 \ne \omega$.

(a) Find a particular solution of $y'' + \omega^2y = \cos\omega_0t$.

(b) Show that the solution with $y(0) = 0$, $y'(0) = 0$ is
```math
y = \frac{\cos\omega_0t - \cos\omega t}{\omega^2 - \omega_0^2}.
```

(c) Find the limit of this solution as $\omega_0 \to \omega$, and compare with Example 12.7.

---

[Back to Chapter 12](../../notes/2-second-order/12-undetermined-coefficients.md) · [Solutions](../../solutions/2-second-order/12-undetermined-coefficients.md)
