# Practice 18 · Impulse Functions

> Notes: [Chapter 18](../../notes/3-laplace/18-impulse-functions.md) · Solutions: [solutions/3-laplace/18-impulse-functions.md](../../solutions/3-laplace/18-impulse-functions.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

State the domain of $s$ for every forward transform. For IVPs, check your answer with the jump rule: $y$ continuous, $y'$ jumps by $k/a$ at each impulse (for first-order problems, $y$ jumps by $k/a$).

---

## A · Warm-up

**P18.A1.** Evaluate $`\displaystyle\int_{-\infty}^{\infty}(t^3 + 1)\,\delta(t - 2)\,dt`$.

**P18.A2.** Evaluate $`\displaystyle\int_{0}^{4}e^{t}\,\delta(t - 5)\,dt`$.

**P18.A3.** Evaluate $`\displaystyle\int_{0}^{\infty}\cos(2t)\,\delta\!\left(t - \tfrac{\pi}{3}\right)dt`$.

**P18.A4.** Find $`\mathcal{L}\{4\,\delta(t - 7)\}`$.

**P18.A5.** Find $`\mathcal{L}^{-1}\{3e^{-2s}\}`$.

**P18.A6.** Simplify $`(t^2 + 1)\,\delta(t - 3)`$.

## B · Core

**P18.B1.** Find $`\mathcal{L}\{\delta(t-1) - 3\,\delta(t-4) + u_2(t)\}`$.

**P18.B2.** Find $`\mathcal{L}\{e^{t}\,\delta(t - 2)\}`$.

**P18.B3.** Find $`\mathcal{L}^{-1}\left\{\dfrac{s + e^{-s}}{s^2 + 4}\right\}`$.

**P18.B4.** Solve $`y' + 3y = 2\,\delta(t - 1)`$, $y(0) = 0$. What does the solution do at $t = 1$?

**P18.B5.** Solve $`y'' + 25y = \delta(t - 2)`$, $y(0) = 0$, $y'(0) = 0$.

**P18.B6.** Solve $`y'' - y = 2\,\delta(t - 1)`$, $y(0) = 1$, $y'(0) = 0$. Write the answer using $\cosh$ and $\sinh$.

<details>
<summary>Hint for B2</summary>

Simplify $e^t\delta(t-2)$ before transforming.
</details>

<details>
<summary>Hint for B6</summary>

$`\mathcal{L}\{\cosh t\} = \dfrac{s}{s^2-1}`$ and $`\mathcal{L}\{\sinh t\} = \dfrac{1}{s^2-1}`$, both for $s > 1$.
</details>

## C · Exam-style

Show every step and check the initial conditions and the jump at each impulse.

**P18.C1.** Solve

```math
y'' + 6y' + 8y = 4\,\delta(t - 1), \qquad y(0) = 0,\; y'(0) = 2.
```

**P18.C2.** Solve

```math
y'' + 2y' + 10y = 3\,\delta(t - 1), \qquad y(0) = 1,\; y'(0) = -1.
```

**P18.C3.** Solve

```math
y'' + 4y = 4u_1(t) + 2\,\delta(t - 3), \qquad y(0) = 0,\; y'(0) = 0.
```

**P18.C4.** A spring–mass system satisfies $y'' + 4y = 0$ with $y(0) = 1$, $y'(0) = 0$, so it oscillates as $y = \cos 2t$. You can give it one kick $`k\,\delta(t - T)`$.

(a) Find the smallest $T > 0$ and the value of $k$ so that the mass is **completely at rest** after the kick.

(b) Verify your answer by solving $`y'' + 4y = k\,\delta(t - T)`$ with Laplace transforms.

**P18.C5 (spot the error).** A student solves $y'' + y = \delta(t - 2)$ with $y(0) = y'(0) = 0$ and gets $y = u_2(t)\sin t$. Without redoing the problem, use the jump rule to show the answer is wrong. Then give the correct solution.

## D · Challenge

**P18.D1.** Solve $2y'' + y = \delta(t - 1)$ with $y(0) = y'(0) = 0$. How big is the jump in $y'$ at $t = 1$? Explain why it isn't 1.

**P18.D2.** Explain why $`f(t)\,\delta(t - c) = f(c)\,\delta(t - c)`$ for continuous $f$. (Hint: two expressions involving $\delta$ are equal if they give the same integral against every continuous function $g$.)

**P18.D3.** A system $y'' + y$ starts at rest, $y(0) = y'(0) = 0$, and receives two equal kicks.

(a) Solve with kicks at $t = \pi$ and $t = 2\pi$: $y'' + y = \delta(t - \pi) + \delta(t - 2\pi)$. What happens for $t \ge 2\pi$?

(b) Solve with kicks at $t = \pi$ and $t = 3\pi$ instead. What happens for $t \ge 3\pi$?

(c) Explain the difference in one or two sentences.

**P18.D4.** Find the impulse response $h(t)$ of $y'' + 4y' + 13y$, and check that $h(0) = 0$ and $h'(0) = 1$.

---

[Back to Chapter 18](../../notes/3-laplace/18-impulse-functions.md) · [Solutions](../../solutions/3-laplace/18-impulse-functions.md)
