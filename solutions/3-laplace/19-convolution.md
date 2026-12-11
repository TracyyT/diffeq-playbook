# Solutions 19 · Convolution

> Problems: [practice/3-laplace/19-convolution.md](../../practice/3-laplace/19-convolution.md) · Notes: [Chapter 19](../../notes/3-laplace/19-convolution.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch19_convolution.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $t^3/3$ |
| A2 | $e^t - 1$ |
| A3 | $\dfrac{2}{s^3(s-4)}$, $s > 4$ |
| A4 | $\dfrac{3}{s(s^2+9)}$, $s > 0$ |
| A5 | $`\int_0^t e^{-2(t-\tau)}\cos\tau\,d\tau`$ |
| A6 | false; e.g. $`t * 1 = t^2/2`$ |
| B1 | $te^{-t}$ |
| B2 | $e^t - 1 - t$ |
| B3 | $\frac{1}{2}u_3(t)\left(e^{2(t-3)} - 1\right)$ |
| B4 | $\frac{1}{4}(1 - \cos 2t)$ |
| B5 | $\dfrac{6}{s^4(s+1)}$, $s > 0$ |
| B6 | $\frac{1}{4}\left(e^t - e^{-3t}\right)$ |
| C1 | $`y = \frac{1}{2}e^{-t}\sin 2t + \frac{1}{2}\int_0^t e^{-(t-\tau)}\sin\big(2(t-\tau)\big)\,g(\tau)\,d\tau`$ |
| C2 | $y = 1 - e^{-t}\cos 2t$ |
| C3 | $\frac{1}{2}t\sin t$ |
| C4 | $t^3/6$ |
| C5 | $y = u_2(t)\big(1 - \cos(t-2)\big)$ |
| D1 | $y = 1 + \frac{t^2}{2}$ |
| D2 | $\frac{t^{n-1}}{(n-1)!}$ |
| D3 | $y = e^{-t}$ |
| D4 | (argument) |

---

## A · Warm-up

### P19.A1

$f = 1$, so $f(t - \tau) = 1$:

```math
1 * t^2 = \int_0^t \tau^2\,d\tau = \frac{t^3}{3}.
```

### P19.A2

Either order works, but putting the shift on the 1 is easiest. By commutativity $`e^t * 1 = 1 * e^t`$:

```math
\int_0^t 1\cdot e^{\tau}\,d\tau = e^t - 1.
```

(The other order gives $`\int_0^t e^{t-\tau}\,d\tau = \big[-e^{t-\tau}\big]_0^t = -1 + e^t`$, the same thing.)

### P19.A3

```math
\mathcal{L}\{t^2 * e^{4t}\} = \frac{2}{s^3}\cdot\frac{1}{s-4} = \frac{2}{s^3(s-4)}, \qquad s > 4.
```

### P19.A4

$`\int_0^t \sin 3\tau\,d\tau = (1 * \sin 3t)(t)`$, so

```math
\mathcal{L} = \frac{1}{s}\cdot\frac{3}{s^2+9} = \frac{3}{s(s^2+9)}, \qquad s > 0.
```

### P19.A5

The factors are the transforms of $e^{-2t}$ and $\cos t$:

```math
\mathcal{L}^{-1}\left\{\frac{1}{s+2}\cdot\frac{s}{s^2+1}\right\} = (e^{-2t} * \cos t)(t) = \int_0^t e^{-2(t-\tau)}\cos\tau\,d\tau.
```

### P19.A6

**False.** $`t * 1 = \int_0^t (t - \tau)\,d\tau = \frac{t^2}{2} \ne t`$. Convolving with 1 *integrates*. The identity for convolution is $\delta$, not 1.

---

## B · Core

### P19.B1

```math
e^{-t} * e^{-t} = \int_0^t e^{-(t-\tau)}e^{-\tau}\,d\tau = \int_0^t e^{-t}\,d\tau = te^{-t}.
```

The $\tau$'s cancel in the exponent, leaving a constant to integrate.

**Check.** $\frac{1}{s+1}\cdot\frac{1}{s+1} = \frac{1}{(s+1)^2}$, which inverts to $te^{-t}$ ✓.

### P19.B2

Put the shift on $t$ (or on $e^t$; both work):

```math
t * e^{t} = \int_0^t (t - \tau)e^{\tau}\,d\tau.
```

**Integrate by parts** with $u = t - \tau$, $dv = e^{\tau}d\tau$, so $du = -d\tau$, $v = e^{\tau}$:

```math
\Big[(t - \tau)e^{\tau}\Big]_0^t + \int_0^t e^{\tau}\,d\tau = (0 - t) + (e^t - 1) = e^t - 1 - t.
```

**Check.** $\frac{1}{s^2}\cdot\frac{1}{s-1} = \frac{A}{s} + \frac{B}{s^2} + \frac{C}{s-1}$. Cover-up: $C = 1$, $B = \frac{1}{-1} = -1$. From the $s^2$ coefficients, $A + C = 0$, so $A = -1$. This inverts to $-1 - t + e^t$ ✓.

### P19.B3

Integrand: $e^{2(t-\tau)}u_3(\tau)$.

- **$t < 3$:** $u_3(\tau) = 0$ on all of $[0, t]$, so the convolution is 0.
- **$t \ge 3$:** only $[3, t]$ contributes:

```math
\int_3^t e^{2(t-\tau)}\,d\tau = \Big[-\tfrac{1}{2}e^{2(t-\tau)}\Big]_{\tau=3}^{\tau=t} = -\tfrac{1}{2} + \tfrac{1}{2}e^{2(t-3)}.
```

```math
e^{2t} * u_3(t) = \tfrac{1}{2}u_3(t)\left(e^{2(t-3)} - 1\right).
```

### P19.B4

$\dfrac{1}{s(s^2+4)} = \dfrac{1}{s}\cdot\dfrac{1}{2}\cdot\dfrac{2}{s^2+4}$, the transform of $`1 * \frac{1}{2}\sin 2t`$:

```math
\int_0^t \tfrac{1}{2}\sin 2\tau\,d\tau = \Big[-\tfrac{1}{4}\cos 2\tau\Big]_0^t = \tfrac{1}{4}\left(1 - \cos 2t\right).
```

**Check.** $\dfrac{1}{s(s^2+4)} = \dfrac{A}{s} + \dfrac{Bs + C}{s^2+4}$ with $A = \frac{1}{4}$, $B = -\frac{1}{4}$, $C = 0$, which inverts to $\frac{1}{4} - \frac{1}{4}\cos 2t$ ✓.

### P19.B5

It's $`t^3 * e^{-t}`$ (the $(t - \tau)^3$ means $f = t^3$):

```math
\mathcal{L}\{f\} = \frac{3!}{s^4}\cdot\frac{1}{s+1} = \frac{6}{s^4(s+1)}, \qquad s > 0.
```

### P19.B6

**Convolution.** The factors are the transforms of $e^t$ and $e^{-3t}$:

```math
e^{t} * e^{-3t} = \int_0^t e^{t-\tau}e^{-3\tau}\,d\tau = e^{t}\int_0^t e^{-4\tau}\,d\tau = e^t\cdot\frac{1 - e^{-4t}}{4} = \frac{e^t - e^{-3t}}{4}.
```

**Cover-up.** At $s = 1$: $\frac{1}{4}$. At $s = -3$: $\frac{1}{-4}$. So the inverse is $\frac{1}{4}e^t - \frac{1}{4}e^{-3t}$ ✓.

---

## C · Exam-style

### P19.C1

**Transform.** With $y(0) = 0$, $y'(0) = 1$:

```math
(s^2Y - 1) + 2sY + 5Y = G(s)
\quad\Longrightarrow\quad
Y = \frac{1}{s^2+2s+5} + \frac{1}{s^2+2s+5}\,G(s).
```

**The impulse response.** $s^2 + 2s + 5 = (s+1)^2 + 2^2$, so

```math
h(t) = \mathcal{L}^{-1}\left\{\frac{1}{2}\cdot\frac{2}{(s+1)^2+2^2}\right\} = \tfrac{1}{2}e^{-t}\sin 2t.
```

Here the initial-condition part *is* $h$, because the initial conditions ($y = 0$, $y' = 1$) are exactly the state just after a unit kick.

**Answer.**

```math
y(t) = \tfrac{1}{2}e^{-t}\sin 2t + \frac{1}{2}\int_0^t e^{-(t-\tau)}\sin\big(2(t-\tau)\big)\,g(\tau)\,d\tau.
```

### P19.C2

With $g = 5$, the convolution is $`5\int_0^t h(w)\,dw`$ (using commutativity), with $h(w) = \frac{1}{2}e^{-w}\sin 2w$. Use the transform rather than integrating by parts:

```math
\mathcal{L}\left\{5\int_0^t h\right\} = \frac{5}{s}\cdot\frac{1}{s^2+2s+5} = \frac{1}{s} - \frac{s + 2}{s^2+2s+5},
```

(partial fractions: $A = 1$, then $B = -1$, $C = -2$). With $s + 2 = (s+1) + \frac{1}{2}\cdot 2$:

```math
5\int_0^t h = 1 - e^{-t}\cos 2t - \tfrac{1}{2}e^{-t}\sin 2t.
```

**Add the free part.**

```math
y(t) = \tfrac{1}{2}e^{-t}\sin 2t + 1 - e^{-t}\cos 2t - \tfrac{1}{2}e^{-t}\sin 2t = 1 - e^{-t}\cos 2t.
```

**Checks.** $y(0) = 1 - 1 = 0$ ✓. $y' = e^{-t}\cos 2t + 2e^{-t}\sin 2t$, so $y'(0) = 1$ ✓. Substituting (with $y'' = e^{-t}(3\cos 2t - 4\sin 2t)$):

```math
y'' + 2y' + 5y = e^{-t}\big(3\cos 2t - 4\sin 2t + 2\cos 2t + 4\sin 2t - 5\cos 2t\big) + 5 = 5 \;✓
```

### P19.C3

**Set up.** $`\sin t * \cos t = \int_0^t \sin(t - \tau)\cos\tau\,d\tau`$.

**Product-to-sum.** $\sin A\cos B = \frac{1}{2}\big[\sin(A + B) + \sin(A - B)\big]$ with $A = t - \tau$, $B = \tau$:

```math
\frac{1}{2}\int_0^t\Big[\sin t + \sin(t - 2\tau)\Big]d\tau.
```

**Integrate.** The first piece is $t\sin t$. For the second, $`\int_0^t \sin(t - 2\tau)\,d\tau = \Big[\tfrac{1}{2}\cos(t - 2\tau)\Big]_0^t = \tfrac{1}{2}\cos(-t) - \tfrac{1}{2}\cos t = 0`$. So

```math
\sin t * \cos t = \tfrac{1}{2}t\sin t.
```

**The inverse.** $\dfrac{s}{(s^2+1)^2} = \dfrac{1}{s^2+1}\cdot\dfrac{s}{s^2+1}$, the transform of $`\sin t * \cos t`$:

```math
\mathcal{L}^{-1}\left\{\frac{s}{(s^2+1)^2}\right\} = \tfrac{1}{2}t\sin t.
```

### P19.C4

**The mistake.** The student used $f(t)$ instead of $f(t - \tau)$: the first factor should be $(t - \tau)$, not $t$.

**Correct.**

```math
t * t = \int_0^t (t - \tau)\tau\,d\tau = t\cdot\frac{t^2}{2} - \frac{t^3}{3} = \frac{t^3}{6}.
```

**Check.** $\frac{1}{s^2}\cdot\frac{1}{s^2} = \frac{1}{s^4} = \frac{1}{3!}\cdot\frac{3!}{s^4}$, which inverts to $\frac{t^3}{6}$ ✓. The student's $\frac{t^3}{2}$ would have transform $\frac{3}{s^4}$, three times too big.

### P19.C5

**Impulse response.** $\frac{1}{s^2+1}$ gives $h(t) = \sin t$. With zero initial conditions, $`y = h * g = \sin t * u_2(t)`$.

**Integrate.** Put the shift on $\sin$: the integrand is $\sin(t - \tau)u_2(\tau)$. For $t < 2$ it's 0. For $t \ge 2$:

```math
\int_2^t \sin(t-\tau)\,d\tau = \Big[\cos(t - \tau)\Big]_{\tau=2}^{\tau=t} = \cos 0 - \cos(t - 2) = 1 - \cos(t-2).
```

```math
y(t) = u_2(t)\big(1 - \cos(t-2)\big).
```

**The Chapter 17 way.** $Y = \frac{e^{-2s}}{s(s^2+1)}$, and $\frac{1}{s(s^2+1)} = \frac{1}{s} - \frac{s}{s^2+1}$ inverts to $1 - \cos t$. Delaying by 2 gives the same answer. Both are fine. Convolution is the one that still works when $g$ isn't specified.

---

## D · Challenge

### P19.D1

The integral is $`y * \sin t`$. Transform both sides, with $`Y = \mathcal{L}\{y\}`$:

```math
Y = \frac{1}{s} + Y\cdot\frac{1}{s^2+1}
\quad\Longrightarrow\quad
Y\left(1 - \frac{1}{s^2+1}\right) = \frac{1}{s}
\quad\Longrightarrow\quad
Y\cdot\frac{s^2}{s^2+1} = \frac{1}{s}.
```

```math
Y = \frac{s^2+1}{s^3} = \frac{1}{s} + \frac{1}{s^3}
\quad\Longrightarrow\quad
y(t) = 1 + \frac{t^2}{2}.
```

**Check.** $`\int_0^t\left(1 + \frac{\tau^2}{2}\right)\sin(t-\tau)\,d\tau = \frac{t^2}{2}`$ (it's $`\left(1 + \frac{t^2}{2}\right) * \sin t`$, whose transform is $\frac{s^2+1}{s^3}\cdot\frac{1}{s^2+1} = \frac{1}{s^3}$), so the right side is $1 + \frac{t^2}{2}$ ✓.

### P19.D2

**Directly.** $`1 * 1 = \int_0^t 1\,d\tau = t`$. Then $`(1 * 1) * 1 = t * 1 = \int_0^t (t - \tau)\,d\tau = \frac{t^2}{2}`$, and $`1 * (1 * 1) = 1 * t = \int_0^t \tau\,d\tau = \frac{t^2}{2}`$. They agree, as associativity promises.

**$n$ copies.** Each copy of 1 contributes a factor $\frac{1}{s}$, so $n$ copies have transform $\frac{1}{s^n} = \frac{1}{(n-1)!}\cdot\frac{(n-1)!}{s^n}$, which inverts to

```math
\underbrace{1 * 1 * \cdots * 1}_{n} = \frac{t^{n-1}}{(n-1)!}.
```

(Each convolution with 1 integrates once more: $1 \to t \to \frac{t^2}{2} \to \frac{t^3}{6} \to \cdots$)

### P19.D3

The integral is $`1 * y`$. Transform: $Y + \frac{Y}{s} = \frac{1}{s}$, so $Y\cdot\frac{s+1}{s} = \frac{1}{s}$ and

```math
Y = \frac{1}{s+1} \quad\Longrightarrow\quad y(t) = e^{-t}.
```

**Check.** $`e^{-t} + \int_0^t e^{-\tau}\,d\tau = e^{-t} + (1 - e^{-t}) = 1`$ ✓.

### P19.D4

From Example 19.4, $`(\sin * \sin)(t) = \frac{1}{2}(\sin t - t\cos t)`$. At $t = 2\pi$:

```math
\tfrac{1}{2}\big(\sin 2\pi - 2\pi\cos 2\pi\big) = \tfrac{1}{2}(0 - 2\pi) = -\pi.
```

**No contradiction.** The statement "$`f * g \ge 0`$" needs $f \ge 0$ and $g \ge 0$ everywhere on $[0, t]$. $\sin$ is negative on $(\pi, 2\pi)$, so the integrand $\sin(t - \tau)\sin\tau$ takes both signs and the total can be negative.

---

[Back to the problems](../../practice/3-laplace/19-convolution.md) · [Back to Chapter 19](../../notes/3-laplace/19-convolution.md)
