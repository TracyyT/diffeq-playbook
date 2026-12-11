# Solutions 03 · Separable Equations

> Problems: [practice/1-first-order/03-separable-equations.md](../../practice/1-first-order/03-separable-equations.md) · Notes: [Chapter 03](../../notes/1-first-order/03-separable-equations.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch03_separable_equations.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | separable: (b), (c), (e), (f); not: (a), (d) |
| A2 | $y = Ce^{\sin t}$ |
| A3 | $y = \ln(e^{t} + C)$ |
| A4 | $y = 3$, $y = -3$ |
| B1 | $`y = \tan\!\left(t^2 + \frac{\pi}{4}\right)`$ on $-\frac{\sqrt\pi}{2} < t < \frac{\sqrt\pi}{2}$ |
| B2 | $y = -\sqrt{t^3 + t + 2}$ on $(-1, \infty)$ |
| B3 | $y = \dfrac{1}{1 + e^{-t}}$ on $(-\infty, \infty)$ |
| B4 | $y = \sqrt{2t + 2\ln t + 2}$ on $`(t^*, \infty)`$, $`t^* \approx 0.2785`$ |
| B5 | $e^{y} + y = t^2 + 1$ |
| C1 | $y = 2e^{t - t^2}$; max $2e^{1/4}$ at $t = \frac{1}{2}$ |
| C2 | $y = 1$; $y = 1 - \dfrac{1}{1 + \sin t}$ on $\left(-\frac{\pi}{2}, \frac{3\pi}{2}\right)$; $y \equiv 1$ |
| C3 | the answer is $y \equiv 0$ |
| C4 | $y = \dfrac{3 + e^{2t}}{1 + e^{2t}}$; limits $1$ and $3$ |
| D1 | $y = 5$, $y = -1$ |
| D2 | $y = \tan t - t$ on $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ |
| D3 | $y = \dfrac{y_0}{\sqrt{1 - 2y_0^2t}}$; blow-up at $t = \dfrac{1}{2y_0^2}$ |

---

## A · Warm-up

### P03.A1

- (a) $t + y$: a sum, doesn't factor. **Not separable.**
- (b) $te^y = (t)(e^y)$. **Separable.**
- (c) $t^2y + y = (t^2 + 1)(y)$. **Separable.**
- (d) $\sin(ty)$: no factoring into a $t$-part times a $y$-part. **Not separable.**
- (e) $e^{t+y} = (e^t)(e^y)$. **Separable.**
- (f) $t + ty = (t)(1 + y)$. **Separable.**

### P03.A2

Constant solution: $y \equiv 0$. Otherwise $\frac{1}{y}y' = \cos t$, so $\ln|y| = \sin t + C$ and $y = Ke^{\sin t}$ with $K \ne 0$. Including $K = 0$:

```math
y = Ce^{\sin t}, \qquad C \text{ any real number}.
```

### P03.A3

$y' = e^te^{-y}$. Since $e^{-y}$ is never 0, there are no constant solutions. Separate: $e^{y}y' = e^{t}$, so $e^{y} = e^{t} + C$ and

```math
y = \ln\left(e^{t} + C\right),
```

valid where $e^t + C > 0$ (for all $t$ if $C \ge 0$).

### P03.A4

$y^2 - 9 = 0$ at $y = \pm 3$. These are the constant solutions. (The factor $\sin t$ is zero only at isolated times, which doesn't give constant solutions.)

---

## B · Core

### P03.B1

$1 + y^2$ is never 0, so there are no constant solutions. Separate and integrate:

```math
\frac{y'}{1 + y^2} = 2t \quad\Longrightarrow\quad \arctan y = t^2 + C.
```

At $t = 0$: $\arctan 1 = \frac{\pi}{4} = C$. So $\arctan y = t^2 + \frac{\pi}{4}$, and

```math
y = \tan\!\left(t^2 + \frac{\pi}{4}\right).
```

**Interval.** $\arctan$ only takes values in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, so we need $t^2 + \frac{\pi}{4} < \frac{\pi}{2}$, i.e. $t^2 < \frac{\pi}{4}$:

```math
-\frac{\sqrt{\pi}}{2} < t < \frac{\sqrt{\pi}}{2} \qquad (\text{about } |t| < 0.886).
```

At the endpoints, $\tan$ blows up.

### P03.B2

The right side is never 0, so there are no constant solutions. Separate: $`2y\,y' = 3t^2 + 1`$, so $y^2 = t^3 + t + C$. At $t = 1$: $4 = 1 + 1 + C$, so $C = 2$:

```math
y^2 = t^3 + t + 2.
```

**Sign.** $y(1) = -2 < 0$, so take the negative root: $y = -\sqrt{t^3 + t + 2}$.

**Interval.** We need $t^3 + t + 2 > 0$ (strictly, because the ODE divides by $y$). Try $t = -1$: $-1 - 1 + 2 = 0$, so $(t + 1)$ is a factor:

```math
t^3 + t + 2 = (t + 1)(t^2 - t + 2).
```

The quadratic has discriminant $1 - 8 < 0$, so it's always positive. So the cubic is positive exactly when $t > -1$. The interval is $(-1, \infty)$, which contains $t = 1$ ✓.

### P03.B3

**Constant solutions:** $y = 0$ and $y = 1$.

**Separate, with partial fractions:** $\dfrac{1}{y(1-y)} = \dfrac{1}{y} + \dfrac{1}{1 - y}$. Integrate:

```math
\ln|y| - \ln|1 - y| = t + C \quad\Longrightarrow\quad \frac{y}{1 - y} = Ke^{t}.
```

At $t = 0$: $\frac{1/2}{1/2} = 1 = K$. Solve $\frac{y}{1-y} = e^t$: $y = e^t - ye^t$, so $y(1 + e^t) = e^t$ and

```math
y = \frac{e^{t}}{1 + e^{t}} = \frac{1}{1 + e^{-t}}.
```

Defined for all $t$. It rises from 0 to 1, trapped between the two constant solutions. (This is the logistic equation, studied in Chapter 07.)

### P03.B4

No constant solutions (the right side is never 0 for $t > 0$). Separate: $`y\,y' = \frac{t + 1}{t} = 1 + \frac{1}{t}`$, so

```math
\frac{y^2}{2} = t + \ln t + C \qquad (t > 0).
```

At $t = 1$: $2 = 1 + 0 + C$, so $C = 1$, and $y^2 = 2t + 2\ln t + 2$. Since $y(1) = 2 > 0$:

```math
y = \sqrt{2t + 2\ln t + 2}.
```

**Interval.** We need $t > 0$ and $t + \ln t + 1 > 0$. The function $t + \ln t + 1$ is increasing (derivative $1 + \frac{1}{t} > 0$), goes to $-\infty$ as $t \to 0^+$, and equals 2 at $t = 1$. So it has exactly one zero $`t^*`$. Newton's method or a calculator gives $`t^* \approx 0.2785`$. The interval is $`(t^*, \infty)`$.

### P03.B5

No constant solutions. Separate: $`(e^{y} + 1)\,y' = 2t`$, so $e^{y} + y = t^2 + C$. At $t = 0$, $y = 0$: $1 = C$.

```math
e^{y} + y = t^2 + 1.
```

**Why it defines $y$ for all $t$.** The function $\phi(y) = e^{y} + y$ is strictly increasing ($\phi' = e^y + 1 > 0$), and it goes to $-\infty$ as $y \to -\infty$ and to $+\infty$ as $y \to \infty$. So for any value of $t^2 + 1$ there's exactly one $y$ with $\phi(y) = t^2 + 1$. The denominator $e^y + 1$ is never 0, so the solution lives on $(-\infty, \infty)$.

---

## C · Exam-style

### P03.C1

**Constant solution:** $y \equiv 0$ (not our IVP).

**Solve.** $\frac{y'}{y} = 1 - 2t$, so $\ln|y| = t - t^2 + C$ and $y = Ke^{t - t^2}$. With $y(0) = 2$: $K = 2$.

```math
y = 2e^{t - t^2}, \qquad -\infty < t < \infty.
```

**Maximum.** From the ODE, $y' = (1 - 2t)y$, and $y > 0$ everywhere (it's 2 times an exponential). So:
- $y' > 0$ for $t < \frac{1}{2}$ (increasing);
- $y' < 0$ for $t > \frac{1}{2}$ (decreasing).

So $t = \frac{1}{2}$ is a **global** maximum, and the maximum value is

```math
y\!\left(\tfrac12\right) = 2e^{\frac12 - \frac14} = 2e^{1/4} \approx 2.568.
```

### P03.C2

**(a)** $(y - 1)^2 = 0$ at $y = 1$. So $y \equiv 1$ is the constant solution.

**(b)** Separate (for $y \ne 1$):

```math
\frac{y'}{(y-1)^2} = \cos t \quad\Longrightarrow\quad -\frac{1}{y - 1} = \sin t + C.
```

At $t = 0$, $y = 0$: $-\frac{1}{-1} = 1 = C$. So $-\frac{1}{y - 1} = 1 + \sin t$, giving $y - 1 = -\frac{1}{1 + \sin t}$ and

```math
y = 1 - \frac{1}{1 + \sin t}.
```

**Interval.** It breaks where $1 + \sin t = 0$, i.e. $\sin t = -1$, at $t = -\frac{\pi}{2}$ and $t = \frac{3\pi}{2}$ (the nearest such points on either side of 0). The interval is $\left(-\frac{\pi}{2}, \frac{3\pi}{2}\right)$. At both ends, $y \to -\infty$.

**(c)** $y(0) = 1$ is exactly the constant solution: $y \equiv 1$ for all $t$. The separated formula can't produce it (no value of $C$ gives $y = 1$), which is why step 1 matters.

### P03.C3

The student divided by $y^2$, which silently assumed $y \ne 0$. The initial condition $y(0) = 0$ is exactly the case that division excluded. Checking constant solutions first: $y^2 = 0$ at $y = 0$, so $y \equiv 0$ is a solution, and it satisfies $y(0) = 0$. **The IVP's solution is $y \equiv 0$, valid for all $t$.** The separated family simply doesn't contain it.

### P03.C4

**Constant solutions:** $y = 1$ and $y = 3$.

**Separate, with partial fractions.** By cover-up, $\dfrac{1}{(y-1)(y-3)} = \dfrac{1}{2}\left(\dfrac{1}{y - 3} - \dfrac{1}{y - 1}\right)$. Integrating:

```math
\frac{1}{2}\ln\left|\frac{y - 3}{y - 1}\right| = t + C \quad\Longrightarrow\quad \frac{y - 3}{y - 1} = Ke^{2t}.
```

At $t = 0$, $y = 2$: $\frac{-1}{1} = -1 = K$. Solve $y - 3 = -e^{2t}(y - 1)$:

```math
y\left(1 + e^{2t}\right) = 3 + e^{2t} \quad\Longrightarrow\quad y = \frac{3 + e^{2t}}{1 + e^{2t}}.
```

**Limits.** As $t \to \infty$, divide top and bottom by $e^{2t}$: $y \to \frac{0 + 1}{0 + 1} = 1$. As $t \to -\infty$, $e^{2t} \to 0$: $y \to \frac{3}{1} = 3$.

**Why it stays between 1 and 3.** The lines $y = 1$ and $y = 3$ are solutions, and solution curves can't cross (Chapter 02). Starting at $y = 2$, between them, the solution stays between them forever. It decreases throughout, since $(y - 1)(y - 3) < 0$ there.

---

## D · Challenge

### P03.D1

If $y \equiv c$, then $y' = 0$, and the right side is $g(t)h(c) = g(t)\cdot 0 = 0$. Both sides are 0 for every $t$, so $y \equiv c$ is a solution.

For $y' = \sin(t)(y - 5)(y + 1)$: $h(y) = (y - 5)(y + 1)$ vanishes at $y = 5$ and $y = -1$. Those are the constant solutions.

### P03.D2

**Substitute.** With $v = t + y$, $v' = 1 + y' = 1 + v^2$. That's separable:

```math
\frac{v'}{1 + v^2} = 1 \quad\Longrightarrow\quad \arctan v = t + C.
```

At $t = 0$: $v(0) = 0 + 0 = 0$, so $C = 0$ and $v = \tan t$. Back to $y$:

```math
y = v - t = \tan t - t.
```

**Interval.** $\tan t$ is defined on $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, the piece containing $t = 0$. **Check:** $y' = \sec^2 t - 1 = \tan^2 t$, and $(t + y)^2 = (\tan t)^2$ ✓.

### P03.D3

**Separate.** $y^{-3}y' = 1$, so $-\frac{1}{2y^2} = t + C$. At $t = 0$: $C = -\frac{1}{2y_0^2}$. So

```math
\frac{1}{y^2} = \frac{1}{y_0^2} - 2t = \frac{1 - 2y_0^2t}{y_0^2}
\quad\Longrightarrow\quad
y = \frac{y_0}{\sqrt{1 - 2y_0^2t}}
```

(positive root, since $y_0 > 0$).

**Blow-up.** The denominator hits 0 at

```math
t^* = \frac{1}{2y_0^2},
```

and $y \to \infty$ as $`t \to t^{*-}`$. The larger the starting value, the sooner it blows up: doubling $y_0$ cuts the blow-up time by a factor of 4. Compare $y' = y$, whose solutions grow exponentially but never blow up. The faster growth of $y^3$ makes the difference.

---

[Back to the problems](../../practice/1-first-order/03-separable-equations.md) · [Back to Chapter 03](../../notes/1-first-order/03-separable-equations.md)
