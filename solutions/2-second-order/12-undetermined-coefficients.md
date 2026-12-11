# Solutions 12 · Undetermined Coefficients

> Problems: [practice/2-second-order/12-undetermined-coefficients.md](../../practice/2-second-order/12-undetermined-coefficients.md) · Notes: [Chapter 12](../../notes/2-second-order/12-undetermined-coefficients.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch12_undetermined_coefficients.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $Y = 2t^2 - 1$ |
| A2 | $Y = e^{-t}$ |
| A3 | $Y = -\cos 2t$ |
| A4 | (a) $At^2 + Bt + C$ (b) $Ate^{4t}$ (c) $t(At + B)e^{t}$ (d) $A\cos t + B\sin t$ (e) $e^{2t}(A\cos t + B\sin t)$ |
| B1 | $y = -(2 + 3t)e^{-t} + e^{t} + 1$ |
| B2 | $Y = -2t\cos 2t$; oscillates with growing amplitude |
| B3 | $Y = t^2 - t$ |
| B4 | $Y = 2e^{t}\cos t$ |
| B5 | $y = -\frac{1}{2}\cos t - \frac{3}{2}\sin t + t + \frac{1}{2}e^{t}$ |
| C1 | $y = e^{-2t} + 2te^{t}$ |
| C2 | (a) $te^{-t}(A\cos 2t + B\sin 2t)$ (b) $Ae^{-t}$ (c) $(At + B)\cos 2t + (Ct + D)\sin 2t$ (d) $e^{-t}(A\cos t + B\sin t)$ |
| C3 | $Y = \frac{1}{4}te^{2t} - \frac{1}{5}\sin t$ |
| C4 | $Y = t^3e^{t}$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P12.A1

Roots: $r = \pm 2i$, so the test number $0$ is not a root. Try $Y = At^2 + Bt + C$, with $Y'' = 2A$:

```math
2A + 4(At^2 + Bt + C) = 4A\,t^2 + 4B\,t + (2A + 4C) = 8t^2.
```

So $4A = 8$, $4B = 0$, $2A + 4C = 0$: $A = 2$, $B = 0$, $C = -1$.

```math
Y = 2t^2 - 1.
```

### P12.A2

Roots: $r^2 - 3r + 2 = (r - 1)(r - 2)$, so $-1$ is not a root. With $Y = Ae^{-t}$:

```math
Ae^{-t} + 3Ae^{-t} + 2Ae^{-t} = 6Ae^{-t} = 6e^{-t} \;\Rightarrow\; A = 1.
```

$Y = e^{-t}$. (Shortcut: $P(-1) = 1 + 3 + 2 = 6$, and $\frac{6}{6} = 1$.)

### P12.A3

Roots $\pm i$; the test number $2i$ is not a root. With $Y = A\cos 2t + B\sin 2t$, $Y'' = -4Y$, so

```math
Y'' + Y = -3A\cos 2t - 3B\sin 2t = 3\cos 2t.
```

$A = -1$, $B = 0$: $Y = -\cos 2t$.

### P12.A4

| $g$ | Test number | Root of $(r - 1)(r - 4)$? | Form |
|---|---|---|---|
| (a) $t^2 + 1$ | $0$ | no | $At^2 + Bt + C$ |
| (b) $e^{4t}$ | $4$ | yes, simple | $Ate^{4t}$ |
| (c) $te^{t}$ | $1$ | yes, simple | $t(At + B)e^{t}$ |
| (d) $\sin t$ | $i$ | no | $A\cos t + B\sin t$ |
| (e) $e^{2t}\cos t$ | $2 + i$ | no | $e^{2t}(A\cos t + B\sin t)$ |

In (c), the **whole** polynomial $(At + B)$ is multiplied by $t$, not just one term.

---

## B · Core

### P12.B1

**Homogeneous.** $r^2 + 2r + 1 = (r + 1)^2$, so $y_c = (c_1 + c_2t)e^{-t}$.

**Particular.** Two pieces, test numbers $1$ and $0$, neither a root. For $4e^{t}$: $P(1) = 4$, so $Y_1 = e^{t}$. For $1$: $Y_2 = C$ gives $C = 1$. So $Y = e^{t} + 1$.

**IVP.** $y = (c_1 + c_2t)e^{-t} + e^{t} + 1$ and $y' = c_2e^{-t} - (c_1 + c_2t)e^{-t} + e^{t}$. At $t = 0$:

```math
c_1 + 2 = 0, \qquad c_2 - c_1 + 1 = 0.
```

So $c_1 = -2$ and $c_2 = c_1 - 1 = -3$.

```math
y = -(2 + 3t)\,e^{-t} + e^{t} + 1.
```

### P12.B2

Roots $\pm 2i$, and the test number $2i$ is a root: resonance. Try $Y = t(A\cos 2t + B\sin 2t)$. As in Example 12.7, the terms with a factor $t$ cancel in $Y'' + 4Y$, leaving

```math
Y'' + 4Y = 2(-2A\sin 2t + 2B\cos 2t) = -4A\sin 2t + 4B\cos 2t.
```

Match with $8\sin 2t$: $A = -2$, $B = 0$.

```math
Y = -2t\cos 2t.
```

As $t \to \infty$ it oscillates with amplitude $2t$, which grows without bound.

### P12.B3

Roots: $r^2 + r = r(r + 1)$, so $r = 0$ and $r = -1$. The polynomial has test number $0$, a root, so multiply the basic guess $At + B$ by $t$:

```math
Y = At^2 + Bt, \qquad Y' = 2At + B, \qquad Y'' = 2A.
```

```math
Y'' + Y' = 2A + 2At + B = 2A\,t + (2A + B) = 2t + 1.
```

So $A = 1$ and $B = 1 - 2A = -1$.

```math
Y = t^2 - t.
```

(Without the extra $t$, the guess $At + B$ gives $Y'' + Y' = A$, a constant, which can never equal $2t + 1$.)

### P12.B4

Roots: $r = 1 \pm 2i$. The test number $1 + i$ is not a root. Write $Y = e^{t}u$ with $u = A\cos t + B\sin t$:

```math
Y' = e^{t}(u + u'), \qquad Y'' = e^{t}(u + 2u' + u'').
```

```math
Y'' - 2Y' + 5Y = e^{t}\big[(u + 2u' + u'') - 2(u + u') + 5u\big] = e^{t}\,(u'' + 4u).
```

Since $u'' = -u$, this is $`3u\,e^{t} = e^{t}(3A\cos t + 3B\sin t)`$. Match with $6e^{t}\cos t$: $A = 2$, $B = 0$.

```math
Y = 2e^{t}\cos t.
```

### P12.B5

**Homogeneous.** Roots $\pm i$: $y_c = c_1\cos t + c_2\sin t$.

**Particular.** Pieces $t$ (test number $0$) and $e^{t}$ (test number $1$), neither a root. Try $Y = At + B + Ce^{t}$:

```math
Y'' + Y = Ce^{t} + At + B + Ce^{t} = At + B + 2Ce^{t} = t + e^{t}.
```

So $A = 1$, $B = 0$, $C = \frac{1}{2}$: $Y = t + \frac{1}{2}e^{t}$.

**IVP.** $y' = -c_1\sin t + c_2\cos t + 1 + \frac{1}{2}e^{t}$. At $t = 0$:

```math
c_1 + \tfrac{1}{2} = 0, \qquad c_2 + 1 + \tfrac{1}{2} = 0.
```

```math
y = -\frac{1}{2}\cos t - \frac{3}{2}\sin t + t + \frac{1}{2}e^{t}.
```

---

## C · Exam-style

### P12.C1

**Homogeneous.** $r^2 + r - 2 = (r + 2)(r - 1)$: $y_c = c_1e^{t} + c_2e^{-2t}$.

**Particular.** Test number $1$ is a simple root, so $Y = Ate^{t}$, with $Y' = A(1 + t)e^{t}$ and $Y'' = A(2 + t)e^{t}$:

```math
Y'' + Y' - 2Y = A\big[(2 + t) + (1 + t) - 2t\big]e^{t} = 3A\,e^{t} = 6e^{t} \;\Rightarrow\; A = 2.
```

**IVP.** $y = c_1e^{t} + c_2e^{-2t} + 2te^{t}$, $y' = c_1e^{t} - 2c_2e^{-2t} + 2(1 + t)e^{t}$. At $t = 0$:

```math
c_1 + c_2 = 1, \qquad c_1 - 2c_2 + 2 = 0.
```

Subtracting: $3c_2 - 2 = 1$, so $c_2 = 1$ and $c_1 = 0$.

```math
y = e^{-2t} + 2te^{t}.
```

**Check.** $y(0) = 1$ ✓, $y'(0) = -2 + 2 = 0$ ✓.

### P12.C2

The roots are $r = \frac{-2 \pm\sqrt{4 - 20}}{2} = -1 \pm 2i$.

**(a)** $e^{-t}\sin 2t$ has test number $-1 + 2i$, a root, so multiply by $t$: $Y = te^{-t}(A\cos 2t + B\sin 2t)$.

**(b)** $e^{-t}$ has test number $-1$. That's the real part of the roots but **not** a root, so no change: $Y = Ae^{-t}$.

**(c)** $t\cos 2t$ has test number $2i$, not a root (the roots have real part $-1$): $Y = (At + B)\cos 2t + (Ct + D)\sin 2t$.

**(d)** $e^{-t}\cos t$ has test number $-1 + i$, not a root: $Y = e^{-t}(A\cos t + B\sin t)$.

### P12.C3

The roots of $r^2 - 4 = 0$ are $\pm 2$. The test number of $e^{2t}$ is $2$, a **root**, so $Ae^{2t}$ solves the homogeneous equation and gives $0 = e^{2t}$. The student skipped the modification check. (A second, smaller issue: the trig guess should include $\cos t$ in general. Here its coefficient turns out to be zero, because the equation has no $y'$ term.)

**Correct guess.** $Y = Ate^{2t} + B\cos t + C\sin t$.

- **$e^{2t}$ piece:** $Y_1 = Ate^{2t}$, with $Y_1'' = A(4 + 4t)e^{2t}$, so $Y_1'' - 4Y_1 = 4Ae^{2t}$ and $A = \frac{1}{4}$.
- **Trig piece:** $(B\cos t + C\sin t)'' - 4(B\cos t + C\sin t) = -5B\cos t - 5C\sin t = \sin t$, so $B = 0$, $C = -\frac{1}{5}$.

```math
Y = \frac{1}{4}te^{2t} - \frac{1}{5}\sin t.
```

### P12.C4

$r^2 - 2r + 1 = (r - 1)^2$: $1$ is a **double** root, and $6te^{t}$ has test number $1$. The basic guess $(At + B)e^{t}$ gets multiplied by $t^2$:

```math
Y = t^2(At + B)\,e^{t} = (At^3 + Bt^2)\,e^{t}.
```

**A neat way to substitute.** Write $`Y = u\,e^{t}`$. Then $Y' = (u' + u)e^{t}$, $Y'' = (u'' + 2u' + u)e^{t}$, and

```math
Y'' - 2Y' + Y = e^{t}\big[(u'' + 2u' + u) - 2(u' + u) + u\big] = u''\,e^{t}.
```

So we need $u'' = 6t$. With $u = At^3 + Bt^2$, $u'' = 6At + 2B$, so $A = 1$, $B = 0$:

```math
Y = t^3e^{t}.
```

(The lower powers $t$ and $1$ in $u$ would only give $te^{t}$ and $e^{t}$, which are already in $y_c$.)

---

## D · Challenge

### P12.D1

Let $y$ be any solution. Then

```math
L[y - Y] = L[y] - L[Y] = g - g = 0,
```

so $y - Y$ solves the homogeneous equation. Since $`\{y_1, y_2\}`$ is a fundamental set, $y - Y = c_1y_1 + c_2y_2$ for some constants (Chapter 10). So $y = c_1y_1 + c_2y_2 + Y$.

### P12.D2

**(a)** $L[e^{rt}] = (ar^2 + br + c)e^{rt} = P(r)e^{rt}$.

For $te^{rt}$: $(te^{rt})' = (1 + rt)e^{rt}$ and $(te^{rt})'' = (2r + r^2t)e^{rt}$, so

```math
L[te^{rt}] = \big[a(2r + r^2t) + b(1 + rt) + ct\big]e^{rt} = \big[(ar^2 + br + c)\,t + (2ar + b)\big]e^{rt} = \big(P(r)t + P'(r)\big)e^{rt}.
```

For $t^2e^{rt}$: $(t^2e^{rt})' = (2t + rt^2)e^{rt}$ and $(t^2e^{rt})'' = (2 + 4rt + r^2t^2)e^{rt}$, so

```math
L[t^2e^{rt}] = \big[P(r)\,t^2 + 2(2ar + b)\,t + 2a\big]e^{rt} = \big(P(r)t^2 + 2P'(r)t + P''(r)\big)e^{rt},
```

since $P'(r) = 2ar + b$ and $P''(r) = 2a$.

**(b)** Set $r = \alpha$.
- If $P(\alpha) \ne 0$: $L\big[\frac{k}{P(\alpha)}e^{\alpha t}\big] = ke^{\alpha t}$.
- If $\alpha$ is a simple root, $P(\alpha) = 0$ and $P'(\alpha) \ne 0$: $L[te^{\alpha t}] = P'(\alpha)e^{\alpha t}$, so $Y = \frac{k}{P'(\alpha)}te^{\alpha t}$.
- If $\alpha$ is a double root, $P(\alpha) = P'(\alpha) = 0$: $`L[t^2e^{\alpha t}] = 2a\,e^{\alpha t}`$, so $Y = \frac{k}{2a}t^2e^{\alpha t}$.

This also explains the modification rule: multiplying by $t$ or $t^2$ is exactly what makes the coefficient nonzero.

### P12.D3

**(a)** Since $\omega_0 \ne \omega$, the test number $i\omega_0$ is not a root of $r^2 + \omega^2$. With $Y = A\cos\omega_0t + B\sin\omega_0t$:

```math
Y'' + \omega^2Y = (\omega^2 - \omega_0^2)(A\cos\omega_0t + B\sin\omega_0t) = \cos\omega_0t,
```

so $B = 0$ and

```math
Y = \frac{\cos\omega_0t}{\omega^2 - \omega_0^2}.
```

**(b)** The general solution is $y = c_1\cos\omega t + c_2\sin\omega t + Y$. Then $y(0) = c_1 + \frac{1}{\omega^2 - \omega_0^2} = 0$ gives $c_1 = -\frac{1}{\omega^2 - \omega_0^2}$, and $y'(0) = \omega c_2 = 0$ gives $c_2 = 0$. So

```math
y = \frac{\cos\omega_0t - \cos\omega t}{\omega^2 - \omega_0^2}.
```

**(c)** As $\omega_0 \to \omega$, both numerator and denominator go to $0$. By L'Hôpital's rule in $\omega_0$ (with $t$ fixed):

```math
\lim_{\omega_0\to\omega}\frac{-t\sin\omega_0t}{-2\omega_0} = \frac{t\sin\omega t}{2\omega}.
```

This is the resonant solution: for $\omega = 3$ and forcing $6\cos 3t$ (six times this one), it gives $6\cdot\frac{t\sin 3t}{6} = t\sin 3t$, exactly Example 12.7. Near resonance the amplitude is large, $\frac{2}{\lvert\omega^2 - \omega_0^2\rvert}$ at most, but bounded; exactly at resonance it grows without bound.

---

[Back to the problems](../../practice/2-second-order/12-undetermined-coefficients.md) · [Back to Chapter 12](../../notes/2-second-order/12-undetermined-coefficients.md)
