# Solutions 16 · Inverse Transforms and Solving IVPs

> Problems: [practice/3-laplace/16-inverse-transforms-ivps.md](../../practice/3-laplace/16-inverse-transforms-ivps.md) · Notes: [Chapter 16](../../notes/3-laplace/16-inverse-transforms-ivps.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch16_inverse_transforms_ivps.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $2t^2$ |
| A2 | $3e^{-5t}$ |
| A3 | $2\cos 4t$ |
| A4 | $\sin 5t$ |
| A5 | $\frac{1}{6}t^3e^{3t}$ |
| A6 | $e^{-t}\cos 3t$ |
| B1 | $\frac{13}{5}e^{2t} - \frac{8}{5}e^{-3t}$ |
| B2 | $3e^{2t} + 4te^{2t}$ |
| B3 | $4e^{-3t}\cos 2t - \frac{7}{2}e^{-3t}\sin 2t$ |
| B4 | $2 - 3e^{-t} + e^{-3t}$ |
| B5 | $e^{t} - e^{-t}\cos 2t + \frac{3}{2}e^{-t}\sin 2t$ |
| B6 | $y = e^{2t} + e^{3t}$ |
| B7 | $y = te^{t}$ |
| C1 | $k = -3$: $\frac{3}{4}e^{t} + \frac{5}{4}e^{-3t}$; $k = 1$: $2e^{-t} - te^{-t}$; $k = 5$: $2e^{-t}\cos 2t - \frac{1}{2}e^{-t}\sin 2t$ |
| C2 | $y = e^{-t} + te^{-t} + 2t^2e^{-t}$ |
| C3 | $y = \cos 3t + 2t - \frac{2}{3}\sin 3t$ |
| C4 | $y = 1 + e^{t}(2\sin t - \cos t)$ |
| C5 | $-\frac{1}{9}e^{-t} - \frac{1}{3}te^{-t} + \frac{1}{9}e^{2t}$ |
| D1 | $y = -1 + e^{t} + e^{-t}$ |
| D2 | $y = y_0e^{-2t} + (2y_0 + y_1)te^{-2t}$ |
| D3 | $\delta(t) - \sin t$ |
| D4 | both |

---

## A · Warm-up

### P16.A1
$\dfrac{4}{s^3} = 2\cdot\dfrac{2!}{s^3}$, so the inverse is $2t^2$.

### P16.A2
$3\cdot\dfrac{1}{s-(-5)}$ inverts to $3e^{-5t}$.

### P16.A3
$2\cdot\dfrac{s}{s^2+4^2}$ inverts to $2\cos 4t$.

### P16.A4
$\dfrac{5}{s^2+5^2}$ already has $b = 5$ on top, so it inverts to $\sin 5t$.

### P16.A5
$\dfrac{1}{(s-3)^4} = \dfrac{1}{3!}\cdot\dfrac{3!}{(s-3)^4}$, so the inverse is $\dfrac{t^3e^{3t}}{6}$.

### P16.A6
This is exactly the $e^{at}\cos bt$ row with $a = -1$, $b = 3$: $e^{-t}\cos 3t$.

---

## B · Core

### P16.B1

Factor: $s^2 + s - 6 = (s+3)(s-2)$. Form: $\dfrac{A}{s-2} + \dfrac{B}{s+3}$. Cover-up:

```math
A = \left.\frac{s+11}{s+3}\right|_{s=2} = \frac{13}{5},
\qquad
B = \left.\frac{s+11}{s-2}\right|_{s=-3} = \frac{8}{-5} = -\frac{8}{5}.
```

```math
\mathcal{L}^{-1} = \frac{13}{5}e^{2t} - \frac{8}{5}e^{-3t}.
```

### P16.B2

Rewrite the numerator around $s = 2$: $3s - 2 = 3(s - 2) + 4$.

```math
\frac{3(s-2) + 4}{(s-2)^2} = \frac{3}{s-2} + \frac{4}{(s-2)^2}
\quad\Longrightarrow\quad
3e^{2t} + 4te^{2t}.
```

### P16.B3

**Irreducible?** Discriminant $36 - 52 = -16 < 0$, so yes.

**Complete the square.** $s^2 + 6s + 13 = (s+3)^2 + 2^2$, so $a = -3$ and $b = 2$.

**Split the numerator.** $4s + 5 = 4(s+3) - 7 = 4(s+3) - \frac{7}{2}\cdot 2$.

```math
\frac{4s+5}{(s+3)^2+2^2} = 4\cdot\frac{s+3}{(s+3)^2+2^2} - \frac{7}{2}\cdot\frac{2}{(s+3)^2+2^2}
\quad\Longrightarrow\quad
4e^{-3t}\cos 2t - \frac{7}{2}e^{-3t}\sin 2t.
```

### P16.B4

Three distinct linear factors, so use cover-up for all three:

```math
\frac{6}{s(s+1)(s+3)}:\qquad
s = 0:\ \frac{6}{(1)(3)} = 2,\qquad
s = -1:\ \frac{6}{(-1)(2)} = -3,\qquad
s = -3:\ \frac{6}{(-3)(-2)} = 1.
```

```math
\mathcal{L}^{-1} = 2 - 3e^{-t} + e^{-3t}.
```

**Check at $s = 1$:** the original gives $\frac{6}{1\cdot2\cdot4} = \frac{3}{4}$; the decomposition gives $2 - \frac{3}{2} + \frac{1}{4} = \frac{3}{4}$ ✓.

### P16.B5

$s^2 + 2s + 5$ has discriminant $4 - 20 < 0$, so it's irreducible. The form is $\dfrac{A}{s-1} + \dfrac{Bs+C}{s^2+2s+5}$.

**Cover-up for $A$:** $\left.\dfrac{5s+3}{s^2+2s+5}\right|_{s=1} = \dfrac{8}{8} = 1$.

**Compare coefficients.** $5s + 3 = A(s^2+2s+5) + (Bs+C)(s-1)$:
- $s^2$: $0 = A + B$, so $B = -1$.
- constant: $3 = 5A - C$, so $C = 2$.
- $s$ (check): $2A - B + C = 2 + 1 + 2 = 5$ ✓.

**Invert the quadratic piece.** $s^2 + 2s + 5 = (s+1)^2 + 2^2$, and $-s + 2 = -(s+1) + 3 = -(s+1) + \frac{3}{2}\cdot 2$:

```math
\mathcal{L}^{-1} = e^{t} - e^{-t}\cos 2t + \frac{3}{2}e^{-t}\sin 2t.
```

### P16.B6

**Transform.**

```math
(s^2Y - 2s - 5) - 5(sY - 2) + 6Y = 0
\quad\Longrightarrow\quad
(s^2 - 5s + 6)Y = 2s + 5 - 10 = 2s - 5.
```

**Decompose.** $s^2 - 5s + 6 = (s-2)(s-3)$. Cover-up: at $s = 2$, $\frac{-1}{-1} = 1$; at $s = 3$, $\frac{1}{1} = 1$.

```math
y(t) = e^{2t} + e^{3t}.
```

**Check.** $y(0) = 2$ ✓, $y'(0) = 2 + 3 = 5$ ✓.

### P16.B7

**Transform.** $sY - 0 - Y = \dfrac{1}{s-1}$, so

```math
Y = \frac{1}{(s-1)^2}
\quad\Longrightarrow\quad
y(t) = te^{t}.
```

The forcing $e^t$ matches the root $s = 1$ of the left side, which creates the double root. Laplace handles it automatically.

**Check.** $y' - y = (e^t + te^t) - te^t = e^t$ ✓, and $y(0) = 0$ ✓.

---

## C · Exam-style

### P16.C1

The discriminant of $s^2 + 2s + k$ is $4 - 4k$.

**$k = -3$ (positive discriminant, two real roots).** $s^2 + 2s - 3 = (s+3)(s-1)$. Cover-up: at $s = 1$, $\frac{3}{4}$; at $s = -3$, $\frac{-5}{-4} = \frac{5}{4}$.

```math
\frac{3}{4}e^{t} + \frac{5}{4}e^{-3t}.
```

**$k = 1$ (zero discriminant, repeated root).** $s^2 + 2s + 1 = (s+1)^2$, and $2s + 1 = 2(s+1) - 1$:

```math
\frac{2}{s+1} - \frac{1}{(s+1)^2} \quad\Longrightarrow\quad 2e^{-t} - te^{-t}.
```

**$k = 5$ (negative discriminant, complex roots).** $s^2 + 2s + 5 = (s+1)^2 + 2^2$, and $2s + 1 = 2(s+1) - 1 = 2(s+1) - \frac{1}{2}\cdot 2$:

```math
2e^{-t}\cos 2t - \frac{1}{2}e^{-t}\sin 2t.
```

### P16.C2

**Transform.** $y(0) = 1$, $y'(0) = 0$:

```math
(s^2Y - s) + 2(sY - 1) + Y = \frac{4}{s+1}
\quad\Longrightarrow\quad
(s+1)^2\,Y = s + 2 + \frac{4}{s+1}.
```

**Solve.**

```math
Y = \frac{s + 2}{(s+1)^2} + \frac{4}{(s+1)^3}.
```

**Decompose.** Rewrite $s + 2 = (s + 1) + 1$:

```math
Y = \frac{1}{s+1} + \frac{1}{(s+1)^2} + \frac{4}{(s+1)^3},
```

and $\frac{4}{(s+1)^3} = 2\cdot\frac{2!}{(s+1)^3}$.

```math
y(t) = e^{-t} + te^{-t} + 2t^2e^{-t}.
```

**Check.** $y(0) = 1$ ✓. $y' = e^{-t}\big(-1 + 1 - t + 4t - 2t^2\big) = e^{-t}(3t - 2t^2)$, so $y'(0) = 0$ ✓.

### P16.C3

**Transform.** $y(0) = 1$, $y'(0) = 0$:

```math
s^2Y - s + 9Y = \frac{18}{s^2}
\quad\Longrightarrow\quad
Y = \frac{s}{s^2+9} + \frac{18}{s^2(s^2+9)}.
```

**Decompose the second piece.** Since both factors are in $s^2$, use $18 = 2\big[(s^2 + 9) - s^2\big]$:

```math
\frac{18}{s^2(s^2+9)} = 2\left(\frac{1}{s^2} - \frac{1}{s^2+9}\right) = \frac{2}{s^2} - \frac{2}{3}\cdot\frac{3}{s^2+9}.
```

**Invert.**

```math
y(t) = \cos 3t + 2t - \frac{2}{3}\sin 3t.
```

**Check.** $y(0) = 1$ ✓, $y'(0) = 0 + 2 - 2 = 0$ ✓.

### P16.C4

**Transform.** $y(0) = 0$, $y'(0) = 1$:

```math
(s^2Y - 1) - 2sY + 2Y = \frac{2}{s}
\quad\Longrightarrow\quad
Y = \frac{1}{s^2-2s+2} + \frac{2}{s(s^2-2s+2)}.
```

**Decompose** $\dfrac{2}{s(s^2-2s+2)} = \dfrac{A}{s} + \dfrac{Bs + C}{s^2-2s+2}$. Cover-up gives $A = \frac{2}{2} = 1$. Clearing denominators, $2 = A(s^2 - 2s + 2) + (Bs + C)s$:
- $s^2$: $0 = A + B$, so $B = -1$.
- $s$: $0 = -2A + C$, so $C = 2$.

**Complete the square.** $s^2 - 2s + 2 = (s-1)^2 + 1$. Rewrite every piece over it:

```math
Y = \frac{1}{s} + \frac{1 + (-s + 2)}{(s-1)^2+1} = \frac{1}{s} + \frac{-(s-1) + 2}{(s-1)^2+1}.
```

**Invert.**

```math
y(t) = 1 - e^{t}\cos t + 2e^{t}\sin t = 1 + e^{t}(2\sin t - \cos t).
```

**Check.** $y(0) = 1 - 1 = 0$ ✓. $y' = e^t(2\sin t - \cos t) + e^t(2\cos t + \sin t) = e^t(3\sin t + \cos t)$, so $y'(0) = 1$ ✓.

### P16.C5

**Why it fails.** Clearing denominators in the student's form gives

```math
1 = A(s - 2) + B(s+1)^2 = Bs^2 + (A + 2B)s + (B - 2A).
```

The $s^2$ coefficient forces $B = 0$, and then the $s$ coefficient forces $A = 0$, which makes the constant term 0, not 1. No choice works because the form is missing a term.

**Correct form.** The repeated factor needs both powers:

```math
\frac{1}{(s+1)^2(s-2)} = \frac{A}{s+1} + \frac{B}{(s+1)^2} + \frac{C}{s-2}.
```

- $C$ (cover $s - 2$, $s = 2$): $\frac{1}{9}$.
- $B$ (top power, cover $(s+1)^2$, $s = -1$): $\frac{1}{-3} = -\frac{1}{3}$.
- $A$: clear denominators, $1 = A(s+1)(s-2) + B(s-2) + C(s+1)^2$. The $s^2$ terms give $A + C = 0$, so $A = -\frac{1}{9}$.

```math
\mathcal{L}^{-1} = -\frac{1}{9}e^{-t} - \frac{1}{3}te^{-t} + \frac{1}{9}e^{2t}.
```

---

## D · Challenge

### P16.D1

**Transform.**

```math
\big(s^3Y - s^2\cdot 1 - s\cdot 0 - 2\big) - \big(sY - 1\big) = 0
\quad\Longrightarrow\quad
(s^3 - s)Y = s^2 + 1.
```

**Decompose.** $s^3 - s = s(s-1)(s+1)$. Cover-up:

```math
s = 0:\ \frac{1}{(-1)(1)} = -1,\qquad
s = 1:\ \frac{2}{(1)(2)} = 1,\qquad
s = -1:\ \frac{2}{(-1)(-2)} = 1.
```

```math
y(t) = -1 + e^{t} + e^{-t}.
```

**Check.** $y(0) = 1$, $y'(0) = 1 - 1 = 0$, $y''(0) = 1 + 1 = 2$ ✓.

### P16.D2

**Transform.**

```math
(s^2Y - sy_0 - y_1) + 4(sY - y_0) + 4Y = 0
\quad\Longrightarrow\quad
Y = \frac{(s + 4)y_0 + y_1}{(s+2)^2}.
```

**Rewrite the numerator around $-2$:** $(s+4)y_0 + y_1 = y_0(s + 2) + (2y_0 + y_1)$.

```math
Y = \frac{y_0}{s+2} + \frac{2y_0 + y_1}{(s+2)^2}
\quad\Longrightarrow\quad
y(t) = y_0e^{-2t} + (2y_0 + y_1)\,te^{-2t}.
```

**Why only these two.** Whatever the initial conditions, the denominator is $(s+2)^2$, the characteristic polynomial. Its partial fractions only ever produce $\frac{1}{s+2}$ and $\frac{1}{(s+2)^2}$, which invert to $e^{-2t}$ and $te^{-2t}$. The initial conditions only choose the coefficients.

### P16.D3

**Divide.** $\dfrac{s^2}{s^2+1} = \dfrac{(s^2 + 1) - 1}{s^2+1} = 1 - \dfrac{1}{s^2+1}$.

**Invert.** The constant 1 is $e^{-0\cdot s}$, the transform of $\delta(t)$ (Chapter 18), and $\frac{1}{s^2+1}$ inverts to $\sin t$:

```math
\mathcal{L}^{-1}\left\{\frac{s^2}{s^2+1}\right\} = \delta(t) - \sin t.
```

Improper fractions always lead to impulses (or their derivatives), which is why they rarely show up in ordinary IVPs.

### P16.D4

Both are right. The decomposition is

```math
\frac{2}{s(s^2+4)} = \frac{1}{2}\left(\frac{1}{s} - \frac{s}{s^2+4}\right)
\quad\Longrightarrow\quad
\frac{1}{2}\left(1 - \cos 2t\right),
```

and the double-angle identity says $\frac{1}{2}(1 - \cos 2t) = \sin^2 t$. They're the same continuous function written two ways, and by uniqueness there's only one inverse. When two answers disagree in form, check whether an identity connects them before assuming one is wrong.

---

[Back to the problems](../../practice/3-laplace/16-inverse-transforms-ivps.md) · [Back to Chapter 16](../../notes/3-laplace/16-inverse-transforms-ivps.md)
