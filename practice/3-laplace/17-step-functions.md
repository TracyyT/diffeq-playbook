# Practice 17 · Step Functions

> Notes: [Chapter 17](../../notes/3-laplace/17-step-functions.md) · Solutions: [solutions/3-laplace/17-step-functions.md](../../solutions/3-laplace/17-step-functions.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Unless a problem says otherwise, state the domain of $s$ for every forward transform. Problem IDs like `P17.B3` are stable, so you can use them when reporting an issue.

---

## A · Warm-up

**P17.A1.** Write $f(t) = 4 - 4u_3(t)$ in cases and sketch it.

**P17.A2.** Write as a single formula using step functions:

```math
g(t) = \begin{cases} 0, & 0 \le t < 1,\\ 5, & 1 \le t < 6,\\ 0, & t \ge 6. \end{cases}
```

**P17.A3.** Find $`\mathcal{L}\{u_5(t)\}`$.

**P17.A4.** Find $`\mathcal{L}\{u_2(t)(t-2)^3\}`$.

**P17.A5.** Find $`\mathcal{L}\{e^{4t}\cos 3t\}`$.

**P17.A6.** Find $`\mathcal{L}^{-1}\left\{\dfrac{e^{-3s}}{s^2}\right\}`$.

<details>
<summary>Hint for A4 and A6</summary>

The function in A4 is already written as $f(t - 2)$ with $f(t) = t^3$, so no rewriting is needed. A6 is A4's idea run backwards.
</details>

## B · Core

**P17.B1.** Write the function below as a single formula, then find its Laplace transform.

```math
f(t) = \begin{cases} 1, & 0 \le t < 2,\\ -1, & 2 \le t < 5,\\ 0, & t \ge 5. \end{cases}
```

**P17.B2.** Find $`\mathcal{L}\{u_1(t)e^{t}\}`$.

**P17.B3.** Find $`\mathcal{L}\{u_\pi(t)\cos t\}`$.

**P17.B4.** Find $`\mathcal{L}\{u_3(t)\,t^2\}`$.

**P17.B5.** Find $`\mathcal{L}^{-1}\left\{\dfrac{2s+3}{s^2+4s+13}\right\}`$.

**P17.B6.** Find each inverse transform and simplify.

(a) $`\mathcal{L}^{-1}\left\{\dfrac{3e^{-\pi s}}{s^2+9}\right\}`$ (b) $`\mathcal{L}^{-1}\left\{\dfrac{e^{-s}}{s(s+4)}\right\}`$

**P17.B7.** Solve the first-order IVP $y' + 2y = 4u_3(t)$, $y(0) = 1$.

<details>
<summary>Hint for B2–B4</summary>

None of these are written as $f(t - c)$. Use $`\mathcal{L}\{u_c(t)g(t)\} = e^{-cs}\mathcal{L}\{g(t+c)\}`$.
</details>

<details>
<summary>Hint for B5</summary>

Complete the square, then split the numerator into (a multiple of $s + 2$) plus (a multiple of 3).
</details>

## C · Exam-style

Show every step. For IVPs, give the answer in step-function form and run the three checks from the chapter: initial conditions, continuity at switches, long-run behavior.

**P17.C1.** Solve

```math
y'' + 5y' + 4y = g(t), \qquad g(t) = \begin{cases} 0, & 0 \le t < 1,\\ 4, & 1 \le t < 3,\\ 0, & t \ge 3, \end{cases} \qquad y(0) = y'(0) = 0.
```

**P17.C2.** Solve

```math
y'' + y = g(t), \qquad g(t) = \begin{cases} 0, & 0 \le t < 2,\\ t - 2, & t \ge 2, \end{cases} \qquad y(0) = 0,\; y'(0) = 1.
```

**P17.C3.** Solve

```math
y'' + 2y' + 2y = g(t), \qquad g(t) = \begin{cases} 2, & 0 \le t < \pi,\\ 0, & t \ge \pi, \end{cases} \qquad y(0) = 1,\; y'(0) = 0.
```

Then write $y$ in cases. Something surprising happens on $0 \le t < \pi$. Explain why it had to happen.

**P17.C4.** A "triangle pulse" rises from 0 to 2 and falls back:

```math
f(t) = \begin{cases} t, & 0 \le t < 2,\\ 4 - t, & 2 \le t < 4,\\ 0, & t \ge 4. \end{cases}
```

Sketch $f$, write it with step functions, and show that $F(s) = \dfrac{\left(1 - e^{-2s}\right)^2}{s^2}$.

**P17.C5 (spot the error).** A student writes

```math
\mathcal{L}\{u_3(t)(t+1)\} = e^{-3s}\,\mathcal{L}\{t + 1\} = e^{-3s}\left(\frac{1}{s^2} + \frac{1}{s}\right).
```

Find the mistake and give the correct transform.

## D · Challenge

**P17.D1.** Let $f(t) = u_0(t) - u_1(t) + u_2(t) - u_3(t) + \cdots$, which alternates between 1 and 0 on intervals of length 1 (a square wave). Treat the transform term by term and use a geometric series to show

```math
\mathcal{L}\{f(t)\} = \frac{1}{s\left(1 + e^{-s}\right)}, \qquad s > 0.
```

**P17.D2.** For the solution of P17.C1, find the size of the jump in $y''$ at $t = 1$ and at $t = 3$ *without* differentiating your formula. Then check against the formula.

**P17.D3.** Find $`\mathcal{L}\{u_1(t)\,t\,e^{2t}\}`$. You'll need both shift rules.

**P17.D4 (spot the error).** A student writes $`\mathcal{L}^{-1}\left\{\dfrac{e^{-s}}{(s+2)^2}\right\} = u_1(t)\,t\,e^{-2t}`$. What went wrong? Give the correct inverse.

---

[Back to Chapter 17](../../notes/3-laplace/17-step-functions.md) · [Solutions](../../solutions/3-laplace/17-step-functions.md)
