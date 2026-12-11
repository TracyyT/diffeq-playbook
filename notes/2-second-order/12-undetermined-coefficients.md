# 12 · Undetermined Coefficients

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 09](09-constant-coefficients.md) (the characteristic equation and the homogeneous solution) and [Chapter 10](10-wronskian.md) (fundamental sets). Solving small linear systems by matching coefficients.
>
> **After this chapter you can:**
> - explain why the general solution of $ay'' + by' + cy = g(t)$ is $y = y_c + Y$;
> - write the correct form of a particular solution $Y$ for polynomials, exponentials, sines and cosines, and their products;
> - apply the **modification rule** when part of the guess already solves the homogeneous equation;
> - split $g$ into pieces and solve nonhomogeneous IVPs.

---

## The idea in one paragraph

To solve $ay'' + by' + cy = g(t)$ we need **one** solution $Y$ of the full equation, called a **particular solution**. All others come from adding solutions of the homogeneous equation. For many right sides, the derivatives of $g$ look like $g$ itself: derivatives of polynomials are polynomials, of $e^{\alpha t}$ are multiples of $e^{\alpha t}$, and of $\cos\beta t$ and $\sin\beta t$ are combinations of the same two. So we **guess** that $Y$ has the same shape as $g$, with unknown coefficients, substitute, and match coefficients. The only catch: if the guess already solves the homogeneous equation, substituting gives zero and the guess can't work. Then multiply it by $t$ (or $t^2$).

## When to use this chapter

- **Constant** coefficients $a$, $b$, $c$, **and** a right side $g(t)$ built from polynomials, exponentials $e^{\alpha t}$, $\cos\beta t$, $\sin\beta t$, and sums and products of these.
- **Not here:** $g(t)$ like $\tan t$, $\sec t$, $\frac{1}{t}$, $\ln t$ (their derivatives keep producing new kinds of functions), or variable coefficients. For those, use variation of parameters ([Chapter 13](13-variation-of-parameters.md)).

---

## 12.1 The structure of the general solution

Write $L[y] = ay'' + by' + cy$. If $Y_1$ and $Y_2$ both solve $L[y] = g$, their difference solves the homogeneous equation:

```math
L[Y_1 - Y_2] = L[Y_1] - L[Y_2] = g - g = 0.
```

So any solution differs from one particular solution $Y$ by a solution of the homogeneous equation, which is $c_1y_1 + c_2y_2$ (Chapter 10).

> [!IMPORTANT]
> The general solution of $ay'' + by' + cy = g(t)$ is
> ```math
> y = \underbrace{c_1y_1 + c_2y_2}_{y_c\text{, the homogeneous (complementary) solution}} + \underbrace{Y}_{\text{any one particular solution}}.
> ```
> **Order of work:** (1) find $y_c$ from the characteristic equation, (2) find $Y$, (3) **only then** use the initial conditions, on the full $y = y_c + Y$.

## 12.2 The basic guesses

### Example 12.1: a polynomial right side

Find a particular solution of $y'' - y' - 2y = 4t^2$.

**Guess.** $g$ is a degree-2 polynomial, so try the **full** degree-2 polynomial $Y = At^2 + Bt + C$. Then $Y' = 2At + B$ and $Y'' = 2A$.

**Substitute.**

```math
2A - (2At + B) - 2(At^2 + Bt + C) = -2A\,t^2 + (-2A - 2B)\,t + (2A - B - 2C).
```

**Match coefficients** with $4t^2 + 0t + 0$:

```math
\begin{aligned}
t^2:&\quad -2A = 4 &&\Rightarrow A = -2, \\
t:&\quad -2A - 2B = 0 &&\Rightarrow B = 2, \\
1:&\quad 2A - B - 2C = 0 &&\Rightarrow -4 - 2 - 2C = 0 \Rightarrow C = -3.
\end{aligned}
```

```math
Y = -2t^2 + 2t - 3.
```

> [!WARNING]
> Even though $g = 4t^2$ has no $t$ or constant term, the guess needs **all** of them: $Y'$ and $Y$ produce lower powers that must be cancelled.

### Example 12.2: an exponential, and a full IVP

Solve $y'' + 2y' - 3y = 5e^{2t}$, $y(0) = 0$, $y'(0) = 0$.

**Homogeneous solution.** $r^2 + 2r - 3 = (r + 3)(r - 1)$, so $y_c = c_1e^{t} + c_2e^{-3t}$.

**Particular solution.** Try $Y = Ae^{2t}$: $Y' = 2Ae^{2t}$, $Y'' = 4Ae^{2t}$, and

```math
4Ae^{2t} + 4Ae^{2t} - 3Ae^{2t} = 5Ae^{2t} = 5e^{2t} \;\Rightarrow\; A = 1.
```

**General solution.** $y = c_1e^{t} + c_2e^{-3t} + e^{2t}$, so $y' = c_1e^{t} - 3c_2e^{-3t} + 2e^{2t}$.

**Initial conditions.**

```math
c_1 + c_2 + 1 = 0, \qquad c_1 - 3c_2 + 2 = 0.
```

Subtracting: $4c_2 - 1 = 0$, so $c_2 = \frac{1}{4}$ and $c_1 = -\frac{5}{4}$.

```math
y = -\frac{5}{4}e^{t} + \frac{1}{4}e^{-3t} + e^{2t}.
```

> [!TIP]
> **A shortcut for exponentials.** If $P(r) = ar^2 + br + c$ is the characteristic polynomial, then $`L[e^{\alpha t}] = P(\alpha)\,e^{\alpha t}`$. So when $P(\alpha) \ne 0$, $L[y] = ke^{\alpha t}$ has $Y = \frac{k}{P(\alpha)}e^{\alpha t}$. Here $P(2) = 4 + 4 - 3 = 5$, so $A = \frac{5}{5} = 1$.

### Example 12.3: a sine needs a cosine too

Find a particular solution of $y'' + 3y' + 2y = 10\sin t$.

**Guess.** $Y = A\cos t + B\sin t$. The derivative of $\sin t$ is $\cos t$, so a guess with only $\sin t$ can't work here (the $3y'$ term produces cosines with nothing to cancel them).

$Y' = -A\sin t + B\cos t$ and $Y'' = -A\cos t - B\sin t$. Substitute and collect:

```math
\begin{aligned}
\cos t:&\quad -A + 3B + 2A = A + 3B, \\
\sin t:&\quad -B - 3A + 2B = B - 3A.
\end{aligned}
```

**Match** with $0\cos t + 10\sin t$: $A + 3B = 0$ and $B - 3A = 10$. From the first, $A = -3B$; then $B + 9B = 10$, so $B = 1$ and $A = -3$.

```math
Y = -3\cos t + \sin t.
```

### Example 12.4: a product

Find a particular solution of $y'' - 4y = te^{t}$.

**Guess.** (degree-1 polynomial) × $e^{t}$: $Y = (At + B)e^{t}$. By the product rule,

```math
Y' = (At + A + B)\,e^{t}, \qquad Y'' = (At + 2A + B)\,e^{t}.
```

**Substitute** and divide by $e^{t}$:

```math
(At + 2A + B) - 4(At + B) = -3A\,t + (2A - 3B).
```

**Match** with $t + 0$: $-3A = 1$, so $A = -\frac{1}{3}$, and $2A - 3B = 0$, so $B = \frac{2A}{3} = -\frac{2}{9}$.

```math
Y = \left(-\frac{t}{3} - \frac{2}{9}\right)e^{t}.
```

### The guess table

Here $P_n(t)$ is a given polynomial of degree $n$, and capital letters are unknown coefficients.

| $g(t)$ contains | Basic guess for $Y$ |
|---|---|
| $P_n(t)$ | $A_nt^n + \cdots + A_1t + A_0$ |
| $e^{\alpha t}$ | $Ae^{\alpha t}$ |
| $`P_n(t)\,e^{\alpha t}`$ | $`(A_nt^n + \cdots + A_0)\,e^{\alpha t}`$ |
| $\cos\beta t$ or $\sin\beta t$ | $A\cos\beta t + B\sin\beta t$ |
| $e^{\alpha t}\cos\beta t$ or $e^{\alpha t}\sin\beta t$ | $e^{\alpha t}(A\cos\beta t + B\sin\beta t)$ |
| $`P_n(t)\,e^{\alpha t}\cos\beta t`$ or $\ldots\sin\beta t$ | $e^{\alpha t}\big[(\text{degree-}n\text{ poly})\cos\beta t + (\text{another degree-}n\text{ poly})\sin\beta t\big]$ |

Each row has a **test number**: $\alpha + i\beta$ (with $\alpha = 0$ if there's no exponential and $\beta = 0$ if there's no trig). For example, $t^2$ has test number $0$, $e^{-3t}$ has $-3$, and $e^{2t}\sin 5t$ has $2 + 5i$.

## 12.3 The modification rule

### Example 12.5: when the basic guess fails

Find a particular solution of $y'' - y' - 6y = 5e^{3t}$.

**Basic guess.** $Y = Ae^{3t}$ gives $`P(3)\,Ae^{3t}`$ with $P(3) = 9 - 3 - 6 = 0$. So $0 = 5e^{3t}$: **impossible**. The reason: $r = 3$ is a root of $r^2 - r - 6 = (r - 3)(r + 2)$, so $e^{3t}$ already solves the homogeneous equation, and $L$ sends it to zero.

**Modified guess.** Multiply by $t$: $Y = Ate^{3t}$. Then

```math
Y' = A(1 + 3t)\,e^{3t}, \qquad Y'' = A(6 + 9t)\,e^{3t},
```

and

```math
Y'' - Y' - 6Y = A\big[(6 + 9t) - (1 + 3t) - 6t\big]e^{3t} = 5A\,e^{3t}.
```

The $t$ terms cancel, as they must. So $5A = 5$, $A = 1$, and

```math
Y = te^{3t}.
```

> [!IMPORTANT]
> **Modification rule.** Find the test number $\alpha + i\beta$ of each piece of $g$, and compare it with the roots of the characteristic equation:
> - not a root: use the basic guess from the table;
> - a **simple** root: multiply the whole basic guess by $t$;
> - a **double** root: multiply the whole basic guess by $t^2$.
>
> Equivalently: multiply by the smallest power $t^s$ such that **no term** of the guess solves the homogeneous equation.

### Example 12.6: a double root

Find a particular solution of $y'' - 6y' + 9y = 2e^{3t}$.

$r^2 - 6r + 9 = (r - 3)^2$, so $3$ is a **double** root: both $e^{3t}$ and $te^{3t}$ solve the homogeneous equation. The guess is $Y = At^2e^{3t}$.

With $Y = At^2e^{3t}$:

```math
Y' = A(2t + 3t^2)\,e^{3t}, \qquad Y'' = A(2 + 12t + 9t^2)\,e^{3t}.
```

Substitute and divide by $Ae^{3t}$:

```math
(2 + 12t + 9t^2) - 6(2t + 3t^2) + 9t^2 = 2 + (12 - 12)\,t + (9 - 18 + 9)\,t^2 = 2.
```

So $2A = 2$, $A = 1$, and $Y = t^2e^{3t}$.

### Example 12.7: resonance

Find a particular solution of $y'' + 9y = 6\cos 3t$.

The roots are $\pm 3i$, and the test number of $\cos 3t$ is $0 + 3i$: a simple root. The basic guess $A\cos 3t + B\sin 3t$ solves the homogeneous equation, so multiply by $t$:

```math
Y = t\,(A\cos 3t + B\sin 3t).
```

Differentiate twice:

```math
\begin{aligned}
Y' &= (A\cos 3t + B\sin 3t) + t\,(-3A\sin 3t + 3B\cos 3t), \\
Y'' &= 2(-3A\sin 3t + 3B\cos 3t) + t\,(-9A\cos 3t - 9B\sin 3t).
\end{aligned}
```

In $Y'' + 9Y$ the terms with a factor $t$ cancel, leaving

```math
Y'' + 9Y = -6A\sin 3t + 6B\cos 3t.
```

Match with $6\cos 3t$: $B = 1$, $A = 0$.

```math
Y = t\sin 3t.
```

This solution **grows without bound**, even though the forcing stays between $-6$ and $6$: the forcing pushes at exactly the natural frequency of the system. This is **resonance**, studied further in [Chapter 14](14-spring-mass.md#144-forced-vibrations).

![Two solutions of y'' + 9y = 6 cos(ωt) starting from rest, for 0 ≤ t ≤ 10. The solid curve (ω = 3, resonance) is y = t sin 3t: it oscillates between dotted lines y = t and y = −t, reaching about ±9 to 10 by t = 10. The dashed curve (ω = 2) stays bounded, oscillating between about −2 and 2.4 throughout.](../../assets/figures/ch12-resonance.svg)

## 12.4 Splitting the right side

Because $L$ is linear, if $L[Y_1] = g_1$ and $L[Y_2] = g_2$, then $L[Y_1 + Y_2] = g_1 + g_2$. So split $g$ into pieces with **different test numbers**, find a particular solution for each (each with its own modification check), and add.

### Example 12.8: two pieces, both modified

Find a particular solution of $y'' - 2y' = 4 + e^{2t}$.

**Roots.** $r^2 - 2r = r(r - 2)$, so $r = 0$ and $r = 2$.

**Piece 1, $g_1 = 4$.** Test number $0$, a root. The basic guess $A$ (a constant) solves the homogeneous equation, so use $Y_1 = At$:

```math
Y_1'' - 2Y_1' = 0 - 2A = 4 \;\Rightarrow\; A = -2.
```

**Piece 2, $g_2 = e^{2t}$.** Test number $2$, a root. Use $Y_2 = Bte^{2t}$, with $Y_2' = B(1 + 2t)e^{2t}$ and $Y_2'' = B(4 + 4t)e^{2t}$:

```math
Y_2'' - 2Y_2' = B\big[(4 + 4t) - (2 + 4t)\big]e^{2t} = 2B\,e^{2t} = e^{2t} \;\Rightarrow\; B = \frac{1}{2}.
```

**Add.**

```math
Y = -2t + \frac{1}{2}te^{2t}.
```

### Example 12.9: writing the guess only

For $y'' + 4y' + 13y = g(t)$, write the **form** of $Y$ (don't solve for the coefficients) when $g$ is each of the following.

**Roots first.** $r = \frac{-4 \pm\sqrt{16 - 52}}{2} = -2 \pm 3i$.

| $g(t)$ | Test number | Root? | Form of $Y$ |
|---|---|---|---|
| $t^3$ | $0$ | no | $At^3 + Bt^2 + Ct + D$ |
| $e^{-2t}$ | $-2$ | no | $Ae^{-2t}$ |
| $e^{-2t}\cos 3t$ | $-2 + 3i$ | yes, simple | $te^{-2t}(A\cos 3t + B\sin 3t)$ |
| $t\sin 3t$ | $3i$ | no | $(At + B)\cos 3t + (Ct + D)\sin 3t$ |

The second row is a common trap: $-2$ is the **real part** of the roots, but it is not itself a root, so $e^{-2t}$ needs no modification. Only the full complex number $-2 + 3i$ matches.

---

## Common mistakes

1. **Using the initial conditions on $y_c$ alone,** before adding $Y$. The constants must be found from the full $y = y_c + Y$.
2. **Leaving out terms of the polynomial**, like guessing $At^2$ for $g = t^2$. Use the full polynomial of that degree.
3. **Guessing only $\sin$ (or only $\cos$).** Use both, unless you've checked that one coefficient comes out zero.
4. **Skipping the modification check.** Always find the roots **first**, then compare each test number with them.
5. **Modifying when it isn't needed,** for example because the real part matches (Example 12.9, row 2) or because $g$ "looks like" $y_c$ without actually being a solution.
6. **Multiplying only part of the guess by $t$.** For $e^{-2t}(A\cos 3t + B\sin 3t)$ both terms get the $t$; for a polynomial times $e^{\alpha t}$ the whole polynomial gets it.
7. **Combining pieces with different test numbers into one guess** and then forgetting to check each piece separately.

## Special cases worth knowing

- **Constant forcing $g = k$** with $c \ne 0$: $Y = \frac{k}{c}$. If $c = 0$ (so $0$ is a root), use $Y = At$ (Example 12.8).
- **Exponential shortcut:** $`Y = \frac{k\,e^{\alpha t}}{P(\alpha)}`$ if $P(\alpha) \ne 0$; $`Y = \frac{k\,te^{\alpha t}}{P'(\alpha)}`$ for a simple root; $`Y = \frac{k\,t^2e^{\alpha t}}{2a}`$ for a double root (P12.D2).
- **Undamped resonance:** $y'' + \omega^2y = F\cos\omega t$ has $`Y = \frac{F}{2\omega}\,t\sin\omega t`$ (Example 12.7, P12.B2).
- **No $y'$ term** and $g = \sin\beta t$ (not resonant): a sine-only guess happens to work, since $y''$ of a sine is a sine. With a $y'$ term it doesn't (Example 12.3).

## Exam strategy

- **Line 1: the characteristic equation and its roots.** Line 2: $y_c$. Only then guess.
- **For each piece of $g$:** write its test number, compare with the roots, and write the guess with the right power of $t$. For "write the form only" questions, a small table like Example 12.9 is fast and clear.
- **Substitute carefully** and match coefficients of each distinct function ($t^k$, $e^{\alpha t}$, $\cos$, $\sin$, ...).
- **Check $Y$** by substituting back if time allows; it's quicker than redoing the IVP.
- **IVP last,** on $y = y_c + Y$.

## Summary

- General solution: $y = c_1y_1 + c_2y_2 + Y$, with $Y$ any one particular solution.
- Guess $Y$ with the same shape as $g$: full polynomials, both $\cos$ and $\sin$, and products as in the table.
- **Modification rule:** if the test number $\alpha + i\beta$ is a root of multiplicity $s$, multiply the guess by $t^s$.
- Split $g$ into pieces, solve each, add. Apply initial conditions last.

## Practice

Problems sorted by difficulty: [practice/2-second-order/12-undetermined-coefficients.md](../../practice/2-second-order/12-undetermined-coefficients.md)
Full solutions: [solutions/2-second-order/12-undetermined-coefficients.md](../../solutions/2-second-order/12-undetermined-coefficients.md)

---

[Chapter index](../README.md) · Previous: [11 Reduction of Order](11-reduction-of-order.md) · Next: [13 Variation of Parameters](13-variation-of-parameters.md)
