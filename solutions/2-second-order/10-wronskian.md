# Solutions 10 · The Wronskian and Fundamental Sets of Solutions

> Problems: [practice/2-second-order/10-wronskian.md](../../practice/2-second-order/10-wronskian.md) · Notes: [Chapter 10](../../notes/2-second-order/10-wronskian.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch10_wronskian.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $W = -6$ |
| A2 | $W = 2e^{2t}$ |
| A3 | $W = t$ |
| A4 | $(-3, 3)$ |
| B1 | $W = e^{2t} \ne 0$; $y = (1 + 2t)e^{t}$ |
| B2 | $W = 2t^3$; $y = 2t^3 - 2t$ |
| B3 | no: $W = 0$ |
| B4 | (a) $W = C/t^2$ (b) $W = Ce^{\cos t}$ |
| B5 | (a) $(-1, 4)$ (b) nothing: $q$ isn't defined near $t = 5$ |
| C1 | $W = 1/t$; $y = 2\cos(\ln t) - \sin(\ln t)$ |
| C2 | $W = C/t$ with $C = 1$ |
| C3 | $e^{t + 2} = e^2e^{t}$ is a multiple of $e^{t}$; $y = c_1e^{t} + c_2e^{-t}$ |
| C4 | $W = t$; $y = t - t\ln t$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P10.A1

$y_1 = e^{3t}$, $y_1' = 3e^{3t}$, $y_2 = e^{-3t}$, $y_2' = -3e^{-3t}$:

```math
W = e^{3t}\cdot(-3e^{-3t}) - 3e^{3t}\cdot e^{-3t} = -3 - 3 = -6.
```

### P10.A2

By the product rule,

```math
y_1' = e^{t}(\cos 2t - 2\sin 2t), \qquad y_2' = e^{t}(\sin 2t + 2\cos 2t).
```

Then, factoring out $e^{t}\cdot e^{t} = e^{2t}$,

```math
\begin{aligned}
W &= e^{2t}\big[\cos 2t\,(\sin 2t + 2\cos 2t) - (\cos 2t - 2\sin 2t)\sin 2t\big] \\
&= e^{2t}\big[\cos 2t\sin 2t + 2\cos^2 2t - \cos 2t\sin 2t + 2\sin^2 2t\big] \\
&= 2e^{2t}.
\end{aligned}
```

In general, $W[e^{\lambda t}\cos\mu t, e^{\lambda t}\sin\mu t] = \mu e^{2\lambda t}$, which is never zero when $\mu \ne 0$.

### P10.A3

$y_1 = t$, $y_1' = 1$, $y_2 = t\ln t$, $y_2' = \ln t + 1$:

```math
W = t(\ln t + 1) - 1\cdot t\ln t = t.
```

### P10.A4

Standard form:

```math
y'' + \frac{1}{t^2 - 9}\,y = \frac{\cos t}{t^2 - 9}.
```

Here $p = 0$, and $q$ and $g$ break where $t^2 - 9 = 0$, at $t = \pm 3$. The interval containing $t_0 = 0$ is $(-3, 3)$.

---

## B · Core

### P10.B1

**Solutions.** The characteristic equation is $r^2 - 2r + 1 = (r - 1)^2$, a double root $r = 1$, so $e^{t}$ and $te^{t}$ are solutions (Chapter 09).

**Wronskian.** $(te^{t})' = (1 + t)e^{t}$, so

```math
W = e^{t}(1 + t)e^{t} - e^{t}\cdot te^{t} = e^{2t} \ne 0.
```

The coefficients are constant, so continuous everywhere, and $`\{e^{t}, te^{t}\}`$ is a fundamental set.

**IVP.** $y = c_1e^{t} + c_2te^{t}$ and $y' = c_1e^{t} + c_2(1 + t)e^{t}$. At $t = 0$: $c_1 = 1$ and $c_1 + c_2 = 3$, so $c_2 = 2$.

```math
y = (1 + 2t)\,e^{t}.
```

### P10.B2

**(a)** For $y_1 = t$: $y_1' = 1$, $y_1'' = 0$, and $t^2(0) - 3t(1) + 3t = 0$ ✓.

For $y_2 = t^3$: $y_2' = 3t^2$, $y_2'' = 6t$, and

```math
t^2(6t) - 3t(3t^2) + 3t^3 = 6t^3 - 9t^3 + 3t^3 = 0. \checkmark
```

```math
W = t\cdot 3t^2 - 1\cdot t^3 = 2t^3,
```

which is positive for $t > 0$, so the pair is a fundamental set there.

**(b)** $y = c_1t + c_2t^3$, $y' = c_1 + 3c_2t^2$. At $t = 1$:

```math
c_1 + c_2 = 0, \qquad c_1 + 3c_2 = 4.
```

Subtracting: $2c_2 = 4$, so $c_2 = 2$ and $c_1 = -2$.

```math
y = 2t^3 - 2t.
```

**Check.** $y(1) = 0$ ✓, $y'(1) = 6 - 2 = 4$ ✓. (Abel: $p = -\frac{3}{t}$, so $W = Ce^{3\ln t} = Ct^3$, matching $2t^3$.)

### P10.B3

```math
W = e^{2t}\cdot 10e^{2t} - 2e^{2t}\cdot 5e^{2t} = 10e^{4t} - 10e^{4t} = 0.
```

**Not a fundamental set.** $5e^{2t}$ is a multiple of $e^{2t}$. For example, $y(0) = 0$, $y'(0) = 1$ would need $c_1 + 5c_2 = 0$ and $2c_1 + 10c_2 = 1$; the second is twice the first, so it would say $0 = 1$. A fundamental set is $`\{e^{2t}, e^{-2t}\}`$.

### P10.B4

**(a)** Divide by $t$: $y'' + \frac{2}{t}y' + t^2y = 0$, so $p = \frac{2}{t}$.

```math
W = Ce^{-\int \frac{2}{t}\,dt} = Ce^{-2\ln t} = \frac{C}{t^2}.
```

**(b)** Already in standard form with $p = \sin t$. Since $`\int \sin t\,dt = -\cos t`$,

```math
W = Ce^{-(-\cos t)} = Ce^{\cos t}.
```

Neither equation is easy to solve, but the Wronskian comes for free.

### P10.B5

**(a)** Standard form:

```math
y'' - \frac{t}{t + 1}\,y' + \frac{\ln(4 - t)}{t + 1}\,y = 0.
```

Trouble spots: $t = -1$ (division by zero) and $t \ge 4$ ($\ln(4 - t)$ needs $4 - t > 0$). The interval around $t_0 = 2$ is $(-1, 4)$.

**(b)** At $t = 5$, $\ln(4 - 5)$ isn't defined, and neither is $q$ on any interval around $5$. The theorem doesn't apply, so it guarantees nothing.

---

## C · Exam-style

### P10.C1

Write $u = \ln t$, so $u' = \frac{1}{t}$.

**(a)** For $y_1 = \cos u$:

```math
y_1' = -\frac{\sin u}{t}, \qquad y_1'' = \frac{-\cos u + \sin u}{t^2}.
```

(For $y_1''$, use the product rule on $-\sin u\cdot t^{-1}$: $-\cos u\cdot\frac{1}{t}\cdot\frac{1}{t} + \sin u\cdot\frac{1}{t^2}$.) Then

```math
t^2y_1'' + ty_1' + y_1 = (-\cos u + \sin u) - \sin u + \cos u = 0. \checkmark
```

For $y_2 = \sin u$: $y_2' = \frac{\cos u}{t}$ and $y_2'' = \frac{-\sin u - \cos u}{t^2}$, so

```math
t^2y_2'' + ty_2' + y_2 = (-\sin u - \cos u) + \cos u + \sin u = 0. \checkmark
```

**(b)** The standard form $y'' + \frac{1}{t}y' + \frac{1}{t^2}y = 0$ has $p$, $q$ continuous for $t > 0$, and

```math
W = \cos u\cdot\frac{\cos u}{t} - \left(-\frac{\sin u}{t}\right)\sin u = \frac{\cos^2 u + \sin^2 u}{t} = \frac{1}{t} \ne 0.
```

So $`\{\cos(\ln t), \sin(\ln t)\}`$ is a fundamental set on $t > 0$.

**(c)** At $t = 1$, $u = \ln 1 = 0$, so $\cos u = 1$ and $\sin u = 0$:

```math
y(1) = c_1 = 2, \qquad y'(1) = -c_1\sin 0 + c_2\cos 0 = c_2 = -1.
```

```math
y = 2\cos(\ln t) - \sin(\ln t).
```

The solution oscillates, but in $\ln t$ rather than $t$, so the oscillations get slower and slower as $t$ grows.

### P10.C2

From the standard form, $p = \frac{1}{t}$, so

```math
W = Ce^{-\int \frac{1}{t}\,dt} = Ce^{-\ln t} = \frac{C}{t}.
```

P10.C1(b) gave $W = \frac{1}{t}$, which has this form with $C = 1$.

### P10.C3

$e^{t + 2} = e^{2}\cdot e^{t}$, a constant multiple of $e^{t}$. "Different functions" isn't enough; they must not be multiples of each other. The Wronskian confirms it:

```math
W = e^{t}\cdot e^{t + 2} - e^{t}\cdot e^{t + 2} = 0.
```

The student's formula is really $(c_1 + e^2c_2)e^{t}$, one constant in disguise, and it misses solutions like $e^{-t}$. The roots of $r^2 - 1 = 0$ are $\pm 1$, so a correct general solution is

```math
y = c_1e^{t} + c_2e^{-t}.
```

### P10.C4

**(a)** For $y_1 = t$: $t^2(0) - t(1) + t = 0$ ✓. For $y_2 = t\ln t$: $y_2' = \ln t + 1$, $y_2'' = \frac{1}{t}$, and

```math
t^2\cdot\frac{1}{t} - t(\ln t + 1) + t\ln t = t - t\ln t - t + t\ln t = 0. \checkmark
```

The standard form $y'' - \frac{1}{t}y' + \frac{1}{t^2}y = 0$ is continuous for $t > 0$, and

```math
W = t(\ln t + 1) - 1\cdot t\ln t = t \ne 0.
```

So the pair is a fundamental set on $t > 0$. (This is the same Wronskian as P10.A3.)

**(b)** $p = -\frac{1}{t}$, so $`W = Ce^{\int \frac{1}{t}\,dt} = Ce^{\ln t} = Ct`$. It matches with $C = 1$.

**(c)** $y = c_1t + c_2t\ln t$, $y' = c_1 + c_2(\ln t + 1)$. At $t = 1$: $c_1 = 1$ and $c_1 + c_2 = 0$, so $c_2 = -1$.

```math
y = t - t\ln t.
```

**Check.** $y(1) = 1$ ✓, $y'(1) = 1 - (0 + 1) = 0$ ✓.

---

## D · Challenge

### P10.D1

Since $W(t_0) = 0$, the system

```math
\begin{aligned}
k_1\,y_1(t_0) + k_2\,y_2(t_0) &= 0, \\
k_1\,y_1'(t_0) + k_2\,y_2'(t_0) &= 0
\end{aligned}
```

has a zero determinant, so it has a solution $(k_1, k_2)$ other than $(0, 0)$.

Let $u = k_1y_1 + k_2y_2$. By superposition, $u$ solves the equation, and by the choice of $k_1$, $k_2$, it has $u(t_0) = 0$ and $u'(t_0) = 0$. The zero function solves the same IVP. By **uniqueness**, $u = 0$ on all of $I$:

```math
k_1y_1(t) + k_2y_2(t) = 0 \quad\text{for every } t \text{ in } I,
```

with $k_1$, $k_2$ not both zero. That's the definition of linearly dependent.

### P10.D2

**(a)** $f' = 3t^2$. For $g$:
- if $t > 0$: $g = t^3 = f$, so $W = f f' - f' f = 0$;
- if $t < 0$: $g = -t^3 = -f$, so $W = f(-f') - f'(-f) = 0$;
- at $t = 0$: $f(0) = g(0) = 0$, and $g'(0) = \lim_{h\to 0}\frac{\lvert h\rvert^3}{h} = 0$, so $W(0) = 0$.

**(b)** Suppose $k_1t^3 + k_2\lvert t\rvert^3 = 0$ for all $t$. At $t = 1$: $k_1 + k_2 = 0$. At $t = -1$: $-k_1 + k_2 = 0$. Together these give $k_1 = k_2 = 0$. So $f$ and $g$ are independent on $(-\infty, \infty)$, even though $W = 0$ everywhere.

**(c)** P10.D1 is about **solutions** of one equation $y'' + p(t)y' + q(t)y = 0$ with $p$, $q$ continuous. The functions $f$ and $g$ can't both be such solutions on an interval containing $0$: both have value $0$ and slope $0$ at $t = 0$, so by uniqueness both would equal the zero function, and they don't. The lesson: for arbitrary functions, $W = 0$ doesn't prove dependence. It only does for solutions.

### P10.D3

Differentiate $W = y_1y_2' - y_1'y_2$ with the product rule. The middle terms cancel:

```math
W' = y_1'y_2' + y_1y_2'' - y_1''y_2 - y_1'y_2' = y_1y_2'' - y_1''y_2.
```

Each $y_i$ solves the equation, so $y_i'' = -py_i' - qy_i$. Substitute:

```math
\begin{aligned}
W' &= y_1\big(-py_2' - qy_2\big) - \big(-py_1' - qy_1\big)y_2 \\
&= -p\,y_1y_2' - q\,y_1y_2 + p\,y_1'y_2 + q\,y_1y_2 \\
&= -p\,\big(y_1y_2' - y_1'y_2\big) = -p\,W.
\end{aligned}
```

The $q$ terms cancel, which is why $q$ never appears in Abel's formula. Now $W' = -pW$ is separable (or first-order linear). If $W \ne 0$, then $\frac{W'}{W} = -p$, so $`\ln\lvert W\rvert = -\int p\,dt + K`$ and

```math
W = Ce^{-\int p\,dt}.
```

$C = 0$ covers the solution $W = 0$.

---

[Back to the problems](../../practice/2-second-order/10-wronskian.md) · [Back to Chapter 10](../../notes/2-second-order/10-wronskian.md)
