# Solutions 13 · Variation of Parameters

> Problems: [practice/2-second-order/13-variation-of-parameters.md](../../practice/2-second-order/13-variation-of-parameters.md) · Notes: [Chapter 13](../../notes/2-second-order/13-variation-of-parameters.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch13_variation_of_parameters.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | undetermined coefficients: (a), (d); variation of parameters: (b), (c), (e), (f) |
| A2 | $y_1 = e^{t}$, $y_2 = e^{2t}$, $W = e^{3t}$; $u_1' = -e^{-t}g$, $u_2' = e^{-2t}g$ |
| A3 | $Y = t^3$ |
| B1 | $`Y = -2t\cos 2t + \sin 2t\,\ln(\sin 2t)`$ |
| B2 | $Y = (e^{t} + e^{2t})\ln(1 + e^{t})$ |
| B3 | $`Y = \frac{t^2}{4}(2\ln t - 3)\,e^{-t}`$ |
| B4 | $Y = -\frac{3}{2}t$ |
| B5 | $y = (1 - t)e^{t} + te^{t}\ln t$ |
| C1 | $Y = t^2 - 2t + 2$ |
| C2 | $Y = -te^{-t}$ (variation of parameters also gives an extra $-\frac13e^{-t}$) |
| C3 | $g$ must be $2t^2$; $Y = \frac{t^4}{5}$ |
| C4 | (b) $\frac{1}{3}e^{2t} - \frac{1}{2}e^{t} + \frac{1}{6}e^{-t}$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P13.A1

- **(a)** Undetermined coefficients: constant coefficients, and $t^2e^{t}$ is in the table.
- **(b)** Variation of parameters: $\ln t$ isn't in the table.
- **(c)** Variation of parameters: $\sec t$ isn't in the table.
- **(d)** Undetermined coefficients: $e^{-t}\sin t$ is in the table. (Its test number $-1 + i$ is a root of $r^2 + 2r + 2$, so the guess needs a factor $t$, but the method still works.)
- **(e)** Variation of parameters: the coefficients $t^2$ and $t$ aren't constant.
- **(f)** Variation of parameters: $\frac{1}{1 + t^2}$ isn't in the table.

### P13.A2

$r^2 - 3r + 2 = (r - 1)(r - 2)$, so $y_1 = e^{t}$, $y_2 = e^{2t}$, and

```math
W = e^{t}\cdot 2e^{2t} - e^{t}\cdot e^{2t} = e^{3t}.
```

```math
u_1' = -\frac{e^{2t}g}{e^{3t}} = -e^{-t}g, \qquad u_2' = \frac{e^{t}g}{e^{3t}} = e^{-2t}g.
```

### P13.A3

$W = 1\cdot 1 - 0\cdot t = 1$. With $g = 6t$:

```math
u_1' = -t\cdot 6t = -6t^2, \qquad u_2' = 1\cdot 6t = 6t,
```

so $u_1 = -2t^3$ and $u_2 = 3t^2$, and

```math
Y = -2t^3\cdot 1 + 3t^2\cdot t = t^3.
```

**Check.** Integrating $y'' = 6t$ twice gives $y = t^3 + c_1 + c_2t$ ✓.

---

## B · Core

### P13.B1

$y_1 = \cos 2t$, $y_2 = \sin 2t$, $W = 2$, and $g = \frac{4}{\sin 2t}$:

```math
u_1' = -\frac{\sin 2t\cdot 4\csc 2t}{2} = -2, \qquad u_2' = \frac{\cos 2t\cdot 4\csc 2t}{2} = \frac{2\cos 2t}{\sin 2t}.
```

So $u_1 = -2t$ and, with $w = \sin 2t$, $u_2 = \ln\lvert\sin 2t\rvert = \ln(\sin 2t)$, since $\sin 2t > 0$ on $0 < t < \frac{\pi}{2}$.

```math
Y = -2t\cos 2t + \sin 2t\,\ln(\sin 2t).
```

### P13.B2

From P13.A2, with $g = \frac{e^{3t}}{1 + e^{t}}$:

```math
u_1' = -\frac{e^{2t}}{1 + e^{t}}, \qquad u_2' = \frac{e^{t}}{1 + e^{t}}.
```

**$u_2$.** The numerator is the derivative of the denominator: $u_2 = \ln(1 + e^{t})$.

**$u_1$.** With $w = e^{t}$, $`dw = e^{t}\,dt`$, so $`e^{2t}\,dt = w\,dw`$:

```math
u_1 = -\int \frac{w}{1 + w}\,dw = -\int \left(1 - \frac{1}{1 + w}\right)dw = -w + \ln(1 + w) = -e^{t} + \ln(1 + e^{t}).
```

**Combine.**

```math
Y = \big(-e^{t} + \ln(1 + e^{t})\big)e^{t} + \ln(1 + e^{t})\,e^{2t} = -e^{2t} + (e^{t} + e^{2t})\ln(1 + e^{t}).
```

Drop $-e^{2t}$ (it's $-y_2$):

```math
Y = (e^{t} + e^{2t})\ln(1 + e^{t}).
```

### P13.B3

$(r + 1)^2 = 0$: $y_1 = e^{-t}$, $y_2 = te^{-t}$, $W = e^{-2t}$. With $g = e^{-t}\ln t$, the exponentials cancel:

```math
u_1' = -\frac{te^{-t}\cdot e^{-t}\ln t}{e^{-2t}} = -t\ln t, \qquad u_2' = \frac{e^{-t}\cdot e^{-t}\ln t}{e^{-2t}} = \ln t.
```

**Integrate by parts.**

```math
\int t\ln t\,dt = \frac{t^2}{2}\ln t - \int \frac{t^2}{2}\cdot\frac{1}{t}\,dt = \frac{t^2}{2}\ln t - \frac{t^2}{4}, \qquad \int \ln t\,dt = t\ln t - t.
```

So $u_1 = -\frac{t^2}{2}\ln t + \frac{t^2}{4}$ and $u_2 = t\ln t - t$. Then

```math
\begin{aligned}
Y &= \left(-\frac{t^2}{2}\ln t + \frac{t^2}{4}\right)e^{-t} + (t\ln t - t)\,te^{-t} \\
&= \left(\frac{t^2}{2}\ln t - \frac{3t^2}{4}\right)e^{-t} = \frac{t^2}{4}\,(2\ln t - 3)\,e^{-t}.
\end{aligned}
```

### P13.B4

**Standard form.** $y'' - \frac{2}{t^2}y = \frac{3}{t}$, so $g = \frac{3}{t}$.

**Wronskian.** $W = t^2\cdot(-t^{-2}) - 2t\cdot t^{-1} = -1 - 2 = -3$.

```math
u_1' = -\frac{t^{-1}\cdot 3t^{-1}}{-3} = t^{-2}, \qquad u_2' = \frac{t^2\cdot 3t^{-1}}{-3} = -t.
```

So $u_1 = -t^{-1}$, $u_2 = -\frac{t^2}{2}$, and

```math
Y = -t^{-1}\cdot t^2 - \frac{t^2}{2}\cdot t^{-1} = -t - \frac{t}{2} = -\frac{3}{2}t.
```

**Check.** $t^2\cdot 0 - 2\left(-\frac32t\right) = 3t$ ✓.

### P13.B5

$(r - 1)^2 = 0$: $y_1 = e^{t}$, $y_2 = te^{t}$, $W = e^{2t}$. With $g = \frac{e^{t}}{t}$:

```math
u_1' = -\frac{te^{t}\cdot e^{t}/t}{e^{2t}} = -1, \qquad u_2' = \frac{e^{t}\cdot e^{t}/t}{e^{2t}} = \frac{1}{t}.
```

So $u_1 = -t$, $u_2 = \ln t$, and $Y = -te^{t} + te^{t}\ln t$. Drop $-te^{t}$ (it's $-y_2$): $Y = te^{t}\ln t$.

**IVP.** $y = (c_1 + c_2t)e^{t} + te^{t}\ln t$, and

```math
y' = c_2e^{t} + (c_1 + c_2t)e^{t} + e^{t}\ln t + te^{t}\ln t + e^{t}.
```

At $t = 1$ ($\ln 1 = 0$):

```math
(c_1 + c_2)\,e = 0, \qquad (c_1 + 2c_2)\,e + e = 0.
```

So $c_1 = -c_2$ and $c_1 + 2c_2 = -1$, giving $c_2 = -1$, $c_1 = 1$.

```math
y = (1 - t)\,e^{t} + te^{t}\ln t.
```

---

## C · Exam-style

### P13.C1

**Standard form.** Divide by $t$:

```math
y'' + \frac{t - 1}{t}\,y' - \frac{1}{t}\,y = t, \qquad g = t.
```

**Wronskian.**

```math
W = e^{-t}\cdot 1 - (-e^{-t})(t - 1) = e^{-t}\,(1 + t - 1) = te^{-t}.
```

**Formulas.**

```math
u_1' = -\frac{(t - 1)\cdot t}{te^{-t}} = -(t - 1)\,e^{t}, \qquad u_2' = \frac{e^{-t}\cdot t}{te^{-t}} = 1.
```

**Integrate.** By parts, $`\int (t - 1)e^{t}\,dt = (t - 1)e^{t} - e^{t} = (t - 2)e^{t}`$, so $u_1 = -(t - 2)e^{t}$. And $u_2 = t$.

```math
Y = -(t - 2)e^{t}\cdot e^{-t} + t\,(t - 1) = -(t - 2) + t^2 - t = t^2 - 2t + 2.
```

**Check.** $Y' = 2t - 2$, $Y'' = 2$:

```math
t(2) + (t - 1)(2t - 2) - (t^2 - 2t + 2) = 2t + 2t^2 - 4t + 2 - t^2 + 2t - 2 = t^2. \checkmark
```

### P13.C2

The roots of $r^2 - r - 2 = (r - 2)(r + 1)$ are $2$ and $-1$.

**Undetermined coefficients.** The test number $-1$ is a simple root, so $Y = Ate^{-t}$, and $A = \frac{3}{P'(-1)} = \frac{3}{2(-1) - 1} = -1$:

```math
Y = -te^{-t}.
```

**Variation of parameters.** $y_1 = e^{2t}$, $y_2 = e^{-t}$,

```math
W = e^{2t}(-e^{-t}) - 2e^{2t}e^{-t} = -3e^{t}.
```

```math
u_1' = -\frac{e^{-t}\cdot 3e^{-t}}{-3e^{t}} = e^{-3t}, \qquad u_2' = \frac{e^{2t}\cdot 3e^{-t}}{-3e^{t}} = -1.
```

So $u_1 = -\frac{1}{3}e^{-3t}$ and $u_2 = -t$:

```math
Y = -\frac{1}{3}e^{-3t}e^{2t} - te^{-t} = -\frac{1}{3}e^{-t} - te^{-t}.
```

**Why both are right.** The two answers differ by $-\frac{1}{3}e^{-t}$, which is a multiple of $y_2$ and solves the homogeneous equation. Particular solutions are only determined up to such terms; after adding $y_c$, both give the same general solution.

### P13.C3

**The wrong $Y$ fails.** $Y = \frac{t^6}{14}$ has $Y'' = \frac{30t^4}{14}$, so

```math
t^2Y'' - 2Y = \frac{30t^6}{14} - \frac{2t^6}{14} = 2t^6 \ne 2t^4.
```

**The mistake.** The formulas need $g$ from **standard form**. Dividing by $t^2$ gives $y'' - \frac{2}{t^2}y = 2t^2$, so $g = 2t^2$, not $2t^4$.

**Correct computation.**

```math
u_1' = -\frac{t^{-1}\cdot 2t^2}{-3} = \frac{2t}{3}, \qquad u_2' = \frac{t^2\cdot 2t^2}{-3} = -\frac{2t^4}{3}.
```

So $u_1 = \frac{t^2}{3}$, $u_2 = -\frac{2t^5}{15}$, and

```math
Y = \frac{t^2}{3}\cdot t^2 - \frac{2t^5}{15}\cdot t^{-1} = \frac{t^4}{3} - \frac{2t^4}{15} = \frac{t^4}{5}.
```

**Check.** $t^2\cdot\frac{12t^2}{5} - \frac{2t^4}{5} = 2t^4$ ✓.

### P13.C4

**(a)** $W = -2$. With definite integrals from $0$ (the variable of integration is $s$):

```math
Y = -e^{t}\int_0^t \frac{e^{-s}g(s)}{-2}\,ds + e^{-t}\int_0^t \frac{e^{s}g(s)}{-2}\,ds = \int_0^t \frac{e^{t - s} - e^{-(t - s)}}{2}\,g(s)\,ds.
```

The fraction is $\sinh(t - s)$, so $`Y = \int_0^t \sinh(t - s)\,g(s)\,ds`$.

**(b)** With $g(s) = e^{2s}$ and $\sinh(t - s) = \frac{1}{2}\big(e^{t}e^{-s} - e^{-t}e^{s}\big)$:

```math
\begin{aligned}
Y &= \frac{1}{2}\left[e^{t}\int_0^t e^{s}\,ds - e^{-t}\int_0^t e^{3s}\,ds\right]
= \frac{1}{2}\left[e^{t}(e^{t} - 1) - e^{-t}\,\frac{e^{3t} - 1}{3}\right] \\
&= \frac{1}{3}e^{2t} - \frac{1}{2}e^{t} + \frac{1}{6}e^{-t}.
\end{aligned}
```

Undetermined coefficients gives $Y = \frac{e^{2t}}{P(2)} = \frac{1}{3}e^{2t}$. The extra terms $-\frac12e^{t} + \frac16e^{-t}$ solve the homogeneous equation; they're there because the integral version also makes $Y(0) = Y'(0) = 0$.

---

## D · Challenge

### P13.D1

Write the equations as

```math
\begin{aligned}
u_1'y_1 + u_2'y_2 &= 0, \\
u_1'y_1' + u_2'y_2' &= g.
\end{aligned}
```

**Eliminate $u_2'$.** Multiply the first by $y_2'$ and the second by $y_2$, then subtract:

```math
u_1'\,(y_1y_2' - y_1'y_2) = -y_2\,g \;\Rightarrow\; u_1' = -\frac{y_2\,g}{W}.
```

**Eliminate $u_1'$.** Multiply the first by $y_1'$ and the second by $y_1$, then subtract the first from the second:

```math
u_2'\,(y_1y_2' - y_1'y_2) = y_1\,g \;\Rightarrow\; u_2' = \frac{y_1\,g}{W}.
```

### P13.D2

Let $`F(t, s) = \frac{y_1(s)y_2(t) - y_1(t)y_2(s)}{W(s)}\,g(s)`$. At $t = t_0$ the integral is over an interval of length zero, so $Y(t_0) = 0$.

By the given rule,

```math
Y'(t) = F(t, t) + \int_{t_0}^{t} \frac{y_1(s)y_2'(t) - y_1'(t)y_2(s)}{W(s)}\,g(s)\,ds.
```

And $`F(t, t) = \frac{y_1(t)y_2(t) - y_1(t)y_2(t)}{W(t)}\,g(t) = 0`$. So $Y'(t_0)$ is again an integral over a zero-length interval: $Y'(t_0) = 0$.

(The vanishing of $F(t, t)$ is condition (1) of Section 13.1 in disguise.)

### P13.D3

With $y_1 = \cos\omega t$, $y_2 = \sin\omega t$ and $W = \omega$, the fraction in P13.D2 is

```math
\frac{\cos\omega s\,\sin\omega t - \cos\omega t\,\sin\omega s}{\omega} = \frac{\sin\omega(t - s)}{\omega},
```

by the sine subtraction formula. With $t_0 = 0$, P13.D2 says this $Y$ has $Y(0) = Y'(0) = 0$, so it is the solution:

```math
y(t) = \frac{1}{\omega}\int_0^t \sin\omega(t - s)\,g(s)\,ds.
```

**For $g = 1$.**

```math
y = \frac{1}{\omega}\left[\frac{\cos\omega(t - s)}{\omega}\right]_{s = 0}^{s = t} = \frac{1 - \cos\omega t}{\omega^2}.
```

(Check: $y'' + \omega^2y = \cos\omega t + 1 - \cos\omega t = 1$ ✓.)

**Comparison with Chapter 19.** Taking Laplace transforms of $y'' + \omega^2y = g$ from rest gives $`Y(s) = \frac{1}{s^2 + \omega^2}\,G(s)`$, and $\frac{1}{s^2 + \omega^2}$ is the transform of $\frac{\sin\omega t}{\omega}$. The convolution theorem gives exactly the same integral. Two different methods, one formula.

---

[Back to the problems](../../practice/2-second-order/13-variation-of-parameters.md) · [Back to Chapter 13](../../notes/2-second-order/13-variation-of-parameters.md)
