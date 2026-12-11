# 13 · Variation of Parameters

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 10](10-wronskian.md) (the Wronskian and standard form), [Chapter 11](11-reduction-of-order.md) (the "multiply by an unknown function" idea) and [Chapter 12](12-undetermined-coefficients.md) (the structure $y = y_c + Y$). Integration techniques: substitution and integration by parts.
>
> **After this chapter you can:**
> - derive the variation of parameters formulas from a 2×2 linear system;
> - find a particular solution for **any** continuous right side, once $y_1$ and $y_2$ are known;
> - handle equations with variable coefficients by putting them in standard form first;
> - decide between undetermined coefficients and variation of parameters.

---

## The idea in one paragraph

The homogeneous solution $c_1y_1 + c_2y_2$ has two constant **parameters**. To find a particular solution of $y'' + p(t)y' + q(t)y = g(t)$, let them **vary**: try $`Y = u_1(t)\,y_1 + u_2(t)\,y_2`$ with unknown functions $u_1$ and $u_2$. Two unknown functions need two equations. The equation itself gives one; we get to choose the other, and we choose it to keep the derivatives simple. The result is a 2×2 linear system for $u_1'$ and $u_2'$ whose determinant is the Wronskian, so it can always be solved. Integrating gives $u_1$ and $u_2$. Unlike undetermined coefficients, this works for any $g$, and even for variable coefficients, as long as you know $y_1$ and $y_2$.

## When to use this chapter

- $g(t)$ is **not** in the table of Chapter 12: $\tan t$, $\sec t$, $\csc t$, $\frac{1}{t}$, $\ln t$, $\frac{1}{1 + e^t}$, and so on.
- The equation has **variable coefficients** and you know a fundamental set $y_1$, $y_2$ (from Chapters 10–11, or given).
- You want a formula for $Y$ in terms of an integral of $g$.
- **Not here:** when $g$ is a polynomial, exponential, sine or cosine, and the coefficients are constant, undetermined coefficients is usually faster (Example 13.1 compares the two).

---

## 13.1 Deriving the formulas

Start with the equation in **standard form** and a fundamental set $y_1$, $y_2$ of the homogeneous equation:

```math
y'' + p(t)\,y' + q(t)\,y = g(t).
```

**Guess.** $Y = u_1y_1 + u_2y_2$. Then

```math
Y' = (u_1y_1' + u_2y_2') + (u_1'y_1 + u_2'y_2).
```

**Our choice.** Require the second group to vanish:

```math
u_1'y_1 + u_2'y_2 = 0. \qquad (1)
```

This keeps $Y' = u_1y_1' + u_2y_2'$ free of $u'$ terms, so $Y''$ won't contain $u_1''$ or $u_2''$:

```math
Y'' = u_1y_1'' + u_2y_2'' + u_1'y_1' + u_2'y_2'.
```

**Substitute** into $Y'' + pY' + qY$ and group by $u_1$ and $u_2$:

```math
u_1\underbrace{\big(y_1'' + py_1' + qy_1\big)}_{0} + u_2\underbrace{\big(y_2'' + py_2' + qy_2\big)}_{0} + u_1'y_1' + u_2'y_2' = g.
```

The brackets vanish because $y_1$ and $y_2$ are solutions. What's left is the second equation:

```math
u_1'y_1' + u_2'y_2' = g. \qquad (2)
```

**Solve** (1) and (2) for $u_1'$ and $u_2'$:

```math
\begin{pmatrix} y_1 & y_2 \\ y_1' & y_2' \end{pmatrix}\begin{pmatrix} u_1' \\ u_2' \end{pmatrix} = \begin{pmatrix} 0 \\ g \end{pmatrix}.
```

The determinant is the Wronskian $W = y_1y_2' - y_1'y_2$, which is never zero for a fundamental set. By Cramer's rule:

> [!IMPORTANT]
> For $y'' + p(t)y' + q(t)y = g(t)$ **in standard form**, with fundamental set $y_1$, $y_2$ and $W = W[y_1, y_2]$:
> ```math
> u_1' = -\frac{y_2\,g}{W}, \qquad u_2' = \frac{y_1\,g}{W}, \qquad Y = u_1y_1 + u_2y_2.
> ```
> Equivalently,
> ```math
> Y = -y_1\int \frac{y_2\,g}{W}\,dt + y_2\int \frac{y_1\,g}{W}\,dt.
> ```

**Memory aid.** Each $u_i'$ uses the **other** solution in its numerator, and the minus sign goes with $u_1'$.

**Constants of integration.** Any constant added to $u_1$ or $u_2$ just adds a multiple of $y_1$ or $y_2$ to $Y$, which is already part of $y_c$. So drop them, and also drop any terms of $Y$ that are multiples of $y_1$ or $y_2$.

> [!WARNING]
> $g$ is the right side **after dividing by the coefficient of $y''$**. For $2y'' + \ldots = e^t$, use $g = \frac{e^t}{2}$. This is the most common error with this method.

## 13.2 Comparing the two methods

### Example 13.1: one problem, two methods

Find a particular solution of $y'' - y = 2e^{t}$.

**Fundamental set.** $r^2 - 1 = 0$ gives $y_1 = e^{t}$, $y_2 = e^{-t}$, and

```math
W = e^{t}(-e^{-t}) - e^{t}e^{-t} = -2.
```

**Variation of parameters.**

```math
u_1' = -\frac{e^{-t}\cdot 2e^{t}}{-2} = 1, \qquad u_2' = \frac{e^{t}\cdot 2e^{t}}{-2} = -e^{2t}.
```

So $u_1 = t$ and $u_2 = -\frac{1}{2}e^{2t}$, and

```math
Y = t\,e^{t} - \frac{1}{2}e^{2t}e^{-t} = te^{t} - \frac{1}{2}e^{t}.
```

The term $-\frac12e^{t}$ is a multiple of $y_1$, so drop it: $Y = te^{t}$.

**Undetermined coefficients.** The test number $1$ is a simple root, so $Y = Ate^{t}$. By the shortcut of P12.D2, $A = \frac{2}{P'(1)} = \frac{2}{2} = 1$. Same answer, in one line.

**Verdict.** When both methods apply, undetermined coefficients is usually faster. Variation of parameters needs no guessing and no modification rule, but it needs two integrals.

## 13.3 Right sides that force variation of parameters

### Example 13.2: a secant

Solve $y'' + 9y = 9\sec 3t$ on $-\frac{\pi}{6} < t < \frac{\pi}{6}$, with $y(0) = 0$, $y'(0) = 0$.

Undetermined coefficients can't work: the derivatives of $\sec 3t$ produce $\sec 3t\tan 3t$, $\sec^3 3t$, and so on, never closing up into a finite family.

**Fundamental set.** $y_1 = \cos 3t$, $y_2 = \sin 3t$, and $W = 3$ (Example 10.2).

**Formulas.** With $g = 9\sec 3t = \frac{9}{\cos 3t}$:

```math
u_1' = -\frac{\sin 3t\cdot 9\sec 3t}{3} = -3\tan 3t, \qquad u_2' = \frac{\cos 3t\cdot 9\sec 3t}{3} = 3.
```

**Integrate.** $`\int \tan 3t\,dt = -\frac{1}{3}\ln\lvert\cos 3t\rvert`$, so $u_1 = \ln\lvert\cos 3t\rvert = \ln(\cos 3t)$, since $\cos 3t > 0$ on this interval. And $u_2 = 3t$.

```math
Y = \cos 3t\,\ln(\cos 3t) + 3t\sin 3t.
```

**Initial conditions.** $Y(0) = 1\cdot\ln 1 + 0 = 0$. Differentiating,

```math
Y' = -3\sin 3t\,\ln(\cos 3t) - 3\sin 3t + 3\sin 3t + 9t\cos 3t = -3\sin 3t\,\ln(\cos 3t) + 9t\cos 3t,
```

so $Y'(0) = 0$. So $Y$ itself already satisfies the initial conditions: $c_1 = c_2 = 0$ and $y = Y$.

![The forcing and the solution of Example 13.2 on −π/6 < t < π/6, with dotted vertical lines at t = ±π/6. The dashed curve g/9 = sec 3t is 1 at t = 0 and shoots up toward infinity at both edges. The solid solution y is 0 at t = 0 and rises symmetrically to about 1.57 = π/2 at both edges, staying bounded.](../../assets/figures/ch13-secant.svg)

The forcing blows up at the ends of the interval, but the solution stays bounded: near the edges, $\cos 3t\ln(\cos 3t) \to 0$ and $3t\sin 3t \to \frac{\pi}{2}$.

### Example 13.3: a repeated root

Find a particular solution of $y'' + 4y' + 4y = \frac{e^{-2t}}{t^2}$ for $t > 0$.

**Fundamental set.** $(r + 2)^2 = 0$: $y_1 = e^{-2t}$, $y_2 = te^{-2t}$, and $W = e^{-4t}$ (as in Example 10.2(c), with $-2$ in place of $2$).

**Formulas.**

```math
u_1' = -\frac{te^{-2t}\cdot e^{-2t}t^{-2}}{e^{-4t}} = -\frac{1}{t}, \qquad u_2' = \frac{e^{-2t}\cdot e^{-2t}t^{-2}}{e^{-4t}} = \frac{1}{t^2}.
```

**Integrate.** $u_1 = -\ln t$ and $u_2 = -\frac{1}{t}$. Then

```math
Y = -\ln t\cdot e^{-2t} - \frac{1}{t}\cdot te^{-2t} = -e^{-2t}\ln t - e^{-2t}.
```

Drop $-e^{-2t}$ (a multiple of $y_1$):

```math
Y = -e^{-2t}\ln t.
```

> [!TIP]
> When $g$ contains the same exponential as $y_1$ and $y_2$, the exponentials cancel in $u_1'$ and $u_2'$. Look for that cancellation before integrating.

## 13.4 Variable coefficients

### Example 13.4: an Euler equation

Find a particular solution of $t^2y'' - 3ty' + 4y = t^2$ for $t > 0$, using the fundamental set $y_1 = t^2$, $y_2 = t^2\ln t$ from Example 11.2.

**Standard form.** Divide by $t^2$:

```math
y'' - \frac{3}{t}y' + \frac{4}{t^2}y = 1, \qquad\text{so } g = 1.
```

**Wronskian.** $W = t^3$ (Example 11.2).

**Formulas.**

```math
u_1' = -\frac{t^2\ln t\cdot 1}{t^3} = -\frac{\ln t}{t}, \qquad u_2' = \frac{t^2\cdot 1}{t^3} = \frac{1}{t}.
```

**Integrate.** With $w = \ln t$, $dw = \frac{dt}{t}$: $u_1 = -\frac{(\ln t)^2}{2}$. And $u_2 = \ln t$.

```math
Y = -\frac{(\ln t)^2}{2}\,t^2 + \ln t\cdot t^2\ln t = \frac{1}{2}\,t^2(\ln t)^2.
```

Undetermined coefficients would have no chance here: the coefficients aren't constant, and the answer is not in any guess table.

## 13.5 A definite-integral version

Using definite integrals from a starting point $t_0$ gives a single formula:

```math
Y(t) = \int_{t_0}^{t} \frac{y_1(s)\,y_2(t) - y_1(t)\,y_2(s)}{W(s)}\,g(s)\,ds.
```

This $Y$ automatically satisfies $Y(t_0) = 0$ and $Y'(t_0) = 0$ (P13.D2). For $y'' - y = g$ with $t_0 = 0$, the fraction simplifies to $\sinh(t - s)$, so $`Y = \int_0^t \sinh(t - s)\,g(s)\,ds`$ (P13.C4). That's a **convolution**, the same structure as in [Chapter 19](../3-laplace/19-convolution.md), and it works even when $\int g$ has no formula.

---

## Common mistakes

1. **Not dividing by the leading coefficient** to get $g$ (P13.C3). The derivation assumed $y''$ has coefficient 1.
2. **Swapping $y_1$ and $y_2$ in the numerators,** or losing the minus sign. $u_1'$ has $-y_2g$; $u_2'$ has $+y_1g$.
3. **Forgetting to multiply back:** the answer is $Y = u_1y_1 + u_2y_2$, not $u_1 + u_2$.
4. **Using a pair that isn't a fundamental set.** If $W = 0$, the formulas divide by zero.
5. **Keeping terms that belong to $y_c$.** They're harmless but make the answer look different from the key. Drop multiples of $y_1$ and $y_2$.
6. **Absolute values in logarithms:** $`\int \tan 3t\,dt = -\frac13\ln\lvert\cos 3t\rvert`$. Drop the bars only where you know the sign, as in Example 13.2.

## Special cases worth knowing

- **$y'' + \omega^2y = g$:** $W = \omega$, and the definite-integral version is $`Y = \frac{1}{\omega}\int_0^t \sin\omega(t - s)\,g(s)\,ds`$ (P13.D3).
- **$y'' = g$:** with $y_1 = 1$, $y_2 = t$, the formulas give $`Y = \int_0^t (t - s)g(s)\,ds`$, which is integrating $g$ twice (P13.A3).
- **Repeated roots with $g = e^{rt}h(t)$:** the exponentials cancel, leaving $u_1' = -th$ and $u_2' = h$ (Example 13.3, P13.B3, P13.B5).
- **Integrals with no elementary formula** (like $g = e^{t^2}$): leave $Y$ as a definite integral. That's still a correct answer.

## Exam strategy

- **Step 1: standard form.** Circle $g$.
- **Step 2: $y_1$, $y_2$ and $W$.** Compute $W$ once, carefully, and simplify it.
- **Step 3: write $u_1'$ and $u_2'$** and simplify **before** integrating; often things cancel.
- **Step 4: integrate,** dropping constants. Then $Y = u_1y_1 + u_2y_2$; simplify and drop multiples of $y_1$, $y_2$.
- **Choosing the method:** constant coefficients **and** $g$ in the Chapter 12 table → undetermined coefficients. Otherwise → variation of parameters.

## Summary

- Try $Y = u_1y_1 + u_2y_2$ with the extra condition $u_1'y_1 + u_2'y_2 = 0$.
- This leads to $u_1'y_1' + u_2'y_2' = g$, and Cramer's rule gives $u_1' = -\frac{y_2g}{W}$ and $u_2' = \frac{y_1g}{W}$.
- $g$ comes from **standard form**. Drop integration constants and any multiples of $y_1$, $y_2$.
- Works for any continuous $g$ and for variable coefficients, as long as you know a fundamental set.

## Practice

Problems sorted by difficulty: [practice/2-second-order/13-variation-of-parameters.md](../../practice/2-second-order/13-variation-of-parameters.md)
Full solutions: [solutions/2-second-order/13-variation-of-parameters.md](../../solutions/2-second-order/13-variation-of-parameters.md)

---

[Chapter index](../README.md) · Previous: [12 Undetermined Coefficients](12-undetermined-coefficients.md) · Next: [14 Spring–Mass Systems](14-spring-mass.md)
