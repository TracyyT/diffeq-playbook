# Solutions 02 · Direction Fields

> Problems: [practice/1-first-order/02-direction-fields.md](../../practice/1-first-order/02-direction-fields.md) · Notes: [Chapter 02](../../notes/1-first-order/02-direction-fields.md)
>
> Try each problem before reading its solution. The computational claims here are checked by `scripts/verify/test_ch02_direction_fields.py`. For sketches, compare yours with the Python tool's output.

## Answer key

| ID | Answer |
|---|---|
| A1 | $0$, $1$, $-2$, $-5$ |
| A2 | $y = 1$ and $y = -3$ |
| A3 | $y = \frac{m - t}{2}$; nullcline $y = -\frac{t}{2}$ |
| A4 | horizontal on $t = \pm 2$; $y = \frac{t^3}{3} - 4t + C$ |
| B1 | all solutions $\to 3$; $y = 3 + Ce^{-t}$ |
| B2 | $y = \frac{t}{3} - \frac{1}{9}$ |
| B3 | horizontal on $t = 0$, undefined on $y = 0$; symmetric across both axes; upper semicircles |
| B4 | nullclines $y = 0$, $t = 1$ |
| B5 | all solutions settle onto the same oscillation |
| C1 | circle $t^2 + y^2 = 4$; negative inside, positive outside; 180° rotation symmetry |
| C2 | hyperbola $ty = 1$; slope 1 on the $t$-axis and on the $y$-axis; solution through origin is odd |
| C5 | $y = 2t + 1$ only |
| C3, C4, D1, D2 | see solutions |

---

## A · Warm-up

### P02.A1

Substitute: $(0,0)$: $0 - 0 = 0$. $(1,0)$: $1 - 0 = 1$. $(0,1)$: $0 - 2 = -2$. $(-1,2)$: $-1 - 4 = -5$.

### P02.A2

Equilibria are constant solutions, where $y' = 0$: $(y-1)(y+3) = 0$, so $y = 1$ and $y = -3$.

### P02.A3

$t + 2y = m$ gives $y = \dfrac{m - t}{2}$: parallel lines of slope $-\frac{1}{2}$. The nullcline is the $m = 0$ isocline, $y = -\frac{t}{2}$.

### P02.A4

$t^2 - 4 = 0$ at $t = \pm 2$, so the segments are horizontal along the **vertical** lines $t = 2$ and $t = -2$.

The slope depends only on $t$, so every **row** of the field is identical: moving a solution curve straight up or down keeps it tangent to the segments. Hence all solutions are vertical shifts of each other. Integrating:

```math
y = \frac{t^3}{3} - 4t + C.
```

---

## B · Core

### P02.B1

Nullcline $y = 3$ (horizontal segments). Above it, $3 - y < 0$ and segments fall; below it, they rise. Every column is the same (autonomous). The line $y = 3$ is an equilibrium solution, and every other solution approaches it.

From Chapter 01 ($a = -1$, $b = -3$, equilibrium $b/a = 3$): $y = 3 + Ce^{-t}$. Since $e^{-t} \to 0$, $y \to 3$ for every $C$ ✓.

### P02.B2

Substitute $y = at + b$, so $y' = a$:

```math
a = t - 3(at + b) = (1 - 3a)t - 3b.
```

For this to hold for all $t$:
- coefficient of $t$: $0 = 1 - 3a$, so $a = \frac{1}{3}$;
- constant: $a = -3b$, so $b = -\frac{1}{9}$.

```math
y = \frac{t}{3} - \frac{1}{9}.
```

**It's an isocline.** The isoclines are $t - 3y = m$, or $y = \frac{t - m}{3}$. With $m = \frac{1}{3}$ this is $y = \frac{t}{3} - \frac{1}{9}$: the isocline whose own slope, $\frac{1}{3}$, equals its $m$ value.

### P02.B3

- **Horizontal** where $-t/y = 0$: on $t = 0$ (the $y$-axis), except at the origin.
- **Undefined** where $y = 0$ (the $t$-axis): draw vertical segments there.
- **Isoclines:** $-t/y = m$ means $y = -t/m$, lines through the origin.
- **Symmetry:** $f(-t, y) = t/y = -f(t, y)$, mirror across the $y$-axis. And $f(t, -y) = t/y = -f(t, y)$, mirror across the $t$-axis. Symmetric across both.

**The solutions.** With $y = \sqrt{c - t^2}$, $y' = \dfrac{-t}{\sqrt{c - t^2}} = -\dfrac{t}{y}$ ✓. So the solution curves are **upper semicircles** $t^2 + y^2 = c$ (and lower ones, $y = -\sqrt{c - t^2}$), each living on $-\sqrt c < t < \sqrt c$. They stop where they meet the $t$-axis, where the slope becomes vertical.

### P02.B4

**Nullclines.** $y(t - 1) = 0$ when $y = 0$ or $t = 1$. These lines split the plane into four regions:

| Region | Test point | Sign of $y(t-1)$ |
|---|---|---|
| $y > 0$, $t > 1$ | $(2, 1)$ | $+$ (rising) |
| $y > 0$, $t < 1$ | $(0, 1)$ | $-$ (falling) |
| $y < 0$, $t > 1$ | $(2, -1)$ | $-$ (falling) |
| $y < 0$, $t < 1$ | $(0, -1)$ | $+$ (rising) |

So solutions above the axis fall until $t = 1$, then rise (a valley at $t = 1$). Below the axis it's the mirror image: they rise, then fall. The line $y = 0$ is itself a solution.

**Verify.** $y = Ce^{t^2/2 - t}$ gives $y' = Ce^{t^2/2 - t}\cdot(t - 1) = y(t - 1)$ ✓. The exponent $\frac{t^2}{2} - t$ is smallest at $t = 1$, matching the valley.

### P02.B5

```python
import numpy as np
import matplotlib.pyplot as plt
from direction_field import plot_direction_field

plot_direction_field(
    lambda t, y: np.sin(t) - y,
    t_range=(-4, 6), y_range=(-3, 3),
    initial_points=[(0, -2), (0, 0), (0, 2)],
    title="y' = sin t - y",
)
plt.show()
```

The three curves start far apart but quickly merge onto the **same** wave-like curve, which oscillates with period $2\pi$ and amplitude about $0.7$. The starting value is forgotten exponentially fast. (In Chapter 04 you can solve the equation and see that every solution is the wave $\frac{1}{2}(\sin t - \cos t)$, of amplitude $\frac{1}{\sqrt 2} \approx 0.707$, plus $Ce^{-t}$.)

---

## C · Exam-style

### P02.C1

**(a)** Nullcline: $t^2 + y^2 = 4$, the circle of radius 2. Inside it, $f < 0$ (at the origin $f = -4$): segments fall. Outside it, $f > 0$ (at $(3, 0)$, $f = 5$): segments rise, steeply far away.

**(b)** $f(-t, -y) = t^2 + y^2 - 4 = f(t, y)$: symmetric under 180° rotation. Note that $f$ is even in each variable separately, but that does **not** give mirror symmetry (mirror symmetry needs $f(-t, y) = -f(t, y)$).

**(c)** Through $(0, 0)$ the slope is $-4$: going right, the curve heads steeply down. It keeps falling while it's inside the circle, and it bottoms out exactly **on** the circle, where the slope is 0 (near $t \approx 0.94$, $y \approx -1.77$). Outside the circle the slope is positive and keeps growing, because of the $y^2$ term, so the curve climbs faster and faster. A numerical solve shows it actually **blows up** to $+\infty$ near $t \approx 3.4$. By the rotation symmetry, the left half is the right half rotated 180°: rising toward the origin from below, then heading down to $-\infty$ near $t \approx -3.4$.

The field alone tells you the shape (fall, flat on the circle, rise). Detecting the blow-up takes more information, which is a good reason to check sketches with the plotting tool.

### P02.C2

**(a)** $1 - ty = 0$ means $ty = 1$, i.e. $y = 1/t$: a hyperbola with branches in the first and third quadrants. $f > 0$ between the branches (including the axes) and $f < 0$ beyond them (where $ty > 1$).

**(b)** On the $t$-axis ($y = 0$): slope $1 - 0 = 1$. On the $y$-axis ($t = 0$): also slope 1. All the segments along both axes rise at 45°.

**(c)** $f(-t, -y) = 1 - (-t)(-y) = 1 - ty = f(t, y)$, so the field is symmetric under 180° rotation. By the rule in Section 2.3, if $y(t)$ is a solution so is $-y(-t)$. The solution through the origin and its rotated copy both pass through $(0, 0)$, so by uniqueness they're the same curve: $y(t) = -y(-t)$. **The solution through the origin is an odd function.**

### P02.C3

**Without solving.** The line $y = 2$ is itself a solution (an equilibrium). A solution starting below 2 that later went above 2 would have to cross the line $y = 2$. That would put two different solutions through the crossing point, which can't happen (Section 2.4).

**With the formula.** $y = 2 + Ce^{-t}$. Starting below 2 means $C < 0$, so $y = 2 + (\text{negative}) < 2$ for every $t$ ✓. It approaches 2 but never reaches it.

### P02.C4

Mirror symmetry across the $y$-axis needs the slope to **flip sign** under $t \to -t$: $f(-t, y) = -f(t, y)$. Reflecting a picture reverses every slope, so if the slopes stay the same at mirrored points, the reflected picture doesn't match.

For $f = t^2 - y^2$, $f(-t, y) = f(t, y)$, the wrong relation for a mirror. The field's real symmetry is $f(-t, -y) = f(t, y)$: **symmetric under 180° rotation about the origin**.

### P02.C5

Substitute $y = at + b$:

```math
a = (at + b) - 2t + 1 = (a - 2)t + (b + 1).
```

- coefficient of $t$: $0 = a - 2$, so $a = 2$;
- constant: $a = b + 1$, so $b = 1$.

The only straight-line solution is $y = 2t + 1$. **Check:** $y' = 2$ and $y - 2t + 1 = 2t + 1 - 2t + 1 = 2$ ✓.

---

## D · Challenge

### P02.D1

Let $z(t) = -y(-t)$. By the chain rule, $z'(t) = -y'(-t)\cdot(-1) = y'(-t)$. Since $y$ solves the equation at time $-t$:

```math
z'(t) = y'(-t) = f\big(-t,\, y(-t)\big) = f\big(-t,\, -z(t)\big) = f\big(t,\, z(t)\big),
```

using $y(-t) = -z(t)$, then the symmetry $f(-t, -z) = f(t, z)$. So $z$ is a solution.

**For $y' = t^2 - y^2$ with $y(0) = 0$:** $z(0) = -y(0) = 0$ too, so $y$ and $z$ solve the same IVP. By uniqueness they're equal: $y(t) = -y(-t)$, an odd function.

### P02.D2

**(a)** $t + y = m$ gives $y = m - t$: parallel lines of slope $-1$.

**(b)** An isocline is a solution only if its own slope equals its $m$ value. Every isocline has slope $-1$, so only $m = -1$ works: the line $y = -1 - t$. **Check:** $y' = -1$, and $t + y = t - 1 - t = -1$ ✓.

**(c)** $y = -t - 1 + Ce^{t}$ gives $y' = -1 + Ce^{t}$, and $t + y = -1 + Ce^{t}$ ✓.

- Starting **above** the line means $C > 0$: the gap $Ce^{t}$ grows, and the solution pulls away upward.
- Starting **below** means $C < 0$: it pulls away downward.

The line is a solution, but an **unstable** one: neighbors move away from it, the opposite of Example 2.2.

---

[Back to the problems](../../practice/1-first-order/02-direction-fields.md) · [Back to Chapter 02](../../notes/1-first-order/02-direction-fields.md)
