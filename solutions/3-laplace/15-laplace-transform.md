# Solutions 15 · The Laplace Transform

> Problems: [practice/3-laplace/15-laplace-transform.md](../../practice/3-laplace/15-laplace-transform.md) · Notes: [Chapter 15](../../notes/3-laplace/15-laplace-transform.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch15_laplace_transform.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $5/s$, $s > 0$ |
| A2 | $1/(s+4)$, $s > -4$ |
| A3 | $6/s^4$, $s > 0$ |
| A4 | $s/(s^2+36)$, $s > 0$ |
| A5 | $2/(s^2-4)$, $s > 2$ |
| A6 | $\dfrac{1}{s-3} + \dfrac{7}{s}$, $s > 3$ |
| B1 | $1/(s+2)$, $s > -2$ |
| B2 | $\dfrac{4(1 - e^{-2s})}{s}$ for $s \ne 0$, and $8$ at $s = 0$; all real $s$ |
| B3 | $\dfrac{4}{s^3} - \dfrac{3s}{s^2+16} + \dfrac{1}{s-5}$, $s > 5$ |
| B4 | $\dfrac{2}{s^3} - \dfrac{2}{s^2} + \dfrac{1}{s}$, $s > 0$ |
| B5 | $\dfrac{18}{s(s^2+36)}$, $s > 0$ |
| B6 | $\dfrac{2}{(s-2)^3} - \dfrac{2}{(s+1)^2+4}$, $s > 2$ |
| B7 | $\dfrac{1}{s-2} + \dfrac{2}{s} + \dfrac{1}{s+2}$, $s > 2$ |
| C1 | $\dfrac{1}{(s+1)^2}$, $s > -1$ |
| C2 | $\dfrac{1 - e^{-2(s-1)}}{s-1}$ for $s \ne 1$, and $2$ at $s = 1$; all real $s$ |
| C3 | (a) yes, $a = 3$ (b) no (c) no (d) yes, $a = 0$ |
| C4 | $(s^2 - 3s + 2)F(s) - 2s + 7$ |
| C5 | domain is $s > 2$ |
| D1 | (proof) |
| D2 | (proof) |
| D3 | $\dfrac{b}{s^2 - b^2}$, $s > \lvert b\rvert$ |
| D4 | $f = g = 1$: $1/s \ne 1/s^2$ |

---

## A · Warm-up

### P15.A1
$`\mathcal{L}\{5\} = 5\cdot\frac{1}{s} = \frac{5}{s}`$, valid for $s > 0$.

### P15.A2
Exponential row with $a = -4$: $\dfrac{1}{s - (-4)} = \dfrac{1}{s+4}$, valid for $s > -4$.

### P15.A3
$t^n$ row with $n = 3$: $\dfrac{3!}{s^4} = \dfrac{6}{s^4}$, valid for $s > 0$.

### P15.A4
Cosine row with $b = 6$: $\dfrac{s}{s^2 + 36}$, valid for $s > 0$.

### P15.A5
$\sinh$ row with $b = 2$: $\dfrac{2}{s^2 - 4}$, valid for $s > 2$.

### P15.A6
$\dfrac{1}{s-3}$ needs $s > 3$; $\dfrac{7}{s}$ needs $s > 0$. Both must hold, so

```math
\mathcal{L}\{e^{3t} + 7\} = \frac{1}{s-3} + \frac{7}{s}, \qquad s > 3.
```

---

## B · Core

### P15.B1

Combine the exponentials: $e^{-st}e^{-2t} = e^{-(s+2)t}$. For $s \ne -2$:

```math
\int_0^A e^{-(s+2)t}\,dt = \left[-\frac{e^{-(s+2)t}}{s+2}\right]_0^A = \frac{1 - e^{-(s+2)A}}{s+2}.
```

As $A \to \infty$: if $s + 2 > 0$, then $e^{-(s+2)A} \to 0$ and the limit is $\frac{1}{s+2}$. If $s + 2 < 0$ the exponential blows up; if $s = -2$ the integrand is 1 and the integral is $A \to \infty$. So

```math
\mathcal{L}\{e^{-2t}\} = \frac{1}{s+2}, \qquad s > -2.
```

### P15.B2

Only $[0, 2)$ contributes:

```math
F(s) = \int_0^2 4e^{-st}\,dt = \left[-\frac{4}{s}e^{-st}\right]_0^2 = \frac{4\left(1 - e^{-2s}\right)}{s}, \qquad s \ne 0.
```

At $s = 0$ the integral is $`\int_0^2 4\,dt = 8`$, matching the limit of the formula as $s \to 0$ (by L'Hôpital, $\frac{4\cdot 2e^{-2s}}{1} \to 8$).

It's defined for **every real $s$**: the integral is over the finite interval $[0, 2]$ of a bounded function, so it can't diverge.

### P15.B3

Term by term:

```math
\mathcal{L}\{2t^2\} = 2\cdot\frac{2}{s^3} = \frac{4}{s^3},\quad
\mathcal{L}\{3\cos 4t\} = \frac{3s}{s^2+16},\quad
\mathcal{L}\{e^{5t}\} = \frac{1}{s-5}.
```

```math
F(s) = \frac{4}{s^3} - \frac{3s}{s^2+16} + \frac{1}{s-5}, \qquad s > 5.
```

### P15.B4

Expand: $(t-1)^2 = t^2 - 2t + 1$.

```math
\mathcal{L}\{t^2 - 2t + 1\} = \frac{2}{s^3} - \frac{2}{s^2} + \frac{1}{s}, \qquad s > 0.
```

### P15.B5

Use $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$ with $\theta = 3t$: $\sin^2 3t = \frac{1}{2} - \frac{1}{2}\cos 6t$.

```math
\mathcal{L}\{\sin^2 3t\} = \frac{1}{2s} - \frac{s}{2(s^2+36)}
= \frac{(s^2 + 36) - s^2}{2s(s^2+36)} = \frac{36}{2s(s^2+36)} = \frac{18}{s(s^2+36)}, \qquad s > 0.
```

**Check:** $\sin^2 3t \ge 0$, so the transform should be positive for $s > 0$. It is.

### P15.B6

Both pieces are table rows with an exponential factor:

```math
\mathcal{L}\{t^2e^{2t}\} = \frac{2!}{(s-2)^3} = \frac{2}{(s-2)^3}\ (s>2),
\qquad
\mathcal{L}\{e^{-t}\sin 2t\} = \frac{2}{(s+1)^2 + 4}\ (s > -1).
```

```math
F(s) = \frac{2}{(s-2)^3} - \frac{2}{(s+1)^2+4}, \qquad s > 2.
```

### P15.B7

Expand: $(e^t + e^{-t})^2 = e^{2t} + 2e^te^{-t} + e^{-2t} = e^{2t} + 2 + e^{-2t}$.

```math
F(s) = \frac{1}{s-2} + \frac{2}{s} + \frac{1}{s+2}, \qquad s > 2.
```

The domains are $s > 2$, $s > 0$, $s > -2$; the most restrictive is $s > 2$.

---

## C · Exam-style

### P15.C1

**Set up.** $`e^{-st}\,te^{-t} = t\,e^{-(s+1)t}`$. Write $k = s + 1$ and assume $k \ne 0$.

**Integrate by parts** with $u = t$, $dv = e^{-kt}dt$, so $du = dt$, $v = -\frac{1}{k}e^{-kt}$:

```math
\int_0^A t\,e^{-kt}\,dt = \Big[-\frac{t}{k}e^{-kt}\Big]_0^A + \frac{1}{k}\int_0^A e^{-kt}\,dt
= -\frac{A\,e^{-kA}}{k} + \frac{1 - e^{-kA}}{k^2}.
```

**Take the limit.** If $k > 0$ (that is, $s > -1$):
- $e^{-kA} \to 0$;
- $A e^{-kA} = \dfrac{A}{e^{kA}} \to 0$ by L'Hôpital: $\lim \dfrac{1}{k e^{kA}} = 0$.

So the integral tends to $\frac{1}{k^2}$. If $k \le 0$ the integrand doesn't go to 0 (it's $t e^{|k|t}$ or $t$), so the integral diverges.

```math
\mathcal{L}\{te^{-t}\} = \frac{1}{(s+1)^2}, \qquad s > -1.
```

This matches the table row $t^n e^{at}$ with $n = 1$, $a = -1$.

### P15.C2

**Compute.** Only $[0, 2)$ contributes, and $e^{-st}e^{t} = e^{-(s-1)t}$. For $s \ne 1$:

```math
F(s) = \int_0^2 e^{-(s-1)t}\,dt = \left[-\frac{e^{-(s-1)t}}{s-1}\right]_0^2 = \frac{1 - e^{-2(s-1)}}{s - 1}.
```

**At $s = 1$** the integrand is $e^0 = 1$, so $`F(1) = \int_0^2 1\,dt = 2`$. That's also the limit of the formula as $s \to 1$.

**Why every $s$ works.** The trouble with $`\mathcal{L}\{e^t\}`$ is the *tail*: for $s \le 1$, $e^{-st}e^t$ doesn't decay, so the area out to infinity is infinite. Here $f$ is zero after $t = 2$, so there's no tail. We integrate a continuous function over a finite interval, which is always finite.

### P15.C3

**(a) $t^5e^{3t}$: yes.** It's continuous. Since $t^5 \le e^{t}$ for large $t$, we get $|t^5e^{3t}| \le e^{4t}$ eventually, so it has exponential order. The theorem then gives existence for $s > 4$. In fact any $a > 3$ works, and the table gives $\frac{120}{(s-3)^6}$ for $s > 3$.

**(b) $e^{t^3}$: no.** It's continuous, but not of exponential order. For any $a$, $e^{t^3}/e^{at} = e^{t^3 - at} \to \infty$, so no $Ke^{at}$ bounds it.

**(c) $\dfrac{1}{t-2}$: no.** It has a vertical asymptote at $t = 2$, so it isn't piecewise continuous on $[0, A]$ for $A > 2$. (The integral near $t = 2$ diverges, too.)

**(d) $\sin(e^t)$: yes.** It's continuous and $|\sin(e^t)| \le 1 = e^{0\cdot t}$, so it has exponential order with $a = 0$. It exists for $s > 0$, even though there's no simple formula for it.

### P15.C4

Apply the derivative rule with $f(0) = 2$ and $f'(0) = -1$:

```math
\mathcal{L}\{f''\} = s^2F - 2s - (-1) = s^2F - 2s + 1,
\qquad
\mathcal{L}\{f'\} = sF - 2.
```

Combine with linearity:

```math
\mathcal{L}\{f'' - 3f' + 2f\} = (s^2F - 2s + 1) - 3(sF - 2) + 2F = (s^2 - 3s + 2)\,F(s) - 2s + 7.
```

The coefficient of $F$ is the characteristic polynomial of $y'' - 3y' + 2y$. That's no accident, and Chapter 16 uses it constantly.

### P15.C5

The formula is right but the domain is wrong. For $s < 2$, the integrand $e^{-st}e^{2t} = e^{(2-s)t}$ *grows*, so $\int_0^\infty$ is infinite. At $s = 2$ the integrand is 1, which also gives an infinite area. The transform exists only for $s > 2$.

The formula $\frac{1}{s-2}$ happens to produce a number for $s < 2$, but that number isn't the value of any convergent integral. The domain comes from the integral, not from where the formula is defined.

---

## D · Challenge

### P15.D1

Integrate by parts with $u = t^n$, $dv = e^{-st}dt$, so $du = nt^{n-1}dt$, $v = -\frac{1}{s}e^{-st}$, for $s > 0$:

```math
\int_0^A t^n e^{-st}\,dt = \Big[-\frac{t^n}{s}e^{-st}\Big]_0^A + \frac{n}{s}\int_0^A t^{n-1}e^{-st}\,dt.
```

The boundary term is $-\frac{A^n}{s e^{sA}}$ at the top (it tends to 0, because an exponential beats any power) and 0 at the bottom (since $n \ge 1$). Letting $A \to \infty$:

```math
\mathcal{L}\{t^n\} = \frac{n}{s}\,\mathcal{L}\{t^{n-1}\}.
```

**Unwind it.** Start from $`\mathcal{L}\{t^0\} = \mathcal{L}\{1\} = \frac{1}{s}`$ and apply the rule repeatedly:

```math
\mathcal{L}\{t^n\} = \frac{n}{s}\cdot\frac{n-1}{s}\cdots\frac{1}{s}\cdot\frac{1}{s} = \frac{n!}{s^{n+1}}.
```

### P15.D2

The integrand is $e^{-st}e^{t^2} = e^{t^2 - st} = e^{t(t - s)}$. Whatever $s$ is, once $t \ge \max(s, 0)$ we have $t(t - s) \ge 0$, so the integrand is at least $e^0 = 1$. Therefore

```math
\int_0^A e^{t^2 - st}\,dt \;\ge\; \int_{\max(s,0)}^{A} 1\,dt = A - \max(s, 0) \;\longrightarrow\; \infty.
```

The integral diverges for every $s$, so $e^{t^2}$ has no Laplace transform.

### P15.D3

Let $f(t) = \cosh bt$. Then $f'(t) = b\sinh bt$ and $f(0) = \cosh 0 = 1$. The derivative rule gives

```math
\mathcal{L}\{b\sinh bt\} = s\cdot\frac{s}{s^2 - b^2} - 1 = \frac{s^2 - (s^2 - b^2)}{s^2 - b^2} = \frac{b^2}{s^2 - b^2}.
```

Divide by $b$:

```math
\mathcal{L}\{\sinh bt\} = \frac{b}{s^2 - b^2}, \qquad s > \lvert b\rvert.
```

### P15.D4

Take $f(t) = g(t) = 1$. Then $fg = 1$, so

```math
\mathcal{L}\{f g\} = \mathcal{L}\{1\} = \frac{1}{s},
\qquad\text{but}\qquad
\mathcal{L}\{f\}\,\mathcal{L}\{g\} = \frac{1}{s}\cdot\frac{1}{s} = \frac{1}{s^2}.
```

These differ (for example at $s = 2$: $\frac{1}{2}$ vs $\frac{1}{4}$). Linearity says the transform respects *sums* and *constant multiples*; it says nothing about products.

---

[Back to the problems](../../practice/3-laplace/15-laplace-transform.md) · [Back to Chapter 15](../../notes/3-laplace/15-laplace-transform.md)
