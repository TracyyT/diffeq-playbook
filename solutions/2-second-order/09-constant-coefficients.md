# Solutions 09 · Homogeneous Equations with Constant Coefficients

> Problems: [practice/2-second-order/09-constant-coefficients.md](../../practice/2-second-order/09-constant-coefficients.md) · Notes: [Chapter 09](../../notes/2-second-order/09-constant-coefficients.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch09_constant_coefficients.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $2r^2 - 5r + 3 = 0$; $r = 1, \frac{3}{2}$ |
| A2 | $y = c_1e^{3t} + c_2e^{-3t}$ |
| A3 | $y = c_1\cos 4t + c_2\sin 4t$ |
| A4 | $y = (c_1 + c_2t)e^{4t}$ |
| A5 | $b = -4$, $c = 29$; $y = e^{2t}(c_1\cos 5t + c_2\sin 5t)$ |
| B1 | $y = e^{t} - e^{-2t}$ |
| B2 | $y = e^{2t}\left(\cos 3t - \frac{2}{3}\sin 3t\right)$ |
| B3 | $y = (3 - t)e^{2t/3}$ |
| B4 | $y = c_1e^{(-1+\sqrt2)t} + c_2e^{(-1-\sqrt2)t}$; no |
| B5 | $y = e^{t-1} - e^{-(t-1)} = 2\sinh(t - 1)$ |
| C1 | $y = e^{-2t}(\cos t + 2\sin t)$; first zero at $t = \pi - \arctan\frac12 \approx 2.678$ |
| C2 | oscillate: $\lvert b\rvert < 6$; oscillate and decay: $0 < b < 6$ |
| C3 | $y = e^{t}(c_1\cos 2t + c_2\sin 2t)$ |
| C4 | $y = (1 + 3t)e^{-t}$; max $3e^{-2/3} \approx 1.54$ at $t = \frac{2}{3}$ |
| C5 | $y = c_1 + c_2e^{t} + c_3e^{-t}$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P09.A1

$2r^2 - 5r + 3 = (2r - 3)(r - 1) = 0$, so $r = 1$ and $r = \frac{3}{2}$.

### P09.A2

$r^2 - 9 = 0$ gives $r = \pm 3$:

```math
y = c_1e^{3t} + c_2e^{-3t}.
```

### P09.A3

$r^2 + 16 = 0$ gives $r = \pm 4i$, so $\lambda = 0$, $\mu = 4$:

```math
y = c_1\cos 4t + c_2\sin 4t.
```

### P09.A4

$r^2 - 8r + 16 = (r - 4)^2$, a double root at $r = 4$:

```math
y = (c_1 + c_2t)e^{4t}.
```

### P09.A5

The characteristic polynomial is $(r - (2 + 5i))(r - (2 - 5i)) = (r - 2)^2 + 25 = r^2 - 4r + 29$. So $b = -4$, $c = 29$, and

```math
y = e^{2t}(c_1\cos 5t + c_2\sin 5t).
```

---

## B · Core

### P09.B1

$r^2 + r - 2 = (r + 2)(r - 1)$, so $r = 1, -2$ and $y = c_1e^{t} + c_2e^{-2t}$.

Conditions: $c_1 + c_2 = 0$ and $c_1 - 2c_2 = 3$. Subtracting: $3c_2 = -3$, so $c_2 = -1$ and $c_1 = 1$.

```math
y = e^{t} - e^{-2t}.
```

### P09.B2

$r = \frac{4 \pm\sqrt{16 - 52}}{2} = 2 \pm 3i$, so $y = e^{2t}(c_1\cos 3t + c_2\sin 3t)$.

- $y(0) = c_1 = 1$.
- $y' = 2e^{2t}(c_1\cos 3t + c_2\sin 3t) + e^{2t}(-3c_1\sin 3t + 3c_2\cos 3t)$, so $y'(0) = 2c_1 + 3c_2 = 0$, giving $c_2 = -\frac{2}{3}$.

```math
y = e^{2t}\left(\cos 3t - \tfrac{2}{3}\sin 3t\right).
```

### P09.B3

$9r^2 - 12r + 4 = (3r - 2)^2$, a double root $r = \frac{2}{3}$. So $y = (c_1 + c_2t)e^{2t/3}$.

- $y(0) = c_1 = 3$.
- $y' = c_2e^{2t/3} + \frac{2}{3}(c_1 + c_2t)e^{2t/3}$, so $y'(0) = c_2 + \frac{2}{3}c_1 = c_2 + 2 = 1$, giving $c_2 = -1$.

```math
y = (3 - t)\,e^{2t/3}.
```

### P09.B4

$r^2 + 2r - 1 = 0$ gives $r = -1 \pm\sqrt2$:

```math
y = c_1e^{(-1+\sqrt2)t} + c_2e^{(-1-\sqrt2)t}.
```

**Not all solutions decay.** $-1 + \sqrt2 \approx 0.414 > 0$, so any solution with $c_1 \ne 0$ grows. Only the solutions with $c_1 = 0$ decay.

### P09.B5

$r = \pm 1$. Write the general solution centered at $t = 1$:

```math
y = c_1e^{t-1} + c_2e^{-(t-1)}.
```

(This is the same family, since $e^{t-1} = e^{-1}e^{t}$; it just rescales the constants.) At $t = 1$: $c_1 + c_2 = 0$ and $c_1 - c_2 = 2$, so $c_1 = 1$, $c_2 = -1$:

```math
y = e^{t-1} - e^{-(t-1)} = 2\sinh(t - 1).
```

---

## C · Exam-style

### P09.C1

**Roots.** $r = \frac{-4 \pm\sqrt{16 - 20}}{2} = -2 \pm i$. General solution: $y = e^{-2t}(c_1\cos t + c_2\sin t)$.

**Initial conditions.** $y(0) = c_1 = 1$. Then $y'(0) = -2c_1 + c_2 = 0$, so $c_2 = 2$:

```math
y = e^{-2t}(\cos t + 2\sin t).
```

**Long-term behavior.** The real part $-2 < 0$: the solution oscillates with angular frequency 1 while its amplitude shrinks like $`\sqrt5\,e^{-2t}`$. It tends to 0.

**First zero.** $e^{-2t} > 0$, so $y = 0$ exactly when $\cos t + 2\sin t = 0$, i.e. $\tan t = -\frac{1}{2}$. On $(0, \pi)$, $\tan t$ is negative only in $\left(\frac{\pi}{2}, \pi\right)$, so

```math
t = \pi - \arctan\tfrac{1}{2} \approx 2.678.
```

Before that, $\cos t + 2\sin t > 0$ (both terms are positive on $(0, \frac{\pi}{2}]$, and the expression stays positive until this zero).

### P09.C2

Solutions oscillate when the roots are complex: $b^2 - 36 < 0$, i.e. $-6 < b < 6$.

They also decay when the real part $-\frac{b}{2}$ is negative, i.e. $b > 0$. So **oscillate and decay** for $0 < b < 6$. ($b = 0$ gives undecaying oscillation; $-6 < b < 0$ gives growing oscillation.)

### P09.C3

For roots $\lambda \pm i\mu = 1 \pm 2i$, the real part $\lambda = 1$ goes in the exponential (for **both** terms), and the imaginary part $\mu = 2$ goes inside **both** trig functions. The student mixed them up in each term. Correct:

```math
y = e^{t}(c_1\cos 2t + c_2\sin 2t).
```

### P09.C4

$(r + 1)^2 = 0$, so $r = -1$ (double) and $y = (c_1 + c_2t)e^{-t}$. Then $y(0) = c_1 = 1$ and $y'(0) = c_2 - c_1 = 2$, so $c_2 = 3$:

```math
y = (1 + 3t)\,e^{-t}.
```

**Maximum.** $y' = 3e^{-t} - (1 + 3t)e^{-t} = (2 - 3t)e^{-t}$. That's positive for $t < \frac{2}{3}$ and negative after, so the maximum on $t \ge 0$ is at $t = \frac{2}{3}$:

```math
y\!\left(\tfrac{2}{3}\right) = 3e^{-2/3} \approx 1.540.
```

**Never zero for $t > 0$.** $e^{-t} > 0$ and $1 + 3t > 0$ for $t > 0$. (The only zero is at $t = -\frac{1}{3}$.) The solution rises, peaks, then decays toward 0 without crossing it.

### P09.C5

The characteristic equation is $r^3 - r = r(r - 1)(r + 1) = 0$, with roots $0, 1, -1$. Each root gives one solution; $r = 0$ gives $e^{0t} = 1$:

```math
y = c_1 + c_2e^{t} + c_3e^{-t}.
```

A third-order equation needs three constants.

---

## D · Challenge

### P09.D1

With $y = te^{rt}$: $y' = (1 + rt)e^{rt}$ and $y'' = (2r + r^2t)e^{rt}$. Then

```math
ay'' + by' + cy = \big[(ar^2 + br + c)\,t + (2ar + b)\big]e^{rt}.
```

- $ar^2 + br + c = 0$ because $r$ is a root (true for any root).
- $2ar + b = 0$ because $r = -\frac{b}{2a}$. **This is the step that needs the repeated root:** a root equals $-\frac{b}{2a}$ exactly when the discriminant is zero.

So $ay'' + by' + cy = 0$.

### P09.D2

Let $u = e^{\lambda t}\cos\mu t$. Then

```math
u' = e^{\lambda t}(\lambda\cos\mu t - \mu\sin\mu t), \qquad
u'' = e^{\lambda t}\big((\lambda^2 - \mu^2)\cos\mu t - 2\lambda\mu\sin\mu t\big).
```

Substitute into $u'' - 2\lambda u' + (\lambda^2 + \mu^2)u$ and collect. The $\cos\mu t$ coefficient is $(\lambda^2 - \mu^2) - 2\lambda^2 + (\lambda^2 + \mu^2) = 0$, and the $\sin\mu t$ coefficient is $-2\lambda\mu + 2\lambda\mu = 0$. So $u$ is a solution. The computation for $e^{\lambda t}\sin\mu t$ is the same with the roles of $\cos$ and $\sin$ swapped.

(Behind this: the coefficients are real, so the real and imaginary parts of the complex solution $e^{(\lambda + i\mu)t}$ are separately solutions.)

### P09.D3

The general solution is $y = c_1\cos 2t + c_2\sin 2t$.

**(a)** $y(0) = c_1 = 0$, so $y = c_2\sin 2t$. Then $y(\pi) = c_2\sin 2\pi = 0$ for **every** $c_2$. Infinitely many solutions: $y = c_2\sin 2t$.

**(b)** Again $c_1 = 0$, so $y = c_2\sin 2t$. But $`y\!\left(\frac{\pi}{2}\right) = c_2\sin\pi = 0 \ne 1`$ for every $c_2$. **No solution.**

**Why the difference from IVPs.** The existence and uniqueness theorem ([Chapter 10](../../notes/2-second-order/10-wronskian.md#101-existence-and-uniqueness-for-second-order-linear-equations)) covers *initial* conditions ($y$ and $y'$ at one time). Conditions at two different times aren't covered, and they can fail either way.

---

[Back to the problems](../../practice/2-second-order/09-constant-coefficients.md) · [Back to Chapter 09](../../notes/2-second-order/09-constant-coefficients.md)
