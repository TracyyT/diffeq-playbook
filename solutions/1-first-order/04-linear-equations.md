# Solutions 04 · Linear Equations and Integrating Factors

> Problems: [practice/1-first-order/04-linear-equations.md](../../practice/1-first-order/04-linear-equations.md) · Notes: [Chapter 04](../../notes/1-first-order/04-linear-equations.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch04_linear_equations.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $y' + \frac{1}{t}y = \frac{e^t}{t^2}$; $p = \frac{1}{t}$, $g = \frac{e^t}{t^2}$; valid for $t \ne 0$ |
| A2 | $\mu = t^2$ |
| A3 | $\mu = \sec t$ |
| A4 | $y = 2 + Ce^{-4t}$ |
| A5 | $y = e^{2t} + Ce^{t}$ |
| B1 | $y = \left(\frac{t^2}{2} + 1\right)e^{-2t}$ |
| B2 | $y = \frac{3}{5}t + \frac{2}{5}t^{-4}$, $t > 0$ |
| B3 | $y = \sin t$, $0 < t < \pi$ |
| B4 | $y = 2e^{3t} - 2$ |
| B5 | $y = 1 + Ce^{-t^2}$ |
| C1 | $y = \dfrac{t^2 - 6}{2(t - 3)}$ on $(-\infty, 3)$ |
| C2 | $y = \frac{1}{5}(\cos 2t + 2\sin 2t) - \frac{1}{5}e^{-t}$; amplitude $\frac{1}{\sqrt5}$ |
| C3 | $y = (t^2 + 1)e^{t^2}$ |
| C4 | $y = \frac{1}{2} + \frac{C}{t^2}$ |
| C5 | $y = 2t - 2 + Ce^{-t/2}$; approaches the line $y = 2t - 2$ |
| D1 | (proof) |
| D2 | $`y = e^{-t^2}\int_0^t e^{s^2}\,ds`$; $y'(0) = 1$ |
| D3 | $y = \dfrac{1}{1 + Ce^{t}}$ (and $y \equiv 0$) |

---

## A · Warm-up

### P04.A1

Divide by $t^2$ (allowed when $t \ne 0$):

```math
y' + \frac{1}{t}\,y = \frac{e^{t}}{t^2}, \qquad p = \frac{1}{t},\quad g = \frac{e^{t}}{t^2}.
```

Valid on $t > 0$ or on $t < 0$, but not across $t = 0$. (Here $\mu = t$, and the remaining integral $`\int\frac{e^t}{t}\,dt`$ isn't elementary, so a full solution would use the definite-integral form.)

### P04.A2

$`\int\frac{2}{t}\,dt = 2\ln t`$ for $t > 0$, so $\mu = e^{2\ln t} = t^2$.

### P04.A3

$`\int\tan t\,dt = -\ln|\cos t|`$. On $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, $\cos t > 0$, so $\mu = e^{-\ln\cos t} = \frac{1}{\cos t} = \sec t$.

**Check:** $(\sec t)' = \sec t\tan t = \mu p$ ✓.

### P04.A4

$\mu = e^{4t}$, so $(e^{4t}y)' = 8e^{4t}$, giving $e^{4t}y = 2e^{4t} + C$:

```math
y = 2 + Ce^{-4t}.
```

### P04.A5

$p = -1$, so $\mu = e^{-t}$. Then $(e^{-t}y)' = e^{-t}e^{2t} = e^{t}$, giving $e^{-t}y = e^{t} + C$:

```math
y = e^{2t} + Ce^{t}.
```

---

## B · Core

### P04.B1

$\mu = e^{2t}$, so $(e^{2t}y)' = e^{2t}\cdot te^{-2t} = t$. Integrate: $e^{2t}y = \frac{t^2}{2} + C$. At $t = 0$: $1 = C$.

```math
y = \left(\frac{t^2}{2} + 1\right)e^{-2t}, \qquad -\infty < t < \infty.
```

### P04.B2

**Standard form** ($t > 0$): $y' + \frac{4}{t}y = 3$. So $\mu = e^{4\ln t} = t^4$.

**Integrate.** $(t^4y)' = 3t^4$, so $t^4y = \frac{3}{5}t^5 + C$ and $y = \frac{3}{5}t + Ct^{-4}$.

**Initial condition.** $1 = \frac{3}{5} + C$, so $C = \frac{2}{5}$:

```math
y = \frac{3}{5}t + \frac{2}{5}t^{-4}, \qquad t > 0.
```

### P04.B3

**Integrating factor.** On $(0, \pi)$, $\sin t > 0$, so $\mu = e^{\ln\sin t} = \sin t$.

**Integrate.** $(y\sin t)' = 2\sin t\cos t = \sin 2t$, so

```math
y\sin t = -\tfrac{1}{2}\cos 2t + C.
```

**Initial condition.** At $t = \frac{\pi}{2}$: $1\cdot 1 = -\frac{1}{2}\cos\pi + C = \frac{1}{2} + C$, so $C = \frac{1}{2}$.

**Simplify.** Using $1 - \cos 2t = 2\sin^2 t$:

```math
y = \frac{\frac{1}{2}(1 - \cos 2t)}{\sin t} = \frac{\sin^2 t}{\sin t} = \sin t, \qquad 0 < t < \pi.
```

**Check:** $y' + \cot t\cdot y = \cos t + \cos t = 2\cos t$ ✓.

### P04.B4

$\mu = e^{-3t}$, so $(e^{-3t}y)' = 6e^{-3t}$, giving $e^{-3t}y = -2e^{-3t} + C$ and $y = -2 + Ce^{3t}$. At $t = 0$: $C = 2$.

```math
y = 2e^{3t} - 2.
```

### P04.B5

**As a linear equation.** $\mu = e^{t^2}$, so $(e^{t^2}y)' = 2te^{t^2}$. Integrate (substitute $u = t^2$): $e^{t^2}y = e^{t^2} + C$, so

```math
y = 1 + Ce^{-t^2}.
```

**As a separable equation.** $y' = 2t(1 - y)$. Constant solution: $y \equiv 1$. Otherwise $\frac{y'}{1-y} = 2t$, so $-\ln|1 - y| = t^2 + c$, which gives $1 - y = Ke^{-t^2}$, i.e. $y = 1 - Ke^{-t^2}$. Same family (rename $-K$ as $C$, with $C = 0$ giving $y \equiv 1$).

---

## C · Exam-style

### P04.C1

**Shortcut.** The coefficient of $y$ is $1$, and $(t - 3)' = 1$. So the left side is already $\big((t - 3)y\big)'$:

```math
\big((t-3)y\big)' = t \quad\Longrightarrow\quad (t - 3)y = \frac{t^2}{2} + C.
```

**Initial condition.** At $t = 0$: $-3\cdot 1 = C$, so $C = -3$:

```math
y = \frac{\frac{t^2}{2} - 3}{t - 3} = \frac{t^2 - 6}{2(t - 3)}.
```

**Interval.** The standard form $y' + \frac{1}{t-3}y = \frac{t}{t-3}$ breaks at $t = 3$. The initial time $t = 0$ is to the left, so the interval is $(-\infty, 3)$. As $t \to 3^-$, the numerator tends to $3 \ne 0$ and the denominator to $0$, so $y$ blows up.

### P04.C2

$\mu = e^{t}$, so $(e^{t}y)' = e^{t}\cos 2t$.

**The integral (by parts twice).** Let $`J = \int e^{t}\cos 2t\,dt`$. With $u = \cos 2t$, $`dv = e^t\,dt`$:

```math
J = e^{t}\cos 2t + 2\int e^{t}\sin 2t\,dt.
```

Again, with $u = \sin 2t$: $`\int e^{t}\sin 2t\,dt = e^{t}\sin 2t - 2J`$. So

```math
J = e^{t}\cos 2t + 2e^{t}\sin 2t - 4J \quad\Longrightarrow\quad J = \frac{e^{t}(\cos 2t + 2\sin 2t)}{5}.
```

**General solution.** $y = \frac{1}{5}(\cos 2t + 2\sin 2t) + Ce^{-t}$. At $t = 0$: $0 = \frac{1}{5} + C$, so $C = -\frac{1}{5}$:

```math
y = \underbrace{\tfrac{1}{5}(\cos 2t + 2\sin 2t)}_{\text{steady state}} \;\underbrace{-\;\tfrac{1}{5}e^{-t}}_{\text{transient}}.
```

**Amplitude.** $a\cos\theta + b\sin\theta$ has amplitude $\sqrt{a^2 + b^2}$, so here $\sqrt{\frac{1}{25} + \frac{4}{25}} = \frac{1}{\sqrt 5} \approx 0.447$.

### P04.C3

$p = -2t$, so $\mu = e^{-t^2}$. Then $(e^{-t^2}y)' = e^{-t^2}\cdot 2te^{t^2} = 2t$, which integrates to $e^{-t^2}y = t^2 + C$. At $t = 0$: $C = 1$.

```math
y = (t^2 + 1)\,e^{t^2}, \qquad -\infty < t < \infty.
```

### P04.C4

**Why it fails.** With the wrong $\mu = e^{2t}$:

```math
e^{2t}(ty' + 2y) = te^{2t}y' + 2e^{2t}y,
\qquad\text{but}\qquad
(e^{2t}y)' = e^{2t}y' + 2e^{2t}y.
```

The $y'$ terms don't match ($te^{2t}$ vs $e^{2t}$), so the left side isn't a product-rule derivative. The formula $\mu = e^{\int p}$ requires the coefficient of $y'$ to be 1.

**Correct solution.** Standard form on $t > 0$: $y' + \frac{2}{t}y = \frac{1}{t}$. So $\mu = t^2$ and $(t^2y)' = t$, giving $t^2y = \frac{t^2}{2} + C$:

```math
y = \frac{1}{2} + \frac{C}{t^2}, \qquad t > 0.
```

### P04.C5

$\mu = e^{t/2}$, so $(e^{t/2}y)' = (1 + t)e^{t/2}$. By parts, with $u = 1 + t$, $dv = e^{t/2}dt$, $v = 2e^{t/2}$:

```math
\int(1 + t)e^{t/2}\,dt = 2(1 + t)e^{t/2} - \int 2e^{t/2}\,dt = 2(1 + t)e^{t/2} - 4e^{t/2} = (2t - 2)e^{t/2}.
```

So

```math
y = 2t - 2 + Ce^{-t/2}.
```

For large $t$ the transient $Ce^{-t/2}$ vanishes, and every solution approaches the line $y = 2t - 2$. (That line is itself a solution, the $C = 0$ case.)

---

## D · Challenge

### P04.D1

By the product rule and the chain rule:

```math
\big(e^{P}y\big)' = e^{P}y' + \big(e^{P}\big)'y = e^{P}y' + e^{P}P'y = e^{P}\big(y' + py\big).
```

**In one sentence:** multiplying $y' + py = g$ by $e^{P}$ turns the left side into the single derivative $(e^{P}y)'$, so the equation becomes $(e^Py)' = e^Pg$, which you solve by integrating once.

### P04.D2

$\mu = e^{t^2}$, so $(e^{t^2}y)' = e^{t^2}$. Integrate from 0 to $t$, using $y(0) = 0$:

```math
y(t) = e^{-t^2}\int_0^t e^{s^2}\,ds.
```

**$y'(0)$ without the integral.** Read it off the ODE: $y' = 1 - 2ty$, so $y'(0) = 1 - 0 = 1$. (Differentiating the formula with the product rule and the Fundamental Theorem of Calculus gives the same thing.)

### P04.D3

**Substitute.** $v = \frac{1}{y}$, so $y = \frac{1}{v}$ and $y' = -\frac{v'}{v^2}$. Then $y' + y = y^2$ becomes

```math
-\frac{v'}{v^2} + \frac{1}{v} = \frac{1}{v^2} \quad\Longrightarrow\quad -v' + v = 1 \quad\Longrightarrow\quad v' - v = -1,
```

after multiplying by $v^2$. That's linear.

**Solve for $v$.** $\mu = e^{-t}$, so $(e^{-t}v)' = -e^{-t}$, giving $e^{-t}v = e^{-t} + C$ and $v = 1 + Ce^{t}$.

**Back to $y$.**

```math
y = \frac{1}{1 + Ce^{t}}.
```

The substitution assumed $y \ne 0$. And $y \equiv 0$ is also a solution ($0 + 0 = 0$), which this family misses.

---

[Back to the problems](../../practice/1-first-order/04-linear-equations.md) · [Back to Chapter 04](../../notes/1-first-order/04-linear-equations.md)
