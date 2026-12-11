# Solutions 06 · Existence and Uniqueness

> Problems: [practice/1-first-order/06-existence-uniqueness.md](../../practice/1-first-order/06-existence-uniqueness.md) · Notes: [Chapter 06](../../notes/1-first-order/06-existence-uniqueness.md)
>
> Try each problem before reading its solution. The computational claims here are checked by `scripts/verify/test_ch06_existence_uniqueness.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $(-\infty, 3)$ |
| A2 | $(-2, 3)$ |
| A3 | the open half-plane $y > t$ |
| A4 | no |
| B1 | (a) $(0, 1)$ (b) $(1, \infty)$ |
| B2 | $\left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$ |
| B3 | e.g. rectangle $(-1, 1) \times (1, 3)$ |
| B4 | some interval $(-h, h)$; no contradiction |
| B5 | $y \equiv 0$ and $y = t^2$; $f_y$ fails at $y = 0$ |
| C1 | (a) $(-3, 1)$ (b) $(1, 2)$ |
| C2 | $y = \tan(t + \arctan y_0)$ on $\left(-\frac{\pi}{2} - \arctan y_0,\ \frac{\pi}{2} - \arctan y_0\right)$ |
| C3 | $y = t^2$, defined for all $t$ |
| C4 | trapped between equilibria 1 and 4 |
| D1–D3 | see solutions |

---

## A · Warm-up

### P06.A1

Standard form: $y' + \frac{1}{t-3}y = \frac{\sin t}{t-3}$. Both $p$ and $g$ fail only at $t = 3$. The piece containing $t_0 = 0$ is $(-\infty, 3)$.

### P06.A2

- $p = \frac{1}{t+2}$ fails at $t = -2$.
- $g = \sqrt{9 - t^2}$ is continuous on $[-3, 3]$, but we need an **open** interval, so use $(-3, 3)$.

Both are continuous on $(-2, 3)$, the largest open interval containing $t_0 = 1$ that avoids $-2$ and stays inside $(-3, 3)$.

### P06.A3

$f = \sqrt{y - t}$ needs $y - t \ge 0$. Its partial derivative $\frac{\partial f}{\partial y} = \frac{1}{2\sqrt{y - t}}$ needs $y - t > 0$. Both are continuous on the open half-plane **above the line $y = t$**: $`\{(t, y) : y > t\}`$.

### P06.A4

**No.** $f = ty^2 + \sin y$ and $f_y = 2ty + \cos y$ are continuous everywhere. So uniqueness holds at every point, and two solution curves meeting at a point would be two solutions of the same IVP.

---

## B · Core

### P06.B1

Standard form: $p = \dfrac{2}{t^2 - 1}$, $g = \dfrac{\sqrt t}{t^2 - 1}$.

- Denominators vanish at $t = \pm 1$.
- $\sqrt t$ needs $t \ge 0$; for an open interval, $t > 0$.

So $p$ and $g$ are both continuous on $(0, 1)$ and $(1, \infty)$.

- (a) $t_0 = \frac{1}{2}$: **$(0, 1)$**.
- (b) $t_0 = 4$: **$(1, \infty)$**.

### P06.B2

Standard form: $p = \sec t$, $g = t\sec t$. Both fail where $\cos t = 0$: $t = \frac{\pi}{2} + k\pi$. The nearest such points around $t_0 = \pi$ are $\frac{\pi}{2}$ and $\frac{3\pi}{2}$, so the interval is $\left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$.

### P06.B3

**Step 1.** $f = \dfrac{y + t}{y - t}$. By the quotient rule,

```math
\frac{\partial f}{\partial y} = \frac{(y - t) - (y + t)}{(y - t)^2} = \frac{-2t}{(y - t)^2}.
```

**Step 2.** Both are continuous everywhere except on the line $y = t$.

**Step 3.** Take the rectangle $(-1, 1) \times (1, 3)$. It contains $(0, 2)$. It also avoids the line $y = t$: there $t < 1 < y$, so $y > t$.

**Step 4.** By the nonlinear theorem, there's a unique solution on some interval $(-h, h)$ around $t_0 = 0$.

### P06.B4

$f = t^2 + y^2$ and $f_y = 2y$ are continuous everywhere, so any rectangle around $(0, 0)$ works, and the theorem guarantees a unique solution on **some** interval $(-h, h)$.

**No contradiction.** The theorem never promised the solution lasts for all $t$; it only promises *some* $h > 0$. A blow-up near $t \approx 2.0$ is consistent with that. It's the nonlinear $y^2$ term making the solution accelerate, exactly as in Example 6.3.

### P06.B5

- $y \equiv 0$: $0 = 2\sqrt{0}$ ✓.
- $y = t^2$ for $t \ge 0$: $y' = 2t$ and $2\sqrt{t^2} = 2t$ ✓.

Both satisfy $y(0) = 0$. The hypothesis that fails is continuity of $f_y$: $f = 2\sqrt{|y|}$ is continuous, but $\frac{\partial f}{\partial y} = \pm\frac{1}{\sqrt{|y|}}$ is undefined at $y = 0$, so no rectangle around $(0, 0)$ works.

---

## C · Exam-style

### P06.C1

**Step 1: standard form.** $t^2 + t - 6 = (t + 3)(t - 2)$, so

```math
p(t) = \frac{\ln(t + 5)}{(t + 3)(t - 2)}, \qquad g(t) = \frac{1}{(t - 1)(t + 3)(t - 2)}.
```

**Step 2: where they fail.**
- zeros of $(t + 3)(t - 2)$: $t = -3$ and $t = 2$ (both);
- $t - 1 = 0$: $t = 1$ (in $g$);
- $\ln(t + 5)$ needs $t > -5$ (in $p$).

So $p$ and $g$ are both continuous on $(-5, -3)$, $(-3, 1)$, $(1, 2)$, and $(2, \infty)$.

**Step 3.**
- (a) $t_0 = 0$: **$(-3, 1)$**.
- (b) $t_0 = 1.5$: **$(1, 2)$**.

**Step 4 (for a).** Since $p$ and $g$ are continuous on $(-3, 1)$, which contains $t_0 = 0$, the existence and uniqueness theorem for linear equations guarantees that the IVP has exactly one solution, defined on all of $(-3, 1)$.

### P06.C2

**Solve.** $\frac{y'}{1 + y^2} = 1$, so $\arctan y = t + C$, with $C = \arctan y_0$. Then

```math
y = \tan\big(t + \arctan y_0\big).
```

**Interval.** $\tan$ is defined while its argument stays in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$:

```math
-\frac{\pi}{2} - \arctan y_0 < t < \frac{\pi}{2} - \arctan y_0.
```

That's always an interval of length $\pi$. As $y_0$ grows, $\arctan y_0$ increases toward $\frac{\pi}{2}$, so the interval **slides left**: a large starting value blows up soon after $t = 0$. For example, $y_0 = 0$ gives $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, and $y_0 = 1$ gives $\left(-\frac{3\pi}{4}, \frac{\pi}{4}\right)$.

### P06.C3

**Solve.** $y' - \frac{2}{t}y = 0$, so $\mu = t^{-2}$ and $(t^{-2}y)' = 0$, giving $y = Ct^2$. With $y(1) = 1$: $y = t^2$.

**What's wrong.** $y = t^2$ is perfectly fine at $t = 0$ and solves $ty' - 2y = 0$ for **all** $t$ (check: $t\cdot 2t - 2t^2 = 0$). The theorem only **guarantees** the solution on $(0, \infty)$; it doesn't say the solution must break at $t = 0$.

**What's special about $t = 0$.** Uniqueness fails there. Every function $Ct^2$ also passes through $(0, 0)$. So the solution can be continued past 0 in infinitely many ways: $y = t^2$ for $t > 0$ and $y = Ct^2$ for $t < 0$, for any $C$. The theorem's warning at $t = 0$ is real; it just isn't a blow-up.

### P06.C4

**Equilibria.** $f = (y - 1)(y - 4)e^{ty/10}$ is zero at $y = 1$ and $y = 4$, so $y \equiv 1$ and $y \equiv 4$ are solutions.

**Uniqueness.** $f$ and $f_y$ are continuous everywhere (products of polynomials and exponentials), so solution curves never cross or touch.

**Trapping.** The solution starts at $y = 2$, between the curves $y = 1$ and $y = 4$. To leave that strip it would have to cross one of them, which is impossible. So $1 < y(t) < 4$ for as long as the solution exists. (Since it stays bounded, it can't blow up; in fact it exists for all $t$.)

---

## D · Challenge

### P06.D1

**The theorem doesn't apply.** $f(t, y) = |y|$ isn't differentiable in $y$ at $y = 0$: the slope is $-1$ to the left of 0 and $+1$ to the right. So $f_y$ isn't continuous on any rectangle containing $(0, 0)$.

**But the solution is unique.** $y \equiv 0$ is a solution. Suppose another solution had $y(t_1) > 0$ at some $t_1 > 0$. While $y > 0$, the equation is $y' = y$, so $y = y(t_1)e^{t - t_1}$. Following this backward, $y$ stays positive and never reaches 0, contradicting $y(0) = 0$. The case $y(t_1) < 0$ is the same with $y' = -y$. And for $t_1 < 0$, the same argument works, run forward to $t = 0$. So $y \equiv 0$ is the only solution.

### P06.D2

- **$y' = y$, $y(0) = 1$:** linear with $p = -1$, $g = 0$, continuous everywhere. The linear theorem gives $(-\infty, \infty)$, and indeed $y = e^{t}$.
- **$y' = y^2$, $y(0) = 1$:** nonlinear. $f = y^2$ and $f_y = 2y$ are continuous everywhere, but the theorem only promises some interval. The solution $y = \frac{1}{1 - t}$ blows up at $t = 1$, so the interval is $(-\infty, 1)$.

Both right-hand sides are perfectly smooth. The difference is that the linear theorem controls the *whole* interval, while the nonlinear one doesn't: $y^2$ grows faster than $y$, fast enough to reach infinity in finite time.

### P06.D3

- **For $t < c$:** $y = 0$, so $y' = 0 = 3\cdot 0^{2/3}$ ✓.
- **For $t > c$:** $y = (t - c)^3$, so $y' = 3(t - c)^2$, and $3y^{2/3} = 3\big((t - c)^3\big)^{2/3} = 3(t - c)^2$ ✓.
- **At $t = c$:** the left derivative is 0 (the zero function). The right derivative is $\lim_{h\to 0^+}\frac{h^3 - 0}{h} = \lim h^2 = 0$. So $y'(c) = 0$, and $3y(c)^{2/3} = 0$ ✓.

So every member of the family is a solution on all of $(-\infty, \infty)$ with $y(0) = 0$ (for $c \ge 0$). That's infinitely many solutions of one IVP.

---

[Back to the problems](../../practice/1-first-order/06-existence-uniqueness.md) · [Back to Chapter 06](../../notes/1-first-order/06-existence-uniqueness.md)
