# Solutions 21 · Series Solutions Near Ordinary Points

> Problems: [practice/4-power-series/21-series-solutions.md](../../practice/4-power-series/21-series-solutions.md) · Notes: [Chapter 21](../../notes/4-power-series/21-series-solutions.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch21_series_solutions.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | (a) $\pm 2$; yes (b) $0$; no (c) no real singular points; yes |
| A2 | $\cosh x$ and $\sinh x$ |
| A3 | $a_{n+2} = -\frac{4a_n}{(n + 2)(n + 1)}$ |
| A4 | $1 + 2(x - 1) + (x - 1)^2$ |
| B1 | $a_{n+2} = \frac{a_n}{n + 2}$; $y_1 = e^{x^2/2}$, $y_2 = \sum \frac{x^{2k+1}}{1\cdot 3\cdots(2k + 1)}$ |
| B2 | $y_1 = 1 - \frac{x^4}{12} + \frac{x^8}{672} - \cdots$, $y_2 = x - \frac{x^5}{20} + \frac{x^9}{1440} - \cdots$ |
| B3 | $y_1 = 1 - 3x^2$; $y_2 = x - \frac{2}{3}x^3 - \frac{1}{5}x^5 - \cdots$ |
| B4 | $y_1 = 1 + \frac{(x - 1)^3}{6} + \frac{(x - 1)^6}{180} + \cdots$, $y_2 = (x - 1) + \frac{(x - 1)^4}{12} + \frac{(x - 1)^7}{504} + \cdots$ |
| B5 | $y = e^{-x^2}$ |
| C1 | $y = c_1x + c_2e^x$ |
| C2 | $a_2 = a_3 = 0$ |
| C3 | $y \approx 1 - \frac{1}{2}(x - 1)^2 - \frac{1}{6}(x - 1)^3 + \frac{1}{24}(x - 1)^4$ |
| C4 | $e^x$ and $xe^x$ |
| D1–D3 | see solutions; D2(c) $1 - 4x^2 + \frac{4}{3}x^4$ |

---

## A · Warm-up

### P21.A1

**(a)** $P = x^2 - 4 = 0$ at $x = \pm 2$. $P(0) = -4 \ne 0$, so $0$ is ordinary.

**(b)** $P = x = 0$ at $x = 0$. So $0$ is a **singular** point; the method of this chapter doesn't apply there.

**(c)** $P = x^2 + 9$ is never zero for real $x$ (its zeros are $\pm 3i$). Every real point is ordinary, including $0$. (The complex zeros will matter for the radius in [Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md).)

### P21.A2

**$(a_0, a_1) = (1, 0)$:** the odd coefficients are $0$, and

```math
a_2 = \frac{1}{2\cdot 1} = \frac{1}{2!}, \quad a_4 = \frac{a_2}{4\cdot 3} = \frac{1}{4!}, \quad a_6 = \frac{a_4}{6\cdot 5} = \frac{1}{6!}.
```

So $y_1 = 1 + \frac{x^2}{2!} + \frac{x^4}{4!} + \cdots = \cosh x$.

**$(a_0, a_1) = (0, 1)$:** $a_3 = \frac{1}{3\cdot 2} = \frac{1}{3!}$, $a_5 = \frac{1}{5!}$, so $y_2 = x + \frac{x^3}{3!} + \frac{x^5}{5!} + \cdots = \sinh x$.

(This recurrence comes from $y'' = y$, whose solutions are $\cosh x$ and $\sinh x$.)

### P21.A3

$y'' + 4y = \sum\big[(n + 2)(n + 1)a_{n+2} + 4a_n\big]x^n$, so

```math
a_{n+2} = -\frac{4a_n}{(n + 2)(n + 1)}.
```

- $(1, 0)$: $a_2 = -2$, $a_4 = -\frac{4(-2)}{12} = \frac{2}{3}$, $a_6 = -\frac{4\cdot\frac23}{30} = -\frac{4}{45}$. Compare $\cos 2x = 1 - \frac{(2x)^2}{2!} + \frac{(2x)^4}{4!} - \frac{(2x)^6}{6!} = 1 - 2x^2 + \frac{2}{3}x^4 - \frac{4}{45}x^6$ ✓.
- $(0, 1)$: $a_3 = -\frac{4}{6} = -\frac{2}{3}$, $a_5 = -\frac{4\cdot(-\frac23)}{20} = \frac{2}{15}$. Compare $\frac{1}{2}\sin 2x = \frac{1}{2}\left(2x - \frac{8x^3}{6} + \frac{32x^5}{120}\right) = x - \frac{2}{3}x^3 + \frac{2}{15}x^5$ ✓.

### P21.A4

With $x = 1 + (x - 1)$:

```math
x^2 = \big(1 + (x - 1)\big)^2 = 1 + 2(x - 1) + (x - 1)^2.
```

---

## B · Core

### P21.B1

**Combine.** $-xy' = -\sum_{n=0}^{\infty} na_nx^n$, so the coefficient of $x^n$ is

```math
(n + 2)(n + 1)\,a_{n+2} - na_n - a_n = (n + 2)(n + 1)\,a_{n+2} - (n + 1)\,a_n.
```

**Recurrence.** $a_{n+2} = \dfrac{a_n}{n + 2}$.

**Even:** $a_2 = \frac{a_0}{2}$, $a_4 = \frac{a_0}{2\cdot 4}$, $a_6 = \frac{a_0}{2\cdot 4\cdot 6}$, so $a_{2k} = \frac{a_0}{2^kk!}$ and

```math
y_1 = \sum_{k=0}^{\infty} \frac{x^{2k}}{2^kk!} = \sum_{k=0}^{\infty} \frac{(x^2/2)^k}{k!} = e^{x^2/2}.
```

**Odd:** $a_3 = \frac{a_1}{3}$, $a_5 = \frac{a_1}{3\cdot 5}$, $a_7 = \frac{a_1}{3\cdot 5\cdot 7}$, so

```math
y_2 = \sum_{k=0}^{\infty} \frac{x^{2k+1}}{1\cdot 3\cdot 5\cdots(2k + 1)} = x + \frac{x^3}{3} + \frac{x^5}{15} + \frac{x^7}{105} + \cdots.
```

### P21.B2

**Shift.** $x^2y = \sum_{n=0}^{\infty} a_nx^{n+2} = \sum_{n=2}^{\infty} a_{n-2}x^n$. Peel off $n = 0, 1$ from $y''$:

```math
y'' + x^2y = 2a_2 + 6a_3\,x + \sum_{n=2}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + a_{n-2}\Big]x^n.
```

**Equations.** $a_2 = 0$, $a_3 = 0$, and $a_{n+2} = -\dfrac{a_{n-2}}{(n + 2)(n + 1)}$ for $n \ge 2$. The recurrence steps by **four**, so there are four chains. The chains starting at $a_2$ and $a_3$ are zero.

- From $a_0$: $a_4 = -\frac{a_0}{4\cdot 3} = -\frac{a_0}{12}$, $a_8 = -\frac{a_4}{8\cdot 7} = \frac{a_0}{672}$.
- From $a_1$: $a_5 = -\frac{a_1}{5\cdot 4} = -\frac{a_1}{20}$, $a_9 = -\frac{a_5}{9\cdot 8} = \frac{a_1}{1440}$.

```math
y_1 = 1 - \frac{x^4}{12} + \frac{x^8}{672} - \cdots, \qquad y_2 = x - \frac{x^5}{20} + \frac{x^9}{1440} - \cdots.
```

### P21.B3

**Combine.**

```math
\begin{aligned}
(1 - x^2)y'' &= \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n - \sum_{n=0}^{\infty} n(n - 1)\,a_nx^n, \\
-2xy' &= -\sum_{n=0}^{\infty} 2n\,a_nx^n, \qquad 6y = \sum_{n=0}^{\infty} 6a_nx^n.
\end{aligned}
```

The coefficient of $x^n$ is $(n + 2)(n + 1)a_{n+2} - (n^2 + n - 6)a_n$, and $n^2 + n - 6 = (n + 3)(n - 2)$:

```math
a_{n+2} = \frac{(n + 3)(n - 2)}{(n + 2)(n + 1)}\,a_n.
```

**Even chain.** $a_2 = \frac{3\cdot(-2)}{2\cdot 1}a_0 = -3a_0$. At $n = 2$ the factor $n - 2$ is zero, so $a_4 = 0$ and the chain stops:

```math
y_1 = 1 - 3x^2.
```

Check: $(1 - x^2)(-6) - 2x(-6x) + 6(1 - 3x^2) = -6 + 6x^2 + 12x^2 + 6 - 18x^2 = 0$ ✓.

**Odd chain.** $a_3 = \frac{4\cdot(-1)}{3\cdot 2}a_1 = -\frac{2}{3}a_1$, $a_5 = \frac{6\cdot 1}{5\cdot 4}a_3 = -\frac{1}{5}a_1$:

```math
y_2 = x - \frac{2}{3}x^3 - \frac{1}{5}x^5 - \cdots.
```

### P21.B4

**Rewrite.** With $t = x - 1$, the equation is $y'' - ty = 0$.

**Combine.** $ty = \sum_{n=1}^{\infty} a_{n-1}t^n$. Peel off $n = 0$:

```math
2a_2 + \sum_{n=1}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} - a_{n-1}\Big]t^n = 0.
```

So $a_2 = 0$ and $a_{n+2} = \dfrac{a_{n-1}}{(n + 2)(n + 1)}$, three chains, the one from $a_2$ being zero.

- From $a_0$: $a_3 = \frac{a_0}{3\cdot 2} = \frac{a_0}{6}$, $a_6 = \frac{a_3}{6\cdot 5} = \frac{a_0}{180}$.
- From $a_1$: $a_4 = \frac{a_1}{4\cdot 3} = \frac{a_1}{12}$, $a_7 = \frac{a_4}{7\cdot 6} = \frac{a_1}{504}$.

```math
\begin{aligned}
y_1 &= 1 + \frac{(x - 1)^3}{6} + \frac{(x - 1)^6}{180} + \cdots, \\
y_2 &= (x - 1) + \frac{(x - 1)^4}{12} + \frac{(x - 1)^7}{504} + \cdots.
\end{aligned}
```

### P21.B5

**Combine.** $2xy' = \sum 2na_nx^n$, so the coefficient of $x^n$ is $(n + 2)(n + 1)a_{n+2} + 2na_n + 2a_n = (n + 2)(n + 1)a_{n+2} + 2(n + 1)a_n$, and

```math
a_{n+2} = -\frac{2a_n}{n + 2}.
```

**Initial conditions.** $a_0 = 1$, $a_1 = 0$, so all odd coefficients are $0$. Even: $a_2 = -1$, $a_4 = -\frac{2a_2}{4} = \frac{1}{2}$, $a_6 = -\frac{2a_4}{6} = -\frac{1}{6}$. The pattern is $a_{2k} = \frac{(-1)^k}{k!}$:

```math
y = \sum_{k=0}^{\infty} \frac{(-1)^k x^{2k}}{k!} = \sum_{k=0}^{\infty} \frac{(-x^2)^k}{k!} = e^{-x^2}.
```

Check: $y' = -2xe^{-x^2}$, $y'' = (4x^2 - 2)e^{-x^2}$, and $y'' + 2xy' + 2y = (4x^2 - 2 - 4x^2 + 2)e^{-x^2} = 0$ ✓.

---

## C · Exam-style

### P21.C1

**(a)** $P(0) = 1 \ne 0$, so $0$ is ordinary. Write each piece with $x^n$:

```math
\begin{aligned}
y'' &= \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n, \\
-xy'' &= -\sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-1} = -\sum_{n=1}^{\infty} (n + 1)n\,a_{n+1}\,x^n = -\sum_{n=0}^{\infty} (n + 1)n\,a_{n+1}\,x^n, \\
xy' - y &= \sum_{n=0}^{\infty} (n - 1)\,a_nx^n.
\end{aligned}
```

**Recurrence:**

```math
(n + 2)(n + 1)\,a_{n+2} - (n + 1)n\,a_{n+1} + (n - 1)\,a_n = 0.
```

**(b)** **$(a_0, a_1) = (0, 1)$:** $n = 0$: $2a_2 - 0 - a_0 = 0$, so $a_2 = 0$. $n = 1$: $6a_3 - 2a_2 + 0 = 0$, so $a_3 = 0$. Once two consecutive coefficients are zero, all later ones are too. So $y = x$.

**$(a_0, a_1) = (1, 1)$:**
- $n = 0$: $2a_2 - 0 - 1 = 0$, so $a_2 = \frac{1}{2}$.
- $n = 1$: $6a_3 - 2a_2 + 0 = 0$, so $a_3 = \frac{1}{6}$.
- $n = 2$: $12a_4 - 6a_3 + a_2 = 0$, so $12a_4 = 1 - \frac{1}{2}$ and $a_4 = \frac{1}{24}$.

The coefficients are $\frac{1}{n!}$: this is $e^x$. (In general, $a_n = \frac{1}{n!}$ satisfies the recurrence: divide it by $\frac{1}{n!}$ to get $1 - n + (n - 1) = 0$.)

**(c)** $y = c_1x + c_2e^x$. Check $e^x$: $(1 - x)e^x + xe^x - e^x = 0$ ✓. Check $x$: $0 + x - x = 0$ ✓.

### P21.C2

The sum $\sum a_{n-2}x^n$ came from shifting $x^2y = \sum_{n=0}^{\infty} a_nx^{n+2}$, so it **starts at $n = 2$**. There is no $a_{-2}$ (or $a_{-1}$): the student combined sums with different starting indices. Peel off the $n = 0$ and $n = 1$ terms of $y''$ instead:

```math
2a_2 + 6a_3\,x + \sum_{n=2}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + a_{n-2}\Big]x^n = 0.
```

So $a_2 = 0$ and $a_3 = 0$ (see P21.B2).

### P21.C3

**Rewrite.** With $t = x - 1$, $x = 1 + t$, and $y'' + (1 + t)y = 0$.

**Combine.** $(1 + t)y = \sum_{n=0}^{\infty} a_nt^n + \sum_{n=1}^{\infty} a_{n-1}t^n$. Peeling off $n = 0$:

```math
2a_2 + a_0 = 0, \qquad (n + 2)(n + 1)\,a_{n+2} + a_n + a_{n-1} = 0\quad (n \ge 1).
```

**Initial conditions.** $a_0 = y(1) = 1$, $a_1 = y'(1) = 0$.
- $a_2 = -\frac{1}{2}$.
- $n = 1$: $6a_3 + a_1 + a_0 = 0$, so $a_3 = -\frac{1}{6}$.
- $n = 2$: $12a_4 + a_2 + a_1 = 0$, so $a_4 = \frac{1}{24}$.

```math
y \approx 1 - \frac{1}{2}(x - 1)^2 - \frac{1}{6}(x - 1)^3 + \frac{1}{24}(x - 1)^4.
```

### P21.C4

**Recurrence.** $y' = \sum (n + 1)a_{n+1}x^n$, so

```math
(n + 2)(n + 1)\,a_{n+2} - 2(n + 1)\,a_{n+1} + a_n = 0.
```

**$(1, 1)$:**
- $2a_2 = 2a_1 - a_0 = 1$, so $a_2 = \frac{1}{2}$.
- $6a_3 = 4a_2 - a_1 = 1$, so $a_3 = \frac{1}{6}$.
- $12a_4 = 6a_3 - a_2 = \frac{1}{2}$, so $a_4 = \frac{1}{24}$.

This is $e^x$.

**$(0, 1)$:**
- $2a_2 = 2$, so $a_2 = 1$.
- $6a_3 = 4 - 1 = 3$, so $a_3 = \frac{1}{2}$.
- $12a_4 = 3 - 1 = 2$, so $a_4 = \frac{1}{6}$.

So $y = x + x^2 + \frac{x^3}{2} + \frac{x^4}{6} + \cdots = x\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots\right) = xe^x$.

**Comparison.** Chapter 09: $r^2 - 2r + 1 = (r - 1)^2$, a repeated root, so the solutions are $e^x$ and $xe^x$. Same answer.

---

## D · Challenge

### P21.D1

**Base case.** $`a_0 = 1 = \frac{(-1)^0}{2^0\,0!}`$ ✓.

**Step.** Suppose $a_{2k} = \frac{(-1)^k}{2^kk!}$. The recurrence with $n = 2k$ gives

```math
a_{2k+2} = -\frac{a_{2k}}{2k + 2} = -\frac{(-1)^k}{2^kk!\cdot 2(k + 1)} = \frac{(-1)^{k+1}}{2^{k+1}(k + 1)!}. \checkmark
```

So $y_1 = \sum \frac{(-1)^kx^{2k}}{2^kk!} = \sum \frac{(-x^2/2)^k}{k!} = e^{-x^2/2}$.

### P21.D2

**(a)** $-2xy' = -\sum 2na_nx^n$, so the coefficient of $x^n$ is $(n + 2)(n + 1)a_{n+2} - 2(n - \lambda)a_n$, and

```math
a_{n+2} = \frac{2(n - \lambda)}{(n + 2)(n + 1)}\,a_n.
```

**(b)** If $\lambda$ is a non-negative integer, take the chain with the same parity as $\lambda$ (even chain if $\lambda$ is even, odd chain if odd), starting from a nonzero $a_0$ or $a_1$. For $n < \lambda$ in that chain the factor $n - \lambda \ne 0$, so $a_\lambda \ne 0$. At $n = \lambda$ the factor is zero, so $a_{\lambda+2} = 0$, and every later coefficient in the chain is zero. That solution is a polynomial of degree exactly $\lambda$.

**(c)** $\lambda = 4$, even chain, $a_0 = 1$:

```math
a_2 = \frac{2(0 - 4)}{2} = -4, \qquad a_4 = \frac{2(2 - 4)}{12}\,a_2 = \frac{-4}{12}\cdot(-4) = \frac{4}{3}, \qquad a_6 = 0.
```

```math
y = 1 - 4x^2 + \frac{4}{3}x^4.
```

(These are, up to a constant factor, the **Hermite polynomials**. Example 21.3 was the case $\lambda = 3$.)

### P21.D3

Take the chain $a_0, a_3, a_6, \ldots$ (the others are similar). Consecutive nonzero terms are $a_{n-1}x^{n-1}$ and $a_{n+2}x^{n+2}$, and by the recurrence

```math
\left\lvert\frac{a_{n+2}x^{n+2}}{a_{n-1}x^{n-1}}\right\rvert = \frac{2\lvert x\rvert^3}{(n + 2)(n + 1)} \to 0 \quad\text{as } n \to \infty,
```

for every fixed $x$. The ratio test then says the series converges for every $x$: the radius is $\infty$.

---

[Back to the problems](../../practice/4-power-series/21-series-solutions.md) · [Back to Chapter 21](../../notes/4-power-series/21-series-solutions.md)
