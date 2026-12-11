# Solutions 18 · Impulse Functions

> Problems: [practice/3-laplace/18-impulse-functions.md](../../practice/3-laplace/18-impulse-functions.md) · Notes: [Chapter 18](../../notes/3-laplace/18-impulse-functions.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch18_impulse_functions.py` (D2 is a short argument rather than a calculation).

## Answer key

| ID | Answer |
|---|---|
| A1 | $9$ |
| A2 | $0$ |
| A3 | $-\frac{1}{2}$ |
| A4 | $4e^{-7s}$, all $s$ |
| A5 | $`3\,\delta(t-2)`$ |
| A6 | $`10\,\delta(t-3)`$ |
| B1 | $e^{-s} - 3e^{-4s} + \dfrac{e^{-2s}}{s}$, $s > 0$ |
| B2 | $e^{2-2s}$, all $s$ |
| B3 | $\cos 2t + \frac{1}{2}u_1(t)\sin\big(2(t-1)\big)$ |
| B4 | $y = 2u_1(t)e^{-3(t-1)}$; $y$ jumps from 0 to 2 at $t = 1$ |
| B5 | $y = \frac{1}{5}u_2(t)\sin\big(5(t-2)\big)$ |
| B6 | $y = \cosh t + 2u_1(t)\sinh(t-1)$ |
| C1 | $y = e^{-2t} - e^{-4t} + 2u_1(t)\left(e^{-2(t-1)} - e^{-4(t-1)}\right)$ |
| C2 | $y = e^{-t}\cos 3t + u_1(t)e^{-(t-1)}\sin\big(3(t-1)\big)$ |
| C3 | $y = u_1(t)\big(1 - \cos(2(t-1))\big) + u_3(t)\sin\big(2(t-3)\big)$ |
| C4 | $T = \pi/4$, $k = 2$ |
| C5 | $y = u_2(t)\sin(t-2)$ |
| D1 | $`y = \frac{1}{\sqrt 2}u_1(t)\sin\!\left(\frac{t-1}{\sqrt 2}\right)`$; $y'$ jumps by $\frac{1}{2}$ |
| D2 | (argument) |
| D3 | (a) $y = 0$ for $t \ge 2\pi$ (b) $y = -2\sin t$ for $t \ge 3\pi$ |
| D4 | $h(t) = \frac{1}{3}e^{-2t}\sin 3t$ |

---

## A · Warm-up

### P18.A1

The impulse is at $t = 2$, inside $(-\infty, \infty)$, so sift: $2^3 + 1 = 9$.

### P18.A2

The impulse is at $t = 5$, outside $[0, 4]$. The integral is $0$.

### P18.A3

$\pi/3$ is inside $[0, \infty)$, so the integral is $\cos\left(\tfrac{2\pi}{3}\right) = -\tfrac{1}{2}$.

### P18.A4

```math
\mathcal{L}\{4\,\delta(t-7)\} = 4e^{-7s}, \qquad \text{all real } s.
```

### P18.A5

A bare exponential (no other function of $s$ attached) inverts to an impulse:

```math
\mathcal{L}^{-1}\{3e^{-2s}\} = 3\,\delta(t - 2).
```

### P18.A6

Only the value at $t = 3$ matters: $3^2 + 1 = 10$, so $`(t^2+1)\,\delta(t-3) = 10\,\delta(t-3)`$.

---

## B · Core

### P18.B1

Transform term by term:

```math
\mathcal{L}\{\delta(t-1)\} = e^{-s}, \qquad
\mathcal{L}\{3\,\delta(t-4)\} = 3e^{-4s}, \qquad
\mathcal{L}\{u_2(t)\} = \frac{e^{-2s}}{s}.
```

```math
F(s) = e^{-s} - 3e^{-4s} + \frac{e^{-2s}}{s}, \qquad s > 0.
```

The impulse terms work for every $s$, but the step needs $s > 0$, so the sum needs $s > 0$.

### P18.B2

Simplify first: $`e^{t}\,\delta(t-2) = e^{2}\,\delta(t-2)`$. Then

```math
\mathcal{L}\{e^{2}\,\delta(t-2)\} = e^{2}e^{-2s} = e^{2-2s}, \qquad \text{all real } s.
```

### P18.B3

Split the fraction:

```math
\frac{s + e^{-s}}{s^2 + 4} = \frac{s}{s^2+4} + e^{-s}\cdot\frac{1}{2}\cdot\frac{2}{s^2+4}.
```

The first part inverts to $\cos 2t$. For the second, $\frac{2}{s^2+4}$ inverts to $\sin 2t$; then shift by 1.

```math
\mathcal{L}^{-1}\left\{\frac{s + e^{-s}}{s^2+4}\right\} = \cos 2t + \tfrac{1}{2}u_1(t)\sin\big(2(t-1)\big).
```

### P18.B4

**Transform.** $sY - 0 + 3Y = 2e^{-s}$, so $Y = e^{-s}\cdot\dfrac{2}{s+3}$.

**Invert.** $\dfrac{2}{s+3}$ inverts to $2e^{-3t}$; shift by 1:

```math
y(t) = 2u_1(t)\,e^{-3(t-1)}.
```

**At $t = 1$.** $y$ is 0 before the kick and $2e^{0} = 2$ right after: **$y$ itself jumps by 2**. That's the first-order version of the jump rule (jump $= k/a = 2/1$). After the kick, $y$ decays back to 0.

### P18.B5

**Transform.** $(s^2 + 25)Y = e^{-2s}$, so

```math
Y = e^{-2s}\cdot\frac{1}{s^2+25} = e^{-2s}\cdot\frac{1}{5}\cdot\frac{5}{s^2+5^2}.
```

**Invert and shift.**

```math
y(t) = \tfrac{1}{5}u_2(t)\sin\big(5(t-2)\big).
```

**Check.** Right after $t = 2$, $y' = \frac{1}{5}\cdot 5\cos 0 = 1 = k/a$ ✓.

### P18.B6

**Transform.** $`\mathcal{L}\{y''\} = s^2Y - s\cdot 1 - 0`$:

```math
s^2Y - s - Y = 2e^{-s}
\quad\Longrightarrow\quad
Y = \frac{s}{s^2-1} + e^{-s}\cdot\frac{2}{s^2-1}.
```

**Invert** using $\cosh$ and $\sinh$, then shift the second term by 1:

```math
y(t) = \cosh t + 2u_1(t)\sinh(t-1).
```

**Check.** $y(0) = \cosh 0 = 1$ ✓ and $y'(0) = \sinh 0 = 0$ ✓. Right after $t = 1$ the new term has derivative $2\cosh 0 = 2 = k/a$ ✓.

---

## C · Exam-style

### P18.C1

**Step 1: transform.** With $y(0) = 0$ and $y'(0) = 2$:

```math
\mathcal{L}\{y''\} = s^2Y - 2, \qquad \mathcal{L}\{y'\} = sY.
```

```math
(s^2Y - 2) + 6sY + 8Y = 4e^{-s}
\quad\Longrightarrow\quad
Y = \frac{2}{(s+2)(s+4)} + e^{-s}\cdot\frac{4}{(s+2)(s+4)},
```

using $s^2 + 6s + 8 = (s+2)(s+4)$.

**Step 2: cover-up.** For $\dfrac{2}{(s+2)(s+4)}$: at $s = -2$, $\frac{2}{2} = 1$; at $s = -4$, $\frac{2}{-2} = -1$. So it inverts to $e^{-2t} - e^{-4t}$. The second fraction is twice the first, so it inverts to $2e^{-2t} - 2e^{-4t}$.

**Step 3: assemble.**

```math
y(t) = e^{-2t} - e^{-4t} + 2u_1(t)\left(e^{-2(t-1)} - e^{-4(t-1)}\right).
```

**Checks.** $y(0) = 1 - 1 = 0$ ✓, $y'(0) = -2 + 4 = 2$ ✓. At $t = 1$ the kick term is 0, so $y$ is continuous. Its slope there is $2(-2 + 4) = 4 = k/a$ ✓.

### P18.C2

**Step 1: transform.** With $y(0) = 1$, $y'(0) = -1$:

```math
\mathcal{L}\{y''\} = s^2Y - s + 1, \qquad \mathcal{L}\{y'\} = sY - 1.
```

```math
(s^2Y - s + 1) + 2(sY - 1) + 10Y = 3e^{-s}
\quad\Longrightarrow\quad
(s^2 + 2s + 10)\,Y = s + 1 + 3e^{-s}.
```

**Step 2: complete the square.** $s^2 + 2s + 10 = (s+1)^2 + 3^2$. Conveniently, the numerator from the initial conditions is exactly $s + 1$:

```math
Y = \frac{s+1}{(s+1)^2+3^2} + e^{-s}\cdot\frac{3}{(s+1)^2+3^2}.
```

**Step 3: invert and shift.**

```math
y(t) = e^{-t}\cos 3t + u_1(t)\,e^{-(t-1)}\sin\big(3(t-1)\big).
```

**Checks.** $y(0) = 1$ ✓. $y'(0) = -1\cdot 1 + 0 = -1$ ✓ (from $y' = e^{-t}(-\cos 3t - 3\sin 3t)$). At $t = 1$ the kick term has value 0 and slope $3 = k/a$ ✓.

### P18.C3

**Step 1: transform.** Zero initial conditions:

```math
(s^2+4)\,Y = \frac{4e^{-s}}{s} + 2e^{-3s}
\quad\Longrightarrow\quad
Y = e^{-s}\cdot\frac{4}{s(s^2+4)} + e^{-3s}\cdot\frac{2}{s^2+4}.
```

**Step 2: partial fractions for the step part.** Write $\dfrac{4}{s(s^2+4)} = \dfrac{A}{s} + \dfrac{Bs + C}{s^2+4}$, so $4 = A(s^2+4) + (Bs+C)s$.

- $s = 0$: $4 = 4A$, so $A = 1$.
- $s^2$ terms: $0 = A + B$, so $B = -1$.
- $s$ terms: $0 = C$.

```math
\frac{4}{s(s^2+4)} = \frac{1}{s} - \frac{s}{s^2+4} \;\longrightarrow\; 1 - \cos 2t.
```

The impulse part: $\dfrac{2}{s^2+4} \longrightarrow \sin 2t$.

**Step 3: shift each part.**

```math
y(t) = u_1(t)\Big(1 - \cos\big(2(t-1)\big)\Big) + u_3(t)\sin\big(2(t-3)\big).
```

**Checks.** At $t = 1$ the step term starts with value 0 and slope 0: $y$ and $y'$ are continuous there, as they should be for a step (only $y''$ jumps). At $t = 3$ the impulse term starts with value 0 and slope $2\cos 0 = 2 = k/a$ ✓.

### P18.C4

**(a) Think first.** After the kick we want $y = 0$ forever, which requires $y = 0$ *and* $y' = 0$ just after the kick. A kick can't change $y$, so we have to kick at a moment when $y$ is already 0:

```math
\cos 2T = 0 \quad\Longrightarrow\quad 2T = \tfrac{\pi}{2} \quad\Longrightarrow\quad T = \tfrac{\pi}{4}\ \text{(smallest positive)}.
```

Just before the kick, $y' = -2\sin 2T = -2\sin\frac{\pi}{2} = -2$. To bring the velocity to 0, the kick must add $+2$. Since $a = 1$, the jump is $k$, so $k = 2$.

**(b) Verify.** Transform $`y'' + 4y = 2\,\delta(t - \pi/4)`$ with $y(0) = 1$, $y'(0) = 0$:

```math
s^2Y - s + 4Y = 2e^{-\pi s/4}
\quad\Longrightarrow\quad
Y = \frac{s}{s^2+4} + e^{-\pi s/4}\cdot\frac{2}{s^2+4},
```

```math
y(t) = \cos 2t + u_{\pi/4}(t)\sin\!\Big(2\big(t - \tfrac{\pi}{4}\big)\Big).
```

For $t \ge \pi/4$: $\sin\left(2t - \frac{\pi}{2}\right) = -\cos 2t$, so $y = \cos 2t - \cos 2t = 0$ ✓.

### P18.C5

**Spotting the error.** The jump rule says $y$ must be *continuous* at the kick. The student's $y = u_2(t)\sin t$ is 0 just before $t = 2$ and $\sin 2 \approx 0.91$ just after, so it jumps. That's impossible for a second-order equation, so the answer is wrong.

**What went wrong.** The student inverted $\frac{1}{s^2+1}$ to $\sin t$ but didn't shift it. Every $t$ must become $t - 2$.

**Correct solution.** $(s^2+1)Y = e^{-2s}$, so

```math
y(t) = u_2(t)\sin(t - 2),
```

which is 0 at $t = 2$ (continuous ✓) with slope $\cos 0 = 1 = k/a$ ✓.

---

## D · Challenge

### P18.D1

**Transform.** $(2s^2 + 1)Y = e^{-s}$, so

```math
Y = e^{-s}\cdot\frac{1}{2s^2 + 1} = e^{-s}\cdot\frac{1}{2}\cdot\frac{1}{s^2 + \tfrac{1}{2}}.
```

Let $\omega = \frac{1}{\sqrt 2}$, so $\omega^2 = \frac{1}{2}$. To match $\frac{\omega}{s^2 + \omega^2}$, multiply and divide by $\omega$:

```math
\frac{1}{2}\cdot\frac{1}{s^2+\omega^2} = \frac{1}{2\omega}\cdot\frac{\omega}{s^2+\omega^2} = \frac{\sqrt 2}{2}\cdot\frac{\omega}{s^2+\omega^2}
\;\longrightarrow\; \frac{1}{\sqrt 2}\sin\frac{t}{\sqrt 2}.
```

**Shift.**

```math
y(t) = \frac{1}{\sqrt 2}\,u_1(t)\sin\!\left(\frac{t - 1}{\sqrt 2}\right).
```

**The jump.** Right after $t = 1$, $y' = \frac{1}{\sqrt 2}\cdot\frac{1}{\sqrt 2}\cos 0 = \frac{1}{2}$. It isn't 1 because the impulse acts on $2y''$, not on $y''$: the jump in $2y'$ is 1, so the jump in $y'$ is $\frac{1}{2}$. Physically, a mass of 2 gets half the velocity change from the same blow.

### P18.D2

Take any continuous $g$ and integrate each side against it over an interval containing $c$:

```math
\int f(t)g(t)\,\delta(t-c)\,dt = f(c)g(c),
\qquad
\int f(c)g(t)\,\delta(t-c)\,dt = f(c)\int g(t)\,\delta(t-c)\,dt = f(c)g(c).
```

The first uses the sifting property with the continuous function $fg$. The second pulls out the constant $f(c)$ first. The results agree for every $g$, and that is exactly what equality means for generalized functions like $\delta$. (If the interval doesn't contain $c$, both sides give 0.)

### P18.D3

**(a)** Transform: $(s^2+1)Y = e^{-\pi s} + e^{-2\pi s}$, so

```math
y(t) = u_\pi(t)\sin(t - \pi) + u_{2\pi}(t)\sin(t - 2\pi) = -u_\pi(t)\sin t + u_{2\pi}(t)\sin t,
```

using $\sin(t - \pi) = -\sin t$ and $\sin(t - 2\pi) = \sin t$. For $t \ge 2\pi$ both switches are on: $y = -\sin t + \sin t = 0$. **The second kick cancels the motion.**

**(b)** Now $\sin(t - 3\pi) = -\sin t$, so

```math
y(t) = -u_\pi(t)\sin t - u_{3\pi}(t)\sin t,
```

and for $t \ge 3\pi$, $y = -2\sin t$. **The amplitude doubles.**

**(c)** After the first kick the mass oscillates as $-\sin t$, with velocity $-\cos t$. At $t = 2\pi$ that velocity is $-1$, so a $+1$ kick brings it to rest. At $t = 3\pi$ the velocity is $+1$, so a $+1$ kick pushes it *along* its motion and adds energy. Kicks in step with the motion build it up, which is the idea behind resonance (and pushing someone on a swing).

### P18.D4

The transfer function is $\dfrac{1}{s^2 + 4s + 13}$. Complete the square: $s^2 + 4s + 13 = (s+2)^2 + 3^2$. Put a 3 on top:

```math
\frac{1}{(s+2)^2 + 3^2} = \frac{1}{3}\cdot\frac{3}{(s+2)^2+3^2}
\quad\Longrightarrow\quad
h(t) = \tfrac{1}{3}e^{-2t}\sin 3t.
```

**Check.** $h(0) = 0$ ✓. $h'(t) = \tfrac{1}{3}e^{-2t}\left(-2\sin 3t + 3\cos 3t\right)$, so $h'(0) = \tfrac{1}{3}\cdot 3 = 1$ ✓, matching the jump rule for a unit kick with $a = 1$.

---

[Back to the problems](../../practice/3-laplace/18-impulse-functions.md) · [Back to Chapter 18](../../notes/3-laplace/18-impulse-functions.md)
