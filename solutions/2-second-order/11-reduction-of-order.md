# Solutions 11 · Reduction of Order

> Problems: [practice/2-second-order/11-reduction-of-order.md](../../practice/2-second-order/11-reduction-of-order.md) · Notes: [Chapter 11](../../notes/2-second-order/11-reduction-of-order.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch11_reduction_of_order.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $v'' = 0$; $y_2 = te^{-5t}$ |
| A2 | $v = k_1 + k_2t^{-2}$ |
| A3 | $v = t$; $y_2 = t^2$ |
| B1 | $y_2 = t^{-2}$; $W = -3t^{-2}$ |
| B2 | $y_2 = t - 1$ |
| B3 | $y_2 = t^{-2}\ln t$; $y = t^{-2}(1 + 2\ln t)$ |
| B4 | $y_2 = \cos 2t$ (up to a constant factor) |
| B5 | $y_2 = t^2e^{t}$ |
| C1 | $y_2 = t^3\ln t$; $W = t^5$; $y = 2t^3\ln t$ |
| C2 | $y_2 = \frac{\cos t}{t}$ |
| C3 | $p = -\frac{3}{t}$, not $-3t$; $y_2 = t^2\ln t$ |
| C4 | $y = 3t - 2t\ln t$; largest value $2\sqrt e \approx 3.30$ at $t = \sqrt e$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P11.A1

With $y = ve^{-5t}$:

```math
y' = (v' - 5v)\,e^{-5t}, \qquad y'' = (v'' - 10v' + 25v)\,e^{-5t}.
```

Substitute and divide by $e^{-5t}$:

```math
(v'' - 10v' + 25v) + 10(v' - 5v) + 25v = v'' + (-10 + 10)\,v' + (25 - 50 + 25)\,v = v''.
```

So $v'' = 0$, $v = k_1 + k_2t$, and taking $v = t$:

```math
y_2 = te^{-5t}.
```

### P11.A2

With $w = v'$: $tw' + 3w = 0$, so $\frac{w'}{w} = -\frac{3}{t}$. Then $\ln\lvert w\rvert = -3\ln t + K$ and $w = Ct^{-3}$. Integrating,

```math
v = -\frac{C}{2}\,t^{-2} + k_1 = k_1 + k_2t^{-2},
```

where $k_2 = -\frac{C}{2}$ is just another constant.

### P11.A3

$`-\int p\,dt = \int \frac{2}{t}\,dt = 2\ln t`$, so $`e^{-\int p\,dt} = t^2`$. Then

```math
v' = \frac{t^2}{t^2} = 1, \qquad v = t, \qquad y_2 = v\,y_1 = t^2.
```

(An equation with these solutions is $t^2y'' - 2ty' + 2y = 0$.)

---

## B · Core

### P11.B1

**Check.** $y_1' = 1$, $y_1'' = 0$: $t^2(0) + 2t(1) - 2t = 0$ ✓.

**Formula.** Standard form: $y'' + \frac{2}{t}y' - \frac{2}{t^2}y = 0$, so $p = \frac{2}{t}$ and $`e^{-\int p\,dt} = e^{-2\ln t} = t^{-2}`$:

```math
v' = \frac{t^{-2}}{t^2} = t^{-4}, \qquad v = -\frac{t^{-3}}{3}, \qquad y_2 = v\,y_1 = -\frac{t^{-2}}{3}.
```

Drop the constant factor: $y_2 = t^{-2}$.

**Check.** $y_2' = -2t^{-3}$, $y_2'' = 6t^{-4}$: $6t^{-2} - 4t^{-2} - 2t^{-2} = 0$ ✓.

**Wronskian.**

```math
W[t, t^{-2}] = t\cdot(-2t^{-3}) - 1\cdot t^{-2} = -2t^{-2} - t^{-2} = -3t^{-2} \ne 0.
```

### P11.B2

**Check.** $y_1' = -e^{-t}$, $y_1'' = e^{-t}$:

```math
te^{-t} + (t - 1)(-e^{-t}) - e^{-t} = (t - t + 1 - 1)\,e^{-t} = 0. \checkmark
```

**Substitute** $y = ve^{-t}$: $y' = (v' - v)e^{-t}$, $y'' = (v'' - 2v' + v)e^{-t}$. Divide by $e^{-t}$ and collect:
- $v''$: $t$.
- $v'$: $-2t + (t - 1) = -(t + 1)$.
- $v$: $t - (t - 1) - 1 = 0$ ✓.

So $tv'' - (t + 1)v' = 0$.

**Reduce.** $\frac{w'}{w} = \frac{t + 1}{t} = 1 + \frac{1}{t}$, so $\ln\lvert w\rvert = t + \ln t + K$ and $w = te^{t}$.

**Integrate** by parts ($u = t$, $`dv = e^{t}\,dt`$):

```math
v = \int te^{t}\,dt = te^{t} - e^{t} = (t - 1)\,e^{t}.
```

**Second solution.** $y_2 = (t - 1)e^{t}\cdot e^{-t} = t - 1$.

**Check.** $t(0) + (t - 1)(1) - (t - 1) = 0$ ✓. General solution: $y = c_1e^{-t} + c_2(t - 1)$.

### P11.B3

**Check.** $y_1' = -2t^{-3}$, $y_1'' = 6t^{-4}$: $6t^{-2} - 10t^{-2} + 4t^{-2} = 0$ ✓.

**Formula.** $p = \frac{5}{t}$, so $`e^{-\int p\,dt} = t^{-5}`$ and $y_1^2 = t^{-4}$:

```math
v' = \frac{t^{-5}}{t^{-4}} = \frac{1}{t}, \qquad v = \ln t, \qquad y_2 = t^{-2}\ln t.
```

**IVP.** $y = c_1t^{-2} + c_2t^{-2}\ln t$ and

```math
y' = -2c_1t^{-3} + c_2\big(t^{-3} - 2t^{-3}\ln t\big).
```

At $t = 1$: $c_1 = 1$ and $-2c_1 + c_2 = 0$, so $c_2 = 2$.

```math
y = t^{-2}\,(1 + 2\ln t).
```

### P11.B4

There's no $y'$ term, so $p = 0$ and $`e^{-\int p\,dt} = 1`$:

```math
v' = \frac{1}{\sin^2 2t} = \csc^2 2t, \qquad v = -\frac{1}{2}\cot 2t.
```

(Check: $\frac{d}{dt}\cot 2t = -2\csc^2 2t$.) Then

```math
y_2 = v\,y_1 = -\frac{1}{2}\cdot\frac{\cos 2t}{\sin 2t}\cdot\sin 2t = -\frac{1}{2}\cos 2t.
```

Dropping the factor: $y_2 = \cos 2t$, the solution Chapter 09 gives directly from the roots $\pm 2i$. We needed $\sin 2t \ne 0$, which is why the problem used $0 < t < \frac{\pi}{2}$, but the answer works everywhere.

### P11.B5

**Check.** $`te^{t} - (2t + 1)e^{t} + (t + 1)e^{t} = (t - 2t - 1 + t + 1)\,e^{t} = 0`$ ✓.

**Substitute** $y = ve^{t}$: $y' = (v' + v)e^{t}$, $y'' = (v'' + 2v' + v)e^{t}$. Divide by $e^{t}$ and collect:
- $v''$: $t$.
- $v'$: $2t - (2t + 1) = -1$.
- $v$: $t - (2t + 1) + (t + 1) = 0$ ✓.

So $tv'' - v' = 0$, and $\frac{w'}{w} = \frac{1}{t}$ gives $w = t$. Then $v = \frac{t^2}{2}$, and dropping the $\frac12$:

```math
y_2 = t^2e^{t}.
```

(The formula agrees: $p = -\frac{2t + 1}{t} = -2 - \frac{1}{t}$, $`e^{-\int p\,dt} = te^{2t}`$, and $v' = \frac{te^{2t}}{e^{2t}} = t$.)

---

## C · Exam-style

### P11.C1

**(a)** $y_1' = 3t^2$, $y_1'' = 6t$: $6t^3 - 15t^3 + 9t^3 = 0$ ✓.

Substitute $y = vt^3$, with $y' = v't^3 + 3t^2v$ and $y'' = v''t^3 + 6t^2v' + 6tv$:

```math
\begin{aligned}
t^2y'' &= t^5v'' + 6t^4v' + 6t^3v \\
-5ty' &= \phantom{t^5v''} - 5t^4v' - 15t^3v \\
9y &= \phantom{t^5v'' - 5t^4v'} + 9t^3v
\end{aligned}
```

The $v$ terms add to $(6 - 15 + 9)t^3v = 0$, leaving $t^5v'' + t^4v' = 0$. With $w = v'$: $w' + \frac{1}{t}w = 0$, so $w = \frac{1}{t}$ and $v = \ln t$.

```math
y_2 = t^3\ln t.
```

**(b)** $y_2' = 3t^2\ln t + t^2$, so

```math
W = t^3\big(3t^2\ln t + t^2\big) - 3t^2\cdot t^3\ln t = t^5.
```

Abel: $p = -\frac{5}{t}$, so $W = Ce^{5\ln t} = Ct^5$. It matches with $C = 1$, as Section 11.4 predicts.

**(c)** $y = c_1t^3 + c_2t^3\ln t$, $y' = 3c_1t^2 + c_2(3t^2\ln t + t^2)$. At $t = 1$: $c_1 = 0$ and $3c_1 + c_2 = 2$, so $c_2 = 2$.

```math
y = 2t^3\ln t.
```

### P11.C2

**Check.** A neat trick: $(ty)'' = ty'' + 2y'$, so the equation is $(ty)'' + (ty) = 0$. With $y_1 = \frac{\sin t}{t}$, $ty_1 = \sin t$, and $(\sin t)'' + \sin t = 0$ ✓.

**Formula.** $p = \frac{2}{t}$, so $`e^{-\int p\,dt} = t^{-2}`$. With $y_1^2 = \frac{\sin^2 t}{t^2}$:

```math
v' = \frac{t^{-2}}{\sin^2 t / t^2} = \frac{1}{\sin^2 t} = \csc^2 t, \qquad v = -\cot t.
```

```math
y_2 = -\cot t\cdot\frac{\sin t}{t} = -\frac{\cos t}{t}.
```

Dropping the sign: $y_2 = \frac{\cos t}{t}$. (By the trick, $ty_2 = \cos t$ also solves $u'' + u = 0$ ✓.)

### P11.C3

The formula needs $p$ from **standard form**. Dividing by $t^2$:

```math
y'' - \frac{3}{t}\,y' + \frac{4}{t^2}\,y = 0, \qquad p = -\frac{3}{t}.
```

The student used the coefficient $-3t$ from before dividing. Correctly, $`e^{-\int p\,dt} = e^{3\ln t} = t^3`$, and

```math
v' = \frac{t^3}{t^4} = \frac{1}{t}, \qquad v = \ln t, \qquad y_2 = t^2\ln t.
```

This matches Example 11.2, which used the substitution and didn't need standard form at all.

### P11.C4

**Second solution.** $y_1 = t$ checks: $0 - t + t = 0$ ✓. Standard form has $p = -\frac{1}{t}$, so $`e^{-\int p\,dt} = e^{\ln t} = t`$ and

```math
v' = \frac{t}{t^2} = \frac{1}{t}, \qquad v = \ln t, \qquad y_2 = t\ln t.
```

**IVP.** $y = c_1t + c_2t\ln t$, $y' = c_1 + c_2(\ln t + 1)$. At $t = 1$: $c_1 = 3$ and $c_1 + c_2 = 1$, so $c_2 = -2$.

```math
y = 3t - 2t\ln t.
```

**Largest value.** $y' = 3 - 2(\ln t + 1) = 1 - 2\ln t$, which is zero at $\ln t = \frac{1}{2}$, so $t = \sqrt e$. For $t < \sqrt e$, $y' > 0$, and for $t > \sqrt e$, $y' < 0$, so this is the largest value:

```math
y(\sqrt e) = 3\sqrt e - 2\sqrt e\cdot\tfrac{1}{2} = 2\sqrt e \approx 3.30.
```

---

## D · Challenge

### P11.D1

With $y = vy_1$:

```math
y' = v'y_1 + vy_1', \qquad y'' = v''y_1 + 2v'y_1' + vy_1''.
```

Substitute into $y'' + py' + qy$ and group by $v''$, $v'$, $v$:

```math
y_1\,v'' + \big(2y_1' + py_1\big)\,v' + \big(y_1'' + py_1' + qy_1\big)\,v.
```

The last bracket is zero because $y_1$ is a solution, which leaves $y_1v'' + (2y_1' + py_1)v' = 0$.

**The formula.** With $w = v'$, divide by $y_1w$ (on an interval where neither is zero):

```math
\frac{w'}{w} = -\frac{2y_1'}{y_1} - p.
```

Integrate: $`\ln\lvert w\rvert = -2\ln\lvert y_1\rvert - \int p\,dt + K`$. Exponentiate and take $e^K = 1$:

```math
w = v' = \frac{e^{-\int p\,dt}}{y_1^2}.
```

### P11.D2

```math
W[y_1, vy_1] = y_1\,(vy_1)' - y_1'\,(vy_1) = y_1\,(v'y_1 + vy_1') - vy_1y_1' = y_1^2\,v'.
```

From reduction of order, $`v' = e^{-\int p\,dt}/y_1^2`$, so $`W = e^{-\int p\,dt}`$, which is never zero. A constant multiple $y_2 = ky_1$ would have $W = 0$ (equivalently, $v$ constant and $v' = 0$). So $y_2$ is never a multiple of $y_1$, and $`\{y_1, y_2\}`$ is always a fundamental set.

### P11.D3

With $y_1 = e^{rt}$ and $y = ve^{rt}$:

```math
y' = (v' + rv)\,e^{rt}, \qquad y'' = (v'' + 2rv' + r^2v)\,e^{rt}.
```

Substitute into $ay'' + by' + cy$ and divide by $e^{rt}$:

```math
a\,v'' + (2ar + b)\,v' + (ar^2 + br + c)\,v.
```

- $ar^2 + br + c = 0$ because $r$ is a root. (This is the "$v$ terms cancel" step, true for any root.)
- $2ar + b = 0$ because $r = -\frac{b}{2a}$. This uses the repeated root.

So $av'' = 0$, and since $a \ne 0$, $v'' = 0$. Then $v = k_1 + k_2t$, and taking $v = t$ gives $y_2 = te^{rt}$. Compare P09.D1, which checked the same fact by substitution; here it comes out of the method.

---

[Back to the problems](../../practice/2-second-order/11-reduction-of-order.md) · [Back to Chapter 11](../../notes/2-second-order/11-reduction-of-order.md)
