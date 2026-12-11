# Solutions 01 · What an ODE Is

> Problems: [practice/1-first-order/01-what-is-an-ode.md](../../practice/1-first-order/01-what-is-an-ode.md) · Notes: [Chapter 01](../../notes/1-first-order/01-what-is-an-ode.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch01_what_is_an_ode.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | order 2; linear; nonhomogeneous; not autonomous |
| A2 | order 1; nonlinear; autonomous |
| A3 | order 3; linear; homogeneous; not autonomous |
| A4, A5 | (verification) |
| A6 | $y = \sin t + C$ |
| B1 | $y(0) = 2$, $y'(0) = -3$ |
| B2 | $r = 1, 3$ |
| B3 | $m = 1, 2$ |
| B4 | $y = -e^{-t} + t^2 + 4$ |
| B5 | $y = t^3 - 2t + 1$ |
| B6 | $y = 4 - 3e^{-3t}$; $y \to 4$ |
| C1 | $A = 20\left(1 - e^{-t/4}\right)$; equilibrium 20 mg; $t = 4\ln 4 \approx 5.545$ h |
| C2 | $(-\infty, 2)$ for $y(0) = \frac{1}{2}$; $(2, \infty)$ for $y(3) = -1$ |
| C3 | $y = \sqrt{25 - t^2}$ on $(-5, 5)$ |
| C4 | see solution |
| C5 | negative $K$ and $K = 0$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P01.A1
Highest derivative $y''$: **order 2**. $y$, $y'$, $y''$ appear to the first power with constant coefficients, so it's **linear**. $g(t) = e^t \ne 0$: **nonhomogeneous**. $t$ appears (in $e^t$): **not autonomous**.

### P01.A2
**Order 1.** The $y^3$ term makes it **nonlinear**. No $t$ appears: **autonomous**.

### P01.A3
**Order 3.** The coefficient $t$ in front of $y'''$ is fine, so it's **linear**. Every term contains $y$ or a derivative: **homogeneous**. The $t$ coefficient makes it **not autonomous**.

### P01.A4
$y' = -12e^{-3t}$, so $y' + 3y = -12e^{-3t} + 12e^{-3t} = 0$ ✓, for every $t$.

### P01.A5
$y' = 3t^2$, so $ty' - 3y = 3t^3 - 3t^3 = 0$ ✓, for every $t$.

### P01.A6
Integrate: $y = \sin t + C$.

---

## B · Core

### P01.B1
$y' = -6\sin 3t - 3\cos 3t$ and $y'' = -18\cos 3t + 9\sin 3t$. Then

```math
y'' + 9y = (-18\cos 3t + 9\sin 3t) + (18\cos 3t - 9\sin 3t) = 0 \;✓
```

$y(0) = 2\cdot 1 - 0 = 2$, and $y'(0) = 0 - 3\cdot 1 = -3$.

### P01.B2
With $y = e^{rt}$: $(r^2 - 4r + 3)e^{rt} = 0$. Since $e^{rt} \ne 0$, we need $r^2 - 4r + 3 = (r - 1)(r - 3) = 0$, so $r = 1$ or $r = 3$.

### P01.B3
With $y = t^m$: $y' = mt^{m-1}$ and $y'' = m(m-1)t^{m-2}$. Then

```math
t^2y'' - 2ty' + 2y = \big[m(m-1) - 2m + 2\big]t^m = (m^2 - 3m + 2)\,t^m.
```

Each term ends up with $t^m$ because the powers of $t$ in the coefficients match the drop in power from differentiating. For $t > 0$, $t^m \ne 0$, so $m^2 - 3m + 2 = (m-1)(m-2) = 0$: $m = 1$ or $m = 2$.

### P01.B4
Integrate: $y = -e^{-t} + t^2 + C$. At $t = 0$: $3 = -1 + 0 + C$, so $C = 4$.

```math
y = -e^{-t} + t^2 + 4.
```

**Check:** $y' = e^{-t} + 2t$ ✓.

### P01.B5
First integration: $y' = 3t^2 + C_1$. Then $y'(0) = C_1 = -2$, so $y' = 3t^2 - 2$.

Second integration: $y = t^3 - 2t + C_2$. Then $y(0) = C_2 = 1$.

```math
y = t^3 - 2t + 1.
```

### P01.B6
This is $y' = ay - b$ with $a = -3$ and $b = -12$. The equilibrium is $\frac{b}{a} = 4$ (check: $-12 + 12 = 0$). Using the formula:

```math
y = 4 + (1 - 4)e^{-3t} = 4 - 3e^{-3t}.
```

Since $e^{-3t} \to 0$, $y \to 4$, the equilibrium.

---

## C · Exam-style

### P01.C1

**(a)**
- Independent variable: $t$, time in hours.
- Dependent variable: $A(t)$, the amount of drug in the body in mg.
- Parameters: infusion rate 5 mg/h; clearance constant $0.25$ per hour.

Rate of change = rate in − rate out:

```math
\frac{dA}{dt} = 5 - 0.25A, \qquad A(0) = 0.
```

Units: mg/h on both sides.

**(b)** Equilibrium: $0 = 5 - 0.25A$ gives $A = 20$ mg. With $a = -0.25$, $\frac{b}{a} = 20$, and $A_0 = 0$:

```math
A(t) = 20 + (0 - 20)e^{-0.25t} = 20\left(1 - e^{-t/4}\right).
```

**Check:** $A' = 5e^{-t/4}$ and $5 - 0.25A = 5 - 5 + 5e^{-t/4} = 5e^{-t/4}$ ✓.

**(c)** Solve $20(1 - e^{-t/4}) = 15$:

```math
1 - e^{-t/4} = \tfrac{3}{4} \;\Longrightarrow\; e^{-t/4} = \tfrac{1}{4} \;\Longrightarrow\; -\tfrac{t}{4} = \ln\tfrac{1}{4} = -\ln 4 \;\Longrightarrow\; t = 4\ln 4 \approx 5.545 \text{ hours}.
```

### P01.C2

**(a)** $y = (2 - t)^{-1}$, so $y' = -(2 - t)^{-2}\cdot(-1) = (2 - t)^{-2} = y^2$ ✓.

**(b)** The formula breaks at $t = 2$.
- $y(0) = \frac{1}{2}$: $t = 0$ lies in $(-\infty, 2)$, so that's the interval.
- $y(3) = \frac{1}{2-3} = -1$: $t = 3$ lies in $(2, \infty)$, so that's the interval.

Same formula, two different IVPs, two different intervals.

### P01.C3

**Implicit differentiation.** Differentiate $t^2 + y^2 = 25$ with respect to $t$, treating $y$ as a function of $t$:

```math
2t + 2y\,y' = 0 \quad\Longrightarrow\quad y' = -\frac{t}{y} \qquad (y \ne 0).
```

So any differentiable function defined by the circle (away from $y = 0$) solves the ODE.

**Explicit solution.** Solve for $y$: $y = \pm\sqrt{25 - t^2}$. The condition $y(0) = 5 > 0$ picks the $+$ sign:

```math
y = \sqrt{25 - t^2}.
```

**Interval.** It's defined for $-5 \le t \le 5$, but at $t = \pm 5$ we get $y = 0$ and $y' = -t/y$ is undefined (the tangent is vertical). So the largest open interval is $(-5, 5)$.

### P01.C4

| | Order | Linear? | Homogeneous? | Autonomous? |
|---|---|---|---|---|
| (a) $y'' + ty = 0$ | 2 | yes | yes | no |
| (b) $y' + y^2 = t$ | 1 | no ($y^2$) | — | no |
| (c) $y'' + 4y = 4$ | 2 | yes | no | yes |
| (d) $e^{t}y' = y$ | 1 | yes | yes | no |
| (e) $yy'' = 1$ | 2 | no ($yy''$) | — | yes |
| (f) $y^{(4)} + y' = 0$ | 4 | yes | yes | yes |

Notes: (c) is autonomous but **not** homogeneous. (d) is linear because $e^t$ is just a coefficient; rewriting it as $y' - e^{-t}y = 0$ makes that clear.

### P01.C5

Two things are missing.

1. $\ln y$ should be $\ln|y|$, since $y$ could be negative. Then $|y| = e^C e^{2t}$, so $y = \pm e^Ce^{2t}$: **negative** $K$ works too.
2. Dividing by $y$ assumed $y \ne 0$. But $y \equiv 0$ is also a solution, which corresponds to $K = 0$.

**Correct general solution:** $y = Ke^{2t}$ with $K$ **any** real number.

---

## D · Challenge

### P01.D1

$y = \frac{1}{1-t}$ solves $y' = y^2$ (Example 1.3). Try $Y = 2y = \frac{2}{1-t}$:

```math
Y' = \frac{2}{(1-t)^2}, \qquad Y^2 = \frac{4}{(1-t)^2}.
```

These aren't equal ($Y' - Y^2 = -2y^2 \ne 0$), so $2y$ is not a solution. Scaling fails because the right side $y^2$ scales by $4$ when $y$ scales by $2$, while $y'$ only scales by $2$. In a linear homogeneous equation every term scales by the same factor, which is exactly why multiples of solutions work there.

### P01.D2

**Verify.** With $y = y_0(1 - y_0t)^{-1}$:

```math
y' = y_0\cdot\big(-(1 - y_0t)^{-2}\big)\cdot(-y_0) = \frac{y_0^2}{(1 - y_0t)^2} = y^2 \;✓, \qquad y(0) = y_0 \;✓.
```

**Blow-up.** The denominator is zero at $t = 1/y_0$.
- **$y_0 > 0$:** $1/y_0 > 0$, so the solution blows up at the *positive* time $t = 1/y_0$. Interval: $(-\infty, 1/y_0)$. The bigger $y_0$ is, the sooner it blows up.
- **$y_0 < 0$:** $1/y_0 < 0$, so the trouble is in the past. Interval: $(1/y_0, \infty)$. Going forward the solution exists forever and tends to 0.
- ($y_0 = 0$ gives $y \equiv 0$, valid on $(-\infty, \infty)$.)

The interval depends on the initial value, not just on the equation. That's a hallmark of nonlinear ODEs (Chapter 06).

### P01.D3

**Yes.** Away from 0 it's straightforward:
- For $t > 0$: $y = t^2$, so $y' = 2t = 2|t|$ ✓.
- For $t < 0$: $y = -t^2$, so $y' = -2t = 2|t|$ ✓.

**At $t = 0$** use the definition of the derivative:

```math
y'(0) = \lim_{h\to 0}\frac{h|h| - 0}{h} = \lim_{h\to 0}|h| = 0 = 2|0| \;✓.
```

So $y$ is differentiable everywhere and satisfies the equation on $(-\infty, \infty)$, even though it's built from two formulas. (It isn't twice differentiable at 0, but the equation only needs $y'$.)

---

[Back to the problems](../../practice/1-first-order/01-what-is-an-ode.md) · [Back to Chapter 01](../../notes/1-first-order/01-what-is-an-ode.md)
