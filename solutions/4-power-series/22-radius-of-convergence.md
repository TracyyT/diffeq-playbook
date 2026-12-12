# Solutions 22 · General Solutions and the Radius of Convergence

> Problems: [practice/4-power-series/22-radius-of-convergence.md](../../practice/4-power-series/22-radius-of-convergence.md) · Notes: [Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch22_radius_of_convergence.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | (a) $W(0) = -5$; fundamental (b) $W(0) = 0$; not fundamental |
| A2 | (a) $3$ (b) $2$ (c) $\sqrt{2}$ (d) $\infty$ |
| A3 | $2 - x - x^2 + \frac{1}{3}x^3 + \frac{1}{4}x^4$ |
| A4 | $y''(0) = 1$, $y'''(0) = 1$; $y \approx 1 + \frac{1}{2}x^2 + \frac{1}{6}x^3$ |
| B1 | $\sqrt{13}$, $3$, $5$ |
| B2 | (a) $-1$, $\frac{1}{2} \pm \frac{\sqrt{3}}{2}i$ (b) $1$, $1$, $2$ (c) only $x_0 = -3$ |
| B3 | $1 + x - x^2 - \frac{1}{6}x^3 - \frac{1}{120}x^5$; $\rho = \infty$ |
| B4 | $1 - \frac{1}{2}x^2 + \frac{1}{12}x^4$; $\rho = \infty$ |
| B5 | (a) $\infty$ (b) $1$ |
| C1 | (a) $2$ (c) $2 - \frac{1}{2}x^2$, all $x$ (d) $x - \frac{1}{12}x^3 - \frac{1}{240}x^5$; radius exactly $2$ |
| C2 | $1 - \frac{1}{6}(x - 1)^3 + \frac{1}{24}(x - 1)^4$; $\rho \ge 1$ |
| C3 | see solutions |
| C4 | (b) $\sqrt{2}$ and $1$ (c) $y = x^2 + 2x + 2$ |
| D1 | $W = 1 - \frac{1}{2}x^2 + \cdots$ |
| D2 | (a) $\frac{\pi}{2}$ (b) $\pi$ (c) $\infty$ |
| D3 | see solutions |

---

## A · Warm-up

### P22.A1

$W(0) = a_0b_1 - a_1b_0$.

**(a)** $1\cdot 1 - 2\cdot 3 = -5 \ne 0$: a fundamental set.

**(b)** $2\cdot 2 - (-1)(-4) = 4 - 4 = 0$: **not** a fundamental set. Indeed $`(-4, 2) = -2\,(2, -1)`$, so the second solution is $-2$ times the first.

### P22.A2

**(a)** Zeros $\pm 3$, both at distance $3$: $\rho \ge 3$.

**(b)** Zeros $\pm 2i$, at distance $2$: $\rho \ge 2$.

**(c)** $x = \frac{-2 \pm \sqrt{4 - 8}}{2} = -1 \pm i$, at distance $\sqrt{1 + 1} = \sqrt{2}$: $\rho \ge \sqrt{2}$.

**(d)** $P = 1$ has no zeros: $\rho = \infty$.

### P22.A3

$a_0 = 2$, $a_1 = -1$, so $y = 2y_1 - y_2$:

```math
\begin{aligned}
2y_1 &= 2 - x^2 + \frac{1}{4}x^4 - \cdots, \\
-y_2 &= -x + \frac{1}{3}x^3 - \frac{1}{15}x^5 + \cdots, \\
y &= 2 - x - x^2 + \frac{1}{3}x^3 + \frac{1}{4}x^4 - \cdots.
\end{aligned}
```

### P22.A4

$y''(0) = e^0\cdot y(0) = 1$. Differentiate: $y''' = e^xy + e^xy'$, so $y'''(0) = 1 + 0 = 1$.

```math
y \approx 1 + \frac{1}{2!}x^2 + \frac{1}{3!}x^3 = 1 + \frac{1}{2}x^2 + \frac{1}{6}x^3.
```

---

## B · Core

### P22.B1

**Zeros.** $x = \frac{4 \pm \sqrt{16 - 52}}{2} = 2 \pm 3i$.

| $x_0$ | distance to $2 \pm 3i$ | $\rho \ge$ | guaranteed interval |
|---|---|---|---|
| $0$ | $\sqrt{2^2 + 3^2} = \sqrt{13}$ | $\sqrt{13}$ | $(-\sqrt{13}, \sqrt{13})$ |
| $2$ | $\sqrt{0 + 3^2} = 3$ | $3$ | $(-1, 5)$ |
| $-2$ | $\sqrt{4^2 + 3^2} = 5$ | $5$ | $(-7, 3)$ |

### P22.B2

**(a)** $1 + x = 0$ gives $x = -1$. $1 - x + x^2 = 0$ gives $x = \frac{1 \pm \sqrt{1 - 4}}{2} = \frac{1}{2} \pm \frac{\sqrt{3}}{2}i$.

**(b)** Distances. Write $w = \frac{1}{2} + \frac{\sqrt3}{2}i$ (its conjugate is at the same distance).

| $x_0$ | to $-1$ | to $w$ | $\rho \ge$ |
|---|---|---|---|
| $0$ | $1$ | $\sqrt{\frac{1}{4} + \frac{3}{4}} = 1$ | $1$ |
| $1$ | $2$ | $\sqrt{\frac{1}{4} + \frac{3}{4}} = 1$ | $1$ |
| $-3$ | $2$ | $\sqrt{\frac{49}{4} + \frac{3}{4}} = \sqrt{13}$ | $2$ |

**(c)** Only $x_0 = -3$. About $x_0 = 1$ the real zero suggests $2$, but the complex zeros are nearer and the answer is $1$. (About $0$, all three zeros are at distance $1$.)

### P22.B3

**Recurrence.** $-xy' = -\sum na_nx^n$, so the coefficient of $x^n$ is $(n + 2)(n + 1)a_{n+2} - na_n + 2a_n$, and

```math
a_{n+2} = \frac{(n - 2)\,a_n}{(n + 2)(n + 1)}.
```

**Even** ($a_0 = 1$): $a_2 = \frac{-2}{2}\cdot 1 = -1$, then $a_4 = \frac{0}{12}a_2 = 0$, and the even chain stops.

**Odd** ($a_1 = 1$): $a_3 = \frac{-1}{6}$, $a_5 = \frac{1}{20}a_3 = -\frac{1}{120}$.

```math
y = 1 + x - x^2 - \frac{1}{6}x^3 - \frac{1}{120}x^5 - \cdots.
```

**Radius.** $P = 1$ has no zeros, so the series converges for **every** $x$.

### P22.B4

$`y'' = -(\cos x)\,y`$.
- $y''(0) = -1$.
- $`y''' = (\sin x)\,y - (\cos x)\,y'`$, so $y'''(0) = 0 - 0 = 0$.
- $`y^{(4)} = (\cos x)\,y + 2(\sin x)\,y' - (\cos x)\,y''`$, so $y^{(4)}(0) = 1 + 0 - (-1) = 2$.

```math
y = 1 - \frac{1}{2!}x^2 + \frac{2}{4!}x^4 + \cdots = 1 - \frac{1}{2}x^2 + \frac{1}{12}x^4 + \cdots.
```

**Radius.** $q = \cos x$ has radius $\infty$, so the series converges for every $x$.

### P22.B5

**(a)** $P = 1$: $\rho = \infty$.

**(b)** $P = x$ has its zero at $0$, at distance $1$ from $x_0 = 1$: $\rho \ge 1$. The guaranteed interval is $(0, 2)$.

---

## C · Exam-style

### P22.C1

**(a)** $4 - x^2 = 0$ at $x = \pm 2$: $\rho \ge 2$.

**(b)**

```math
(4 - x^2)y'' + 2y = \sum_{n=0}^{\infty}\Big[4(n + 2)(n + 1)\,a_{n+2} - n(n - 1)\,a_n + 2a_n\Big]x^n.
```

Since $-n^2 + n + 2 = -(n - 2)(n + 1)$,

```math
a_{n+2} = \frac{(n - 2)(n + 1)}{4(n + 2)(n + 1)}\,a_n = \frac{(n - 2)\,a_n}{4(n + 2)}.
```

**(c)** $a_0 = 2$, $a_1 = 0$: $a_2 = \frac{-2}{8}\cdot 2 = -\frac{1}{2}$, $a_4 = 0$, so

```math
y = 2 - \frac{1}{2}x^2.
```

It's a polynomial, so it converges for **every** $x$, beyond the bound. Check: $(4 - x^2)(-1) + 2\left(2 - \frac{1}{2}x^2\right) = -4 + x^2 + 4 - x^2 = 0$ ✓.

**(d)** $a_0 = 0$, $a_1 = 1$: $a_3 = \frac{-1}{12}$, $a_5 = \frac{1}{20}a_3 = -\frac{1}{240}$:

```math
y = x - \frac{1}{12}x^3 - \frac{1}{240}x^5 - \cdots.
```

**Exact radius.** No odd coefficient is zero (the factor $n - 2$ vanishes only at even $n$). For consecutive terms of the odd chain,

```math
\left\lvert\frac{a_{n+2}x^{n+2}}{a_nx^n}\right\rvert = \frac{\lvert n - 2\rvert}{4(n + 2)}\,\lvert x\rvert^2 \to \frac{\lvert x\rvert^2}{4}.
```

The series converges when $\frac{\lvert x\rvert^2}{4} < 1$, that is $\lvert x\rvert < 2$, and diverges for $\lvert x\rvert > 2$. The radius is exactly $2$, equal to the bound. (In closed form this solution is $\frac{x}{2} + \frac{4 - x^2}{8}\ln\frac{2 + x}{2 - x}$, which has a logarithmic singularity at $x = \pm 2$.)

### P22.C2

**Derivatives at $x = 1$.** $`y'' = -(\ln x)\,y`$:
- $y''(1) = 0$, since $\ln 1 = 0$.
- $`y''' = -\frac{1}{x}y - (\ln x)\,y'`$, so $y'''(1) = -1$.
- $`y^{(4)} = \frac{1}{x^2}y - \frac{2}{x}y' - (\ln x)\,y''`$, so $y^{(4)}(1) = 1 - 0 - 0 = 1$.

```math
y = 1 - \frac{1}{3!}(x - 1)^3 + \frac{1}{4!}(x - 1)^4 + \cdots = 1 - \frac{1}{6}(x - 1)^3 + \frac{1}{24}(x - 1)^4 + \cdots.
```

**Radius.** $q = \ln x$ about $x_0 = 1$ has radius $1$ (it is undefined at $0$; its series is $(x - 1) - \frac{(x - 1)^2}{2} + \frac{(x - 1)^3}{3} - \cdots$). So $\rho \ge 1$.

### P22.C3

**(a)** It has no **real** singular points, but $x^2 + 1 = 0$ at $\pm i$, at distance $1$ from $0$. The theorem only guarantees $\lvert x\rvert < 1$. (Example 21.4 is of this type, and its arctangent solution really does stop at $1$.)

**(b)** No contradiction: $\rho \ge 1$ is a **lower** bound for every solution. Some solutions converge further; the other solution, with $\arctan x$, does not.

**(c)** The theorem gives $\rho \ge 5$, i.e. convergence for $\lvert x\rvert < 5$. It says nothing about divergence for $\lvert x\rvert > 5$: a particular solution may converge further.

### P22.C4

**(a)** $x^2 + 2x + 2 = (x + 1)^2 + 1 = t^2 + 1$, and $\frac{d}{dx} = \frac{d}{dt}$, so the equation is $(1 + t^2)y'' - 2y = 0$: Example 21.4. Its solutions $1 + t^2$ and $t + (1 + t^2)\arctan t$ give

```math
y = c_1\,(x^2 + 2x + 2) + c_2\Big[(x + 1) + (x^2 + 2x + 2)\arctan(x + 1)\Big].
```

(The factor $\frac{1}{2}$ from Example 21.4 is absorbed into $c_2$.)

**(b)** Zeros of $P$: $-1 \pm i$. From $x_0 = 0$: $\sqrt{1 + 1} = \sqrt{2}$. From $x_0 = -1$: $1$.

**(c)** $y = x^2 + 2x + 2$ has $y(0) = 2$ and $y'(0) = 2$, so it solves the IVP. By uniqueness that's the answer: $c_1 = 1$, $c_2 = 0$.

---

## D · Challenge

### P22.D1

With $y_1 = 1 - \frac{x^2}{2} + \cdots$, $y_2 = x - \frac{x^3}{3} + \cdots$:

```math
\begin{aligned}
y_1y_2' &= \left(1 - \frac{x^2}{2}\right)(1 - x^2) + \cdots = 1 - \frac{3}{2}x^2 + \cdots, \\
y_1'y_2 &= (-x)(x) + \cdots = -x^2 + \cdots, \\
W &= 1 - \frac{3}{2}x^2 + x^2 + \cdots = 1 - \frac{1}{2}x^2 + \cdots.
\end{aligned}
```

And $`W(0)\,e^{-x^2/2} = 1\cdot\left(1 - \frac{x^2}{2} + \cdots\right)`$ ✓.

### P22.D2

**(a)** $q = \tan x = \frac{\sin x}{\cos x}$ blows up where $\cos x = 0$; the nearest such points are $\pm\frac{\pi}{2}$. $\rho \ge \frac{\pi}{2}$.

**(b)** Standard form: $q = \frac{1}{1 + e^x}$. Since $e^x > 0$, there are no real problems. But in the complex plane $e^z = -1$ at $z = i\pi(2k + 1)$, and the nearest of these, $\pm i\pi$, are at distance $\pi$. $\rho \ge \pi$.

**(c)** $q = e^{-x}\sin x$, a product of functions with radius $\infty$. $\rho = \infty$.

### P22.D3

Write the equation as $y'' = 2xy$. Differentiate $n$ times. By Leibniz, only two terms of $(xy)^{(n)}$ survive, because $x'' = 0$:

```math
y^{(n+2)} = 2\big(x\,y^{(n)} + n\,y^{(n-1)}\big).
```

At $x = 0$: $`y^{(n+2)}(0) = 2n\,y^{(n-1)}(0)`$ for $n \ge 1$, and $y''(0) = 0$ (so $a_2 = 0$).

Substitute $`y^{(k)}(0) = k!\,a_k`$:

```math
(n + 2)!\,a_{n+2} = 2n\,(n - 1)!\,a_{n-1} = 2\,n!\,a_{n-1} \quad\Rightarrow\quad a_{n+2} = \frac{2\,n!}{(n + 2)!}\,a_{n-1} = \frac{2a_{n-1}}{(n + 2)(n + 1)},
```

which is the recurrence of Example 21.2.

---

[Back to the problems](../../practice/4-power-series/22-radius-of-convergence.md) · [Back to Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md)
