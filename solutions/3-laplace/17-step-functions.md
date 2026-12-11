# Solutions 17 · Step Functions

> Problems: [practice/3-laplace/17-step-functions.md](../../practice/3-laplace/17-step-functions.md) · Notes: [Chapter 17](../../notes/3-laplace/17-step-functions.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch17_step_functions.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $4$ on $0 \le t < 3$, $0$ for $t \ge 3$ |
| A2 | $5\big(u_1(t) - u_6(t)\big)$ |
| A3 | $e^{-5s}/s$, $s > 0$ |
| A4 | $6e^{-2s}/s^4$, $s > 0$ |
| A5 | $\dfrac{s-4}{(s-4)^2+9}$, $s > 4$ |
| A6 | $u_3(t)(t-3)$ |
| B1 | $1 - 2u_2(t) + u_5(t)$; $F(s) = \dfrac{1 - 2e^{-2s} + e^{-5s}}{s}$, $s > 0$ |
| B2 | $\dfrac{e^{1-s}}{s-1}$, $s > 1$ |
| B3 | $-\dfrac{s e^{-\pi s}}{s^2+1}$, $s > 0$ |
| B4 | $e^{-3s}\left(\dfrac{2}{s^3} + \dfrac{6}{s^2} + \dfrac{9}{s}\right)$, $s > 0$ |
| B5 | $2e^{-2t}\cos 3t - \frac{1}{3}e^{-2t}\sin 3t$ |
| B6 | (a) $-u_\pi(t)\sin 3t$ (b) $\frac{1}{4}u_1(t)\left(1 - e^{-4(t-1)}\right)$ |
| B7 | $y = e^{-2t} + 2u_3(t)\left(1 - e^{-2(t-3)}\right)$ |
| C1 | $y = u_1(t)h(t-1) - u_3(t)h(t-3)$, $h(t) = 1 - \frac{4}{3}e^{-t} + \frac{1}{3}e^{-4t}$ |
| C2 | $y = \sin t + u_2(t)\big[(t-2) - \sin(t-2)\big]$ |
| C3 | $y = 1$ for $t < \pi$; $y = -e^{-(t-\pi)}(\cos t + \sin t)$ for $t \ge \pi$ |
| C4 | $f = t - 2u_2(t)(t-2) + u_4(t)(t-4)$ |
| C5 | $e^{-3s}\left(\dfrac{1}{s^2} + \dfrac{4}{s}\right)$, $s > 0$ |
| D1 | (proof) |
| D2 | $+4$ at $t = 1$, $-4$ at $t = 3$ |
| D3 | $\dfrac{e^{2-s}(s-1)}{(s-2)^2}$, $s > 2$ |
| D4 | $u_1(t)(t-1)e^{-2(t-1)}$ |

---

## A · Warm-up

### P17.A1

When $t < 3$ the switch is off: $f = 4 - 0 = 4$. When $t \ge 3$ it's on: $f = 4 - 4 = 0$.

```math
f(t) = \begin{cases} 4, & 0 \le t < 3,\\ 0, & t \ge 3. \end{cases}
```

The sketch is a flat line at height 4 that drops to 0 at $t = 3$ (open circle at $(3, 4)$, filled dot at $(3, 0)$). It's the constant 4, shut off at $t = 3$.

### P17.A2

A window of height 5 that is on for $1 \le t < 6$:

```math
g(t) = 5\big(u_1(t) - u_6(t)\big).
```

*Check:* at $t = 3$, $u_1 = 1$ and $u_6 = 0$, giving 5. ✓ At $t = 7$ both are on, giving 0. ✓

### P17.A3

$`\mathcal{L}\{u_c(t)\} = e^{-cs}/s`$ with $c = 5$:

```math
\mathcal{L}\{u_5(t)\} = \frac{e^{-5s}}{s}, \qquad s > 0.
```

### P17.A4

This is already a delayed copy: $f(t) = t^3$ shifted by 2. Since $`\mathcal{L}\{t^3\} = 3!/s^4 = 6/s^4`$,

```math
\mathcal{L}\{u_2(t)(t-2)^3\} = \frac{6e^{-2s}}{s^4}, \qquad s > 0.
```

### P17.A5

Start with $`\mathcal{L}\{\cos 3t\} = \dfrac{s}{s^2+9}`$ for $s > 0$. Multiplying by $e^{4t}$ replaces $s$ by $s - 4$ (s-shift with $c = 4$):

```math
\mathcal{L}\{e^{4t}\cos 3t\} = \frac{s-4}{(s-4)^2+9}, \qquad s > 4.
```

The domain moves from $s > 0$ to $s > 0 + 4$.

### P17.A6

Without the exponential, $1/s^2$ inverts to $t$. The factor $e^{-3s}$ means: replace $t$ by $t - 3$ and switch on at 3.

```math
\mathcal{L}^{-1}\left\{\frac{e^{-3s}}{s^2}\right\} = u_3(t)(t-3).
```

---

## B · Core

### P17.B1

**Single formula ("add the change").** Start with 1. At $t = 2$ the value changes from 1 to $-1$, a change of $-2$. At $t = 5$ it changes from $-1$ to 0, a change of $+1$.

```math
f(t) = 1 - 2u_2(t) + u_5(t).
```

*Check:* $[0,2)$: $1$ ✓. $[2,5)$: $1 - 2 = -1$ ✓. $[5,\infty)$: $1 - 2 + 1 = 0$ ✓.

**Transform.** Each term is a switched constant:

```math
F(s) = \frac{1}{s} - \frac{2e^{-2s}}{s} + \frac{e^{-5s}}{s} = \frac{1 - 2e^{-2s} + e^{-5s}}{s}, \qquad s > 0.
```

### P17.B2

$g(t) = e^t$ and $c = 1$. Shift: $g(t + 1) = e^{t+1} = e\cdot e^{t}$. So

```math
\mathcal{L}\{u_1(t)e^{t}\} = e^{-s}\,\mathcal{L}\{e\cdot e^t\} = e^{-s}\cdot\frac{e}{s-1} = \frac{e^{1-s}}{s-1}, \qquad s > 1.
```

The domain comes from $`\mathcal{L}\{e^t\}`$, which needs $s > 1$.

### P17.B3

$g(t) = \cos t$ and $c = \pi$. Shift: $\cos(t + \pi) = \cos t\cos\pi - \sin t\sin\pi = -\cos t$.

```math
\mathcal{L}\{u_\pi(t)\cos t\} = e^{-\pi s}\,\mathcal{L}\{-\cos t\} = -\frac{s\,e^{-\pi s}}{s^2+1}, \qquad s > 0.
```

### P17.B4

$g(t) = t^2$ and $c = 3$. Shift and expand: $(t+3)^2 = t^2 + 6t + 9$.

```math
\mathcal{L}\{u_3(t)\,t^2\} = e^{-3s}\,\mathcal{L}\{t^2 + 6t + 9\} = e^{-3s}\left(\frac{2}{s^3} + \frac{6}{s^2} + \frac{9}{s}\right), \qquad s > 0.
```

### P17.B5

**Complete the square.** $s^2 + 4s + 13 = (s^2 + 4s + 4) + 9 = (s+2)^2 + 3^2$.

**Split the numerator** into a multiple of $s + 2$ plus a multiple of 3:

```math
2s + 3 = 2(s + 2) - 1 = 2(s+2) - \tfrac{1}{3}\cdot 3.
```

So

```math
\frac{2s+3}{(s+2)^2+3^2} = 2\cdot\frac{s+2}{(s+2)^2+3^2} - \frac{1}{3}\cdot\frac{3}{(s+2)^2+3^2}.
```

Using $`\mathcal{L}\{e^{at}\cos bt\} = \frac{s-a}{(s-a)^2+b^2}`$ and $`\mathcal{L}\{e^{at}\sin bt\} = \frac{b}{(s-a)^2+b^2}`$ with $a = -2$, $b = 3$:

```math
\mathcal{L}^{-1}\left\{\frac{2s+3}{s^2+4s+13}\right\} = 2e^{-2t}\cos 3t - \frac{1}{3}e^{-2t}\sin 3t.
```

### P17.B6

**(a)** Without the exponential, $\dfrac{3}{s^2+9}$ inverts to $\sin 3t$. Shift by $\pi$:

```math
\mathcal{L}^{-1}\left\{\frac{3e^{-\pi s}}{s^2+9}\right\} = u_\pi(t)\sin\big(3(t-\pi)\big).
```

**Simplify.** $\sin(3t - 3\pi) = \sin 3t\cos 3\pi - \cos 3t\sin 3\pi = -\sin 3t$, so the answer is $-u_\pi(t)\sin 3t$.

**(b)** Cover-up on $\dfrac{1}{s(s+4)}$: at $s = 0$, $A = \frac{1}{4}$; at $s = -4$, $B = \frac{1}{-4}$. So $\dfrac{1}{s(s+4)} = \dfrac{1}{4}\left(\dfrac{1}{s} - \dfrac{1}{s+4}\right)$, which inverts to $\frac{1}{4}\left(1 - e^{-4t}\right)$. Shift by 1:

```math
\mathcal{L}^{-1}\left\{\frac{e^{-s}}{s(s+4)}\right\} = \frac{1}{4}u_1(t)\left(1 - e^{-4(t-1)}\right).
```

### P17.B7

**Transform.** $`\mathcal{L}\{y'\} = sY - y(0) = sY - 1`$, so

```math
sY - 1 + 2Y = \frac{4e^{-3s}}{s}
\quad\Longrightarrow\quad
Y = \frac{1}{s+2} + e^{-3s}\cdot\frac{4}{s(s+2)}.
```

**Partial fractions (cover-up).** $\dfrac{4}{s(s+2)} = \dfrac{2}{s} - \dfrac{2}{s+2}$, which inverts to $2 - 2e^{-2t}$.

**Assemble.**

```math
y(t) = e^{-2t} + 2u_3(t)\left(1 - e^{-2(t-3)}\right).
```

**Checks.** $y(0) = 1$ ✓. At $t = 3$ the bracket is $1 - 1 = 0$, so $y$ is continuous ✓. For large $t$, $y \to 2$, which is where $2y = 4$ ✓.

---

## C · Exam-style

### P17.C1

**Step 1: one formula.** A window of height 4 on $[1, 3)$: $g(t) = 4\big(u_1(t) - u_3(t)\big)$.

**Step 2: transform.** Zero initial conditions:

```math
(s^2 + 5s + 4)\,Y = \frac{4\left(e^{-s} - e^{-3s}\right)}{s}.
```

**Step 3: factor out the common piece.** $s^2 + 5s + 4 = (s+1)(s+4)$, so

```math
Y = \left(e^{-s} - e^{-3s}\right)H(s), \qquad H(s) = \frac{4}{s(s+1)(s+4)}.
```

**Step 4: cover-up on $H$.**

```math
A = \frac{4}{(1)(4)} = 1, \qquad
B = \frac{4}{(-1)(3)} = -\frac{4}{3}, \qquad
C = \frac{4}{(-4)(-3)} = \frac{1}{3},
```

```math
h(t) = 1 - \frac{4}{3}e^{-t} + \frac{1}{3}e^{-4t}.
```

**Step 5: undo the delays.**

```math
y(t) = u_1(t)\,h(t-1) - u_3(t)\,h(t-3).
```

**Checks.**
- Before $t = 1$ both switches are off, so $y = 0$, which matches $y(0) = y'(0) = 0$ ✓.
- $h(0) = 1 - \frac{4}{3} + \frac{1}{3} = 0$ and $h'(0) = \frac{4}{3} - \frac{4}{3} = 0$, so each switched-on term starts with value 0 and slope 0. Hence $y$ and $y'$ are continuous at $t = 1$ and $t = 3$ ✓.
- For large $t$, $h(t-1) - h(t-3) \to 1 - 1 = 0$. The forcing is off, so the system returns to rest ✓.

### P17.C2

**Step 1.** $g(t) = u_2(t)(t-2)$, already a delayed copy of $t$, so $`\mathcal{L}\{g\} = e^{-2s}/s^2`$.

**Step 2: transform.** With $y(0) = 0$ and $y'(0) = 1$: $`\mathcal{L}\{y''\} = s^2Y - 0 - 1`$.

```math
s^2Y - 1 + Y = \frac{e^{-2s}}{s^2}
\quad\Longrightarrow\quad
Y = \frac{1}{s^2+1} + e^{-2s}\cdot\frac{1}{s^2(s^2+1)}.
```

**Step 3: partial fractions.** Because both factors are in $s^2$, a neat trick works:

```math
\frac{1}{s^2(s^2+1)} = \frac{(s^2 + 1) - s^2}{s^2(s^2+1)} = \frac{1}{s^2} - \frac{1}{s^2+1},
```

which inverts to $t - \sin t$.

**Step 4.**

```math
y(t) = \sin t + u_2(t)\big[(t - 2) - \sin(t-2)\big].
```

**Checks.** $y(0) = 0$ and $y'(0) = \cos 0 = 1$ ✓. The bracket and its derivative $1 - \cos(t-2)$ are both 0 at $t = 2$, so $y$ and $y'$ are continuous ✓. There's no damping and the forcing keeps growing, so $y$ grows roughly like $t - 2$ for large $t$, which is reasonable.

### P17.C3

**Step 1.** $g(t) = 2 - 2u_\pi(t)$.

**Step 2: transform.** $`\mathcal{L}\{y''\} = s^2Y - s`$ and $`\mathcal{L}\{y'\} = sY - 1`$:

```math
(s^2Y - s) + 2(sY - 1) + 2Y = \frac{2\left(1 - e^{-\pi s}\right)}{s}
\quad\Longrightarrow\quad
(s^2+2s+2)\,Y = s + 2 + \frac{2\left(1 - e^{-\pi s}\right)}{s}.
```

**Step 3: partial fractions on $H(s) = \dfrac{2}{s(s^2+2s+2)}$.**

```math
2 = A(s^2+2s+2) + (Bs + C)s.
```

$s = 0$ gives $A = 1$. The $s^2$ coefficients give $A + B = 0$, so $B = -1$. The $s$ coefficients give $2A + C = 0$, so $C = -2$. Hence

```math
H(s) = \frac{1}{s} - \frac{s+2}{s^2+2s+2}.
```

**Step 4: look before inverting.** Collect everything:

```math
Y = \frac{s+2}{s^2+2s+2} + \left(1 - e^{-\pi s}\right)\left[\frac{1}{s} - \frac{s+2}{s^2+2s+2}\right]
= \frac{1}{s} - e^{-\pi s}H(s).
```

The initial-condition term cancels exactly. So $y = 1 - u_\pi(t)h(t - \pi)$ with $`h = \mathcal{L}^{-1}\{H\}`$.

**Step 5: invert $H$.** $s^2 + 2s + 2 = (s+1)^2 + 1$ and $s + 2 = (s+1) + 1$:

```math
h(t) = 1 - e^{-t}\cos t - e^{-t}\sin t.
```

Shift by $\pi$, using $\cos(t - \pi) = -\cos t$ and $\sin(t-\pi) = -\sin t$:

```math
h(t - \pi) = 1 - e^{-(t-\pi)}\big(-\cos t - \sin t\big) = 1 + e^{-(t-\pi)}(\cos t + \sin t).
```

**Answer.**

```math
y(t) = 1 - u_\pi(t)\Big[1 + e^{-(t-\pi)}(\cos t + \sin t)\Big]
= \begin{cases} 1, & 0 \le t < \pi,\\[2pt] -e^{-(t-\pi)}(\cos t + \sin t), & t \ge \pi. \end{cases}
```

**Why $y = 1$ at first.** The constant $y = 1$ satisfies $y'' + 2y' + 2y = 0 + 0 + 2 = 2$, and it matches $y(0) = 1$ and $y'(0) = 0$. By uniqueness it *is* the solution for as long as the forcing stays at 2. The system starts at its equilibrium and sits there until the force switches off.

**Checks.** At $t = \pi$ the second formula gives $-(\cos\pi + \sin\pi) = 1$ ✓. Its derivative is $2e^{-(t-\pi)}\sin t$, which is 0 at $t = \pi$ ✓. As $t \to \infty$, $y \to 0$ ✓.

### P17.C4

**Sketch.** Up the line $y = t$ from $(0,0)$ to $(2,2)$, down the line $y = 4 - t$ to $(4, 0)$, then flat at 0. It's continuous, with corners at 2 and 4.

**Add the changes.**
- At $t = 2$: $(4 - t) - t = 4 - 2t = -2(t - 2)$.
- At $t = 4$: $0 - (4 - t) = t - 4$.

```math
f(t) = t - 2u_2(t)(t-2) + u_4(t)(t-4).
```

Both changes came out already in the form $(t - c)$, so no shifting is needed. That always happens when a function is continuous at the switch: the change is zero at $t = c$, so for straight-line pieces it's a multiple of $(t - c)$.

**Transform.**

```math
F(s) = \frac{1}{s^2} - \frac{2e^{-2s}}{s^2} + \frac{e^{-4s}}{s^2} = \frac{1 - 2e^{-2s} + e^{-4s}}{s^2} = \frac{\left(1 - e^{-2s}\right)^2}{s^2}, \qquad s > 0.
```

### P17.C5

The student applied $e^{-3s}$ but didn't shift the function. The rule needs $g(t + 3)$, not $g(t)$:

```math
g(t + 3) = (t + 3) + 1 = t + 4,
\qquad
\mathcal{L}\{u_3(t)(t+1)\} = e^{-3s}\left(\frac{1}{s^2} + \frac{4}{s}\right), \qquad s > 0.
```

The student's answer is actually the transform of $u_3(t)\big((t-3) + 1\big) = u_3(t)(t-2)$, a different function.

---

## D · Challenge

### P17.D1

**Why it's a square wave.** On $[2k, 2k+1)$ exactly $2k + 1$ switches are on, and the signs $+1 - 1 + 1 - \cdots$ add to 1. On $[2k+1, 2k+2)$ an even number are on, so the sum is 0.

**Transform term by term.** $`\mathcal{L}\{u_k(t)\} = e^{-ks}/s`$, so

```math
\mathcal{L}\{f\} = \frac{1}{s}\left(1 - e^{-s} + e^{-2s} - e^{-3s} + \cdots\right) = \frac{1}{s}\sum_{k=0}^{\infty}\left(-e^{-s}\right)^k.
```

For $s > 0$ the ratio $r = -e^{-s}$ has $|r| < 1$, so the geometric series sums to $\dfrac{1}{1 - r}$:

```math
\mathcal{L}\{f\} = \frac{1}{s\left(1 + e^{-s}\right)}, \qquad s > 0.
```

(Swapping the transform and an infinite sum needs justification in general. Here, group the switches in pairs: each $u_{2k}(t) - u_{2k+1}(t)$ is a nonnegative block of height 1 on $[2k, 2k+1)$. The transform of a sum of nonnegative functions is the sum of their transforms (monotone convergence), and the paired series is the same one written above, since it converges absolutely for $s > 0$.)

### P17.D2

**Prediction.** For $y'' + 5y' + 4y = g$, the coefficient of $y''$ is 1, so $y''$ jumps by exactly the jump in $g$. At $t = 1$, $g$ goes from 0 to 4, a jump of $+4$. At $t = 3$ it goes from 4 to 0, a jump of $-4$.

**Check.** $h''(t) = -\frac{4}{3}e^{-t} + \frac{16}{3}e^{-4t}$, so $h''(0) = 4$. At $t = 1$ the new term $u_1(t)h(t-1)$ adds $h''(0) = 4$ to $y''$ ✓. At $t = 3$ the term $-u_3(t)h(t-3)$ subtracts $h''(0) = 4$ ✓.

### P17.D3

$g(t) = t e^{2t}$ and $c = 1$. Shift:

```math
g(t + 1) = (t+1)e^{2(t+1)} = e^{2}\left(t e^{2t} + e^{2t}\right).
```

Transform with the s-shift ($`\mathcal{L}\{te^{2t}\} = 1/(s-2)^2`$, $`\mathcal{L}\{e^{2t}\} = 1/(s-2)`$), then apply the delay:

```math
\mathcal{L}\{u_1(t)\,t e^{2t}\} = e^{-s}e^{2}\left(\frac{1}{(s-2)^2} + \frac{1}{s-2}\right) = \frac{e^{2-s}(s-1)}{(s-2)^2}, \qquad s > 2,
```

where the last step uses $\dfrac{1}{(s-2)^2} + \dfrac{1}{s-2} = \dfrac{1 + (s-2)}{(s-2)^2}$.

### P17.D4

The student inverted $\dfrac{1}{(s+2)^2}$ correctly to $t e^{-2t}$ and remembered the switch, but didn't replace $t$ by $t - 1$. Every $t$ must shift:

```math
\mathcal{L}^{-1}\left\{\frac{e^{-s}}{(s+2)^2}\right\} = u_1(t)\,(t-1)\,e^{-2(t-1)}.
```

---

[Back to the problems](../../practice/3-laplace/17-step-functions.md) · [Back to Chapter 17](../../notes/3-laplace/17-step-functions.md)
