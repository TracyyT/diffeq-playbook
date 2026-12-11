# Solutions 08 · Exact Equations

> Problems: [practice/1-first-order/08-exact-equations.md](../../practice/1-first-order/08-exact-equations.md) · Notes: [Chapter 08](../../notes/1-first-order/08-exact-equations.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch08_exact_equations.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | (a) exact (b) not (c) exact (d) not |
| A2 | $x^3 + xy + y^2 = C$ |
| A3 | $x\cos y + y = C$ |
| A4 | $F = -\frac{x^2}{2} + \frac{y^3}{3}$ |
| B1 | $x^2y^3 + x - 2y = 0$ |
| B2 | $xe^{2y} + x^2 - y = 0$ |
| B3 | $b = 2$; $x^3 + x^2y^2 + y^4 = C$ |
| B4 | $y = \dfrac{7 - x^2}{\ln x + 3}$ on $(e^{-3}, \infty)$ |
| B5 | $x + e^{xy} + y^2 = C$ |
| C1 | $x^2\cos y - 3x + y^2 = -2$ |
| C2 | $y = -x + \sqrt{x^2 - x^3 + 1}$ on $`(-\infty, x^*)`$, $`x^* \approx 1.4656`$ |
| C3 | $F = x^2y + x + 3y$ |
| C4 | not exact; $y = x^2 + Cx$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P08.A1

- (a) $M_y = 1$, $N_x = 1$: **exact**.
- (b) $M_y = 2y$, $N_x = y$: **not exact**.
- (c) $M_y = -\sin y$, $N_x = -\sin y$: **exact**.
- (d) $M_y = -1$, $N_x = 1$: **not exact**.

### P08.A2

$`F = \int(3x^2 + y)\,dx = x^3 + xy + h(y)`$. Then $F_y = x + h'(y) = x + 2y$, so $h = y^2$.

```math
x^3 + xy + y^2 = C.
```

### P08.A3

$`F = \int\cos y\,dx = x\cos y + h(y)`$. Then $F_y = -x\sin y + h'(y) = 1 - x\sin y$, so $h' = 1$ and $h = y$.

```math
x\cos y + y = C.
```

### P08.A4

$y' = \frac{x}{y^2}$ becomes $`-x + y^2\,y' = 0`$, so $M = -x$ and $N = y^2$. Then $M_y = 0 = N_x$ ✓. And $`F = \int -x\,dx + h(y) = -\frac{x^2}{2} + h(y)`$, with $h' = y^2$:

```math
F = -\frac{x^2}{2} + \frac{y^3}{3}, \qquad -\frac{x^2}{2} + \frac{y^3}{3} = C.
```

Same answer as separating variables.

---

## B · Core

### P08.B1

**Test.** $M_y = 6xy^2$, $N_x = 6xy^2$ ✓.

**Potential.** $`F = \int(2xy^3 + 1)\,dx = x^2y^3 + x + h(y)`$. Then $F_y = 3x^2y^2 + h' = 3x^2y^2 - 2$, so $h = -2y$.

**IVP.** $F(1, 1) = 1 + 1 - 2 = 0$:

```math
x^2y^3 + x - 2y = 0.
```

### P08.B2

**Test.** $M_y = 2e^{2y}$, $N_x = 2e^{2y}$ ✓.

**Potential.** $`F = \int(e^{2y} + 2x)\,dx = xe^{2y} + x^2 + h(y)`$. Then $F_y = 2xe^{2y} + h' = 2xe^{2y} - 1$, so $h = -y$.

**IVP.** $F(0, 0) = 0$:

```math
xe^{2y} + x^2 - y = 0.
```

### P08.B3

**Find $b$.** $M_y = 2bxy$ and $N_x = 4xy$, so $b = 2$.

**Solve.** $`F = \int(3x^2 + 2xy^2)\,dx = x^3 + x^2y^2 + h(y)`$. Then $F_y = 2x^2y + h' = 2x^2y + 4y^3$, so $h = y^4$:

```math
x^3 + x^2y^2 + y^4 = C.
```

### P08.B4

**Test** ($x > 0$). $M_y = \frac{1}{x}$, $N_x = \frac{1}{x}$ ✓.

**Potential.** Here $`\int N\,dy`$ is easier: $F = (\ln x + 3)y + g(x)$. Then $F_x = \frac{y}{x} + g'(x) = \frac{y}{x} + 2x$, so $g = x^2$:

```math
F = y\ln x + 3y + x^2.
```

**IVP.** $F(1, 2) = 0 + 6 + 1 = 7$, so $y(\ln x + 3) + x^2 = 7$.

**Explicit.**

```math
y = \frac{7 - x^2}{\ln x + 3}.
```

**Interval.** We need $x > 0$ (for $\ln$) and $\ln x + 3 \ne 0$, i.e. $x \ne e^{-3} \approx 0.0498$. The initial point $x = 1$ is to the right, so the interval is $(e^{-3}, \infty)$.

### P08.B5

**Test.** $M_y = e^{xy} + xye^{xy}$ and $N_x = e^{xy} + xye^{xy}$ ✓ (product rule on both).

**Potential.** $`F = \int(1 + ye^{xy})\,dx = x + e^{xy} + h(y)`$. Then $F_y = xe^{xy} + h' = xe^{xy} + 2y$, so $h = y^2$:

```math
x + e^{xy} + y^2 = C.
```

---

## C · Exam-style

### P08.C1

**Test.** $M_y = -2x\sin y$ and $N_x = -2x\sin y$, equal, so the equation is exact.

**Potential.** $`F = \int(2x\cos y - 3)\,dx = x^2\cos y - 3x + h(y)`$. Then $F_y = -x^2\sin y + h'(y) = 2y - x^2\sin y$, so $h' = 2y$ and $h = y^2$:

```math
F = x^2\cos y - 3x + y^2.
```

**IVP.** $F(1, 0) = 1 - 3 + 0 = -2$:

```math
x^2\cos y - 3x + y^2 = -2.
```

**Check.** $F_x = 2x\cos y - 3 = M$ ✓ and $F_y = -x^2\sin y + 2y = N$ ✓.

### P08.C2

**Test.** $M_y = 2 = N_x$ ✓.

**Potential.** $F = x^3 + 2xy + h(y)$, and $F_y = 2x + h' = 2x + 2y$, so $h = y^2$. With $F(0, 1) = 1$:

```math
x^3 + 2xy + y^2 = 1.
```

**Explicit.** As a quadratic in $y$: $y^2 + 2xy + (x^3 - 1) = 0$, so

```math
y = -x \pm \sqrt{x^2 - x^3 + 1}.
```

At $x = 0$: $\pm 1$. We need $y(0) = 1$, so take **plus**: $y = -x + \sqrt{x^2 - x^3 + 1}$.

**Interval.** We need $x^2 - x^3 + 1 > 0$, i.e. $x^3 - x^2 - 1 < 0$. The cubic $x^3 - x^2 - 1$ has one real root $`x^* \approx 1.4656`$ (found numerically), and it's negative for $`x < x^*`$. At $`x^*`$ the square root vanishes, and $N = 2(x + y) = 2\sqrt{\cdots} = 0$: a vertical tangent. So the interval is $`(-\infty, x^*)`$, about $(-\infty, 1.4656)$.

### P08.C3

**Check the student's $F$.** $F_x = 4xy + 1 \ne M = 2xy + 1$. Wrong. The term $x^2y$ appeared in *both* integrals and got counted twice.

**Correct method.** $`F = \int(2xy + 1)\,dx = x^2y + x + h(y)`$. Then $F_y = x^2 + h' = x^2 + 3$, so $h = 3y$:

```math
F = x^2y + x + 3y, \qquad x^2y + x + 3y = C.
```

(The "add both integrals" shortcut only works if you keep each shared term **once**. The four-step method avoids the problem.)

### P08.C4

**Not exact.** $M = y + x^2$, $N = -x$, so $M_y = 1$ and $N_x = -1$.

**It's linear.** Rewrite: $-xy' + y + x^2 = 0$, so $y' - \frac{1}{x}y = x$. Then $\mu = \frac{1}{x}$ (for $x > 0$), and $\left(\frac{y}{x}\right)' = 1$, giving $\frac{y}{x} = x + C$:

```math
y = x^2 + Cx.
```

**Check:** $(x^2 + Cx + x^2) - x(2x + C) = 0$ ✓.

---

## D · Challenge

### P08.D1

$y' = \frac{g(x)}{f(y)}$ is equivalent (where $f(y) \ne 0$) to

```math
-g(x) + f(y)\,y' = 0, \qquad M = -g(x),\quad N = f(y).
```

Then $M_y = 0$ and $N_x = 0$, so the equation is exact, with $`F = -\int g\,dx + \int f\,dy`$. Setting $F = C$ is exactly the separable method.

### P08.D2

If the equation is exact, $M = F_x$ and $N = F_y$. Then

```math
M_y = \frac{\partial}{\partial y}F_x = F_{xy}, \qquad N_x = \frac{\partial}{\partial x}F_y = F_{yx}.
```

**Clairaut's theorem** (equality of mixed partials) says $F_{xy} = F_{yx}$ when these second partials are continuous. So $M_y = N_x$.

### P08.D3

**Not exact as given.** $M = 2y$, $N = x$: $M_y = 2 \ne 1 = N_x$.

**Multiply by $x$.** $`2xy + x^2\,y' = 0`$, so $M = 2xy$ and $N = x^2$. Now $M_y = 2x = N_x$ ✓. Then $`F = \int 2xy\,dx = x^2y + h(y)`$ with $h' = 0$:

```math
x^2y = C \quad\Longrightarrow\quad y = \frac{C}{x^2}.
```

**Check as separable.** $\frac{y'}{y} = -\frac{2}{x}$, so $\ln|y| = -2\ln|x| + c$ and $y = \frac{K}{x^2}$ ✓. Same family. (The constant solution $y \equiv 0$ is the case $C = 0$.)

---

[Back to the problems](../../practice/1-first-order/08-exact-equations.md) · [Back to Chapter 08](../../notes/1-first-order/08-exact-equations.md)
