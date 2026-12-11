# 10 · The Wronskian and Fundamental Sets of Solutions

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 06](../1-first-order/06-existence-uniqueness.md) (the interval of existence for linear equations) and [Chapter 09](09-constant-coefficients.md) (superposition, and fitting $c_1$, $c_2$ to initial conditions). A 2×2 determinant: $`\det\begin{pmatrix} a & b \\ c & d\end{pmatrix} = ad - bc`$.
>
> **After this chapter you can:**
> - find the interval on which a second-order linear IVP is guaranteed a unique solution;
> - compute the Wronskian of two functions;
> - decide whether two solutions form a fundamental set, and so give the general solution;
> - use Abel's theorem to find the Wronskian without knowing the solutions.

---

## The idea in one paragraph

In Chapter 09 we found two solutions $y_1$, $y_2$ and wrote $y = c_1y_1 + c_2y_2$. But why is that **every** solution, and why do two solutions always suffice? The answer: a solution is pinned down by its value and slope at one time, $y(t_0)$ and $y'(t_0)$. So $c_1y_1 + c_2y_2$ covers every solution exactly when we can match **any** pair of numbers $y(t_0)$, $y'(t_0)$, which is a 2×2 linear system for $c_1$ and $c_2$. That system can be solved for every right side exactly when its determinant is nonzero. That determinant is the **Wronskian**, $W = y_1y_2' - y_1'y_2$.

## When to use this chapter

- A **second-order linear homogeneous** equation $y'' + p(t)y' + q(t)y = 0$, now with coefficients that may depend on $t$.
- You're given (or guess) two solutions and need to know whether $c_1y_1 + c_2y_2$ is the general solution.
- You need the interval where an IVP has a unique solution.
- **Not here:** how to *find* a second solution from a first one ([Chapter 11](11-reduction-of-order.md)), or nonzero right sides (Chapters [12](12-undetermined-coefficients.md)–[13](13-variation-of-parameters.md)).

---

## 10.1 Existence and uniqueness for second-order linear equations

Write the equation in **standard form**, with leading coefficient 1:

```math
y'' + p(t)\,y' + q(t)\,y = g(t).
```

If it starts as $P(t)y'' + Q(t)y' + R(t)y = G(t)$, divide by $P(t)$: $p = Q/P$, $q = R/P$, $g = G/P$.

> [!IMPORTANT]
> **Theorem (existence and uniqueness).** If $p$, $q$ and $g$ are continuous on an open interval $I$ containing $t_0$, then for **any** numbers $y_0$ and $y_0'$ the IVP
> ```math
> y'' + p(t)\,y' + q(t)\,y = g(t), \qquad y(t_0) = y_0, \qquad y'(t_0) = y_0'
> ```
> has exactly one solution, and it exists on all of $I$.

This is the second-order version of the linear theorem from [Chapter 06](../1-first-order/06-existence-uniqueness.md#61-linear-equations-the-interval-comes-for-free). Two differences: you need **two** initial conditions, value and slope, and **three** functions $p$, $q$, $g$ must be continuous. The recipe is the same: find every point where something breaks, then take the largest open interval around $t_0$ that avoids them.

### Example 10.1: finding the interval

Find the largest interval on which the theorem guarantees a unique solution of

```math
(t - 3)\,y'' + (\ln t)\,y' + e^{t}\,y = \frac{1}{t - 5},
```

with initial conditions at (a) $t_0 = 4$ and (b) $t_0 = 1$.

**Standard form.** Divide by $t - 3$:

```math
p(t) = \frac{\ln t}{t - 3}, \qquad q(t) = \frac{e^{t}}{t - 3}, \qquad g(t) = \frac{1}{(t - 5)(t - 3)}.
```

**Trouble spots.**
- $\ln t$ needs $t > 0$.
- Dividing by $t - 3$ breaks at $t = 3$.
- $\frac{1}{t - 5}$ breaks at $t = 5$.
- $e^t$ is fine everywhere.

On the number line, the allowed region $t > 0$ is cut at $3$ and $5$ into $(0, 3)$, $(3, 5)$ and $(5, \infty)$.

**(a)** $t_0 = 4$ lies in $(3, 5)$. **(b)** $t_0 = 1$ lies in $(0, 3)$.

> [!WARNING]
> Check the leading coefficient **before** dividing. Here $t = 3$ is a trouble spot even though nothing in the original equation looks undefined there.

## 10.2 Superposition and the general solution

For the **homogeneous** equation $y'' + p(t)y' + q(t)y = 0$, superposition works exactly as in Chapter 09: if $y_1$ and $y_2$ are solutions, so is $c_1y_1 + c_2y_2$. Substitute and group:

```math
(c_1y_1 + c_2y_2)'' + p\,(c_1y_1 + c_2y_2)' + q\,(c_1y_1 + c_2y_2) = c_1\big(y_1'' + py_1' + qy_1\big) + c_2\big(y_2'' + py_2' + qy_2\big) = 0.
```

Constant coefficients were never needed, only linearity.

**The key question.** Can every solution be written as $c_1y_1 + c_2y_2$? Take any solution $y$ and look at its value and slope at $t_0$. To match them, we need

```math
\begin{aligned}
c_1\,y_1(t_0) + c_2\,y_2(t_0) &= y(t_0), \\
c_1\,y_1'(t_0) + c_2\,y_2'(t_0) &= y'(t_0).
\end{aligned}
```

If this system has a solution $c_1$, $c_2$, then $c_1y_1 + c_2y_2$ and $y$ solve the same IVP, so by uniqueness they're the **same function**. So everything comes down to whether this 2×2 system can always be solved.

## 10.3 The Wronskian

A 2×2 system can be solved for **every** right side exactly when its coefficient matrix has a nonzero determinant. That determinant gets a name:

> [!IMPORTANT]
> The **Wronskian** of $y_1$ and $y_2$ is
> ```math
> W[y_1, y_2](t) = \det\begin{pmatrix} y_1 & y_2 \\ y_1' & y_2' \end{pmatrix} = y_1\,y_2' - y_1'\,y_2.
> ```

Top row: the functions. Bottom row: their derivatives. Then cross-multiply, "down-right minus up-right".

### Example 10.2: three Wronskians

Compute the Wronskian of each pair. (These are the solution pairs from the three cases of Chapter 09.)

**(a) $e^{2t}$ and $e^{-t}$.**

```math
W = e^{2t}\cdot(-e^{-t}) - 2e^{2t}\cdot e^{-t} = -e^{t} - 2e^{t} = -3e^{t}.
```

**(b) $\cos 3t$ and $\sin 3t$.**

```math
W = \cos 3t \cdot 3\cos 3t - (-3\sin 3t)\cdot\sin 3t = 3\cos^2 3t + 3\sin^2 3t = 3.
```

**(c) $e^{2t}$ and $te^{2t}$.** The derivative of $te^{2t}$ is $(1 + 2t)e^{2t}$, so

```math
W = e^{2t}\cdot(1 + 2t)e^{2t} - 2e^{2t}\cdot te^{2t} = (1 + 2t - 2t)\,e^{4t} = e^{4t}.
```

None of these is ever zero. That's no accident: the three solution forms of Chapter 09 were chosen to be independent.

## 10.4 Fundamental sets of solutions

> [!IMPORTANT]
> Let $y_1$, $y_2$ solve $y'' + p(t)y' + q(t)y = 0$ on an interval $I$ where $p$ and $q$ are continuous. If their Wronskian satisfies $W(t_0) \ne 0$ for some $t_0$ in $I$, then $y_1$, $y_2$ form a **fundamental set of solutions**, and **every** solution on $I$ is
> ```math
> y = c_1y_1 + c_2y_2.
> ```
> This is the **general solution**.

You only have to check **one** point. (Section 10.5 explains why: for two solutions, $W$ is either never zero or always zero on $I$.)

### Example 10.3: an equation with variable coefficients

Consider $t^2y'' + ty' - 4y = 0$ for $t > 0$.

**(a)** Check that $y_1 = t^2$ and $y_2 = t^{-2}$ are solutions.

**(b)** Show that they form a fundamental set.

**(c)** Solve the IVP with $y(1) = 3$, $y'(1) = 2$.

**(a)** For $y_1 = t^2$: $y_1' = 2t$, $y_1'' = 2$, so

```math
t^2(2) + t(2t) - 4t^2 = 2t^2 + 2t^2 - 4t^2 = 0. \checkmark
```

For $y_2 = t^{-2}$: $y_2' = -2t^{-3}$, $y_2'' = 6t^{-4}$, so

```math
t^2(6t^{-4}) + t(-2t^{-3}) - 4t^{-2} = 6t^{-2} - 2t^{-2} - 4t^{-2} = 0. \checkmark
```

**(b)** The standard form is $y'' + \frac{1}{t}y' - \frac{4}{t^2}y = 0$, so $p$ and $q$ are continuous on $t > 0$. The Wronskian is

```math
W = t^2\cdot(-2t^{-3}) - 2t\cdot t^{-2} = -\frac{2}{t} - \frac{2}{t} = -\frac{4}{t},
```

which is never zero for $t > 0$. So $`\{t^2, t^{-2}\}`$ is a fundamental set, and the general solution is $y = c_1t^2 + c_2t^{-2}$.

**(c)** With $y' = 2c_1t - 2c_2t^{-3}$, the conditions at $t = 1$ give

```math
c_1 + c_2 = 3, \qquad 2c_1 - 2c_2 = 2.
```

The second says $c_1 - c_2 = 1$. Adding to the first: $2c_1 = 4$, so $c_1 = 2$ and $c_2 = 1$.

```math
y = 2t^2 + t^{-2}.
```

**Check.** $y(1) = 2 + 1 = 3$ ✓, $y'(1) = 4 - 2 = 2$ ✓.

### Example 10.4: when the Wronskian is zero

Both $y_1 = e^{t}$ and $y_2 = 3e^{t}$ solve $y'' - y = 0$. Can $c_1y_1 + c_2y_2$ satisfy $y(0) = 1$, $y'(0) = 0$?

**Wronskian.** $W = e^{t}\cdot 3e^{t} - e^{t}\cdot 3e^{t} = 0$.

**The system.** At $t = 0$:

```math
c_1 + 3c_2 = 1, \qquad c_1 + 3c_2 = 0.
```

The same combination can't equal both 1 and 0, so **no choice works**. The pair misses the actual solution of this IVP, $y = \cosh t$, so it isn't a fundamental set. (The problem is that $3e^t$ is just a multiple of $e^t$, so it adds nothing new.)

### A picture of the Wronskian

Each solution has a **state** at $t_0$: the vector $\big(y(t_0), y'(t_0)\big)$ of its value and slope. These vectors are the columns of the matrix in Section 10.3, and $\lvert W(t_0)\rvert$ is the area of the parallelogram they span.

![Two panels in the plane with value y(0) across and slope y'(0) up. Left panel, independent pair e^{2t} and e^{−t}: the state vectors (1, 2), a solid arrow, and (1, −1), a dashed arrow, point in different directions and span a shaded parallelogram labeled area = |W(0)| = 3. Right panel, dependent pair e^t and 3e^t: the solid arrow (1, 1) lies along the dashed arrow (3, 3), so there is no parallelogram, labeled area = W(0) = 0.](../../assets/figures/ch10-state-vectors.svg)

- **Nonzero area:** the two vectors point in different directions, so combinations $c_1\vec v_1 + c_2\vec v_2$ reach **every** point of the plane, that is, every pair of initial conditions.
- **Zero area:** the vectors lie on one line, and combinations only reach points on that line.

### Linear independence

Two functions are **linearly dependent** on $I$ if one is a constant multiple of the other there (more precisely, $k_1f + k_2g = 0$ on $I$ for some constants $k_1$, $k_2$ that aren't both zero). Otherwise they are **linearly independent**.

> [!NOTE]
> For two **solutions** of $y'' + p(t)y' + q(t)y = 0$ on $I$:
> ```math
> W \ne 0 \text{ somewhere on } I \iff y_1, y_2 \text{ independent} \iff \{y_1, y_2\} \text{ is a fundamental set}.
> ```
> For functions that aren't solutions of one such equation, the link between $W$ and independence can break (P10.D2).

The direction "dependent ⇒ $W = 0$" is quick: if $y_2 = ky_1$, then $W = y_1(ky_1') - y_1'(ky_1) = 0$. The other direction uses uniqueness (P10.D1).

## 10.5 Abel's theorem

There's a formula for $W$ that doesn't need the solutions.

> [!IMPORTANT]
> **Abel's theorem.** If $y_1$, $y_2$ solve $y'' + p(t)y' + q(t)y = 0$ on $I$, then
> ```math
> W[y_1, y_2](t) = C\,e^{-\int p(t)\,dt}
> ```
> for some constant $C$. Since the exponential is never zero, $W$ is either **zero everywhere** on $I$ ($C = 0$) or **never zero** ($C \ne 0$).

**Why it's true.** Differentiate $W = y_1y_2' - y_1'y_2$. The $y_1'y_2'$ terms cancel:

```math
W' = y_1'y_2' + y_1y_2'' - y_1''y_2 - y_1'y_2' = y_1y_2'' - y_1''y_2.
```

Now replace each $y''$ using the equation, $y'' = -py' - qy$:

```math
W' = y_1\big(-py_2' - qy_2\big) - \big(-py_1' - qy_1\big)y_2 = -p\,\big(y_1y_2' - y_1'y_2\big) = -p\,W.
```

So $W$ solves the first-order linear equation $W' = -pW$, whose solution is $`Ce^{-\int p\,dt}`$ (Chapter 03 or 04).

### Example 10.5: checking Example 10.3 with Abel

For $t^2y'' + ty' - 4y = 0$, the standard form has $p(t) = \frac{1}{t}$. Abel gives

```math
W = C\,e^{-\int \frac{1}{t}\,dt} = C\,e^{-\ln t} = \frac{C}{t} \qquad (t > 0).
```

This matches $W = -\frac{4}{t}$ from Example 10.3, with $C = -4$. Abel tells you the **shape** of $W$ for free; the constant $C$ depends on which pair of solutions you pick.

> [!TIP]
> Abel is a quick check on a Wronskian you computed by hand. If your answer doesn't have the form $`Ce^{-\int p\,dt}`$, there's an algebra slip somewhere. And remember to put the equation in standard form **first**: $p$ is the coefficient of $y'$ after dividing by the coefficient of $y''$.

---

## Common mistakes

1. **Forgetting to divide by the leading coefficient** before reading off $p$, $q$, $g$. This misses trouble spots (Example 10.1) and gives the wrong $p$ in Abel's formula.
2. **Getting the sign order wrong in $W$.** It's $y_1y_2' - y_1'y_2$. Swapping $y_1$ and $y_2$ flips the sign, which doesn't change whether $W$ is zero.
3. **Reporting a closed interval or an interval that crosses a trouble spot.** The interval is open and must avoid every bad point.
4. **Checking $W$ at a point outside the interval.** The test needs $t_0$ inside the interval where $p$ and $q$ are continuous.
5. **Concluding "independent" from $W \ne 0$ for functions that aren't checked to be solutions,** or "dependent" from $W = 0$ for such functions (P10.D2).
6. **Missing hidden multiples,** like $e^{t + 2} = e^2e^t$ or $\sin 2t$ vs $\sin t\cos t$. These look different but are dependent (P10.C3).

## Special cases worth knowing

- **Constant coefficients:** $p$ is constant, so Abel gives $W = Ce^{-pt}$. Compare Example 10.2(a): $y'' - y' - 2y = 0$ has $p = -1$ and $W = -3e^{t}$.
- **No $y'$ term ($p = 0$):** $W$ is **constant**, as in Example 10.2(b) for $y'' + 9y = 0$.
- **Equations like $t^2y'' + bty' + cy = 0$** (Euler equations) have solutions of the form $t^r$; they're a good source of variable-coefficient examples (Example 10.3, P10.B2).
- **Initial point on a trouble spot:** if $t_0$ is a point where $p$, $q$ or $g$ fails to be continuous, the theorem says nothing at all.

## Exam strategy

- **For "find the interval":** write the standard form, list every trouble spot (zeros of the leading coefficient, logs of non-positive numbers, square roots of negatives, other denominators), then take the open interval around $t_0$.
- **For "is this a fundamental set":** (1) confirm each function solves the equation, (2) compute $W$, (3) show $W \ne 0$ at one point of the interval. Write all three steps.
- **For "find the Wronskian without solving":** Abel. Divide through first.
- **For IVPs:** solve the 2×2 system for $c_1$, $c_2$, then check $y(t_0)$ and $y'(t_0)$.

## Summary

- Standard form $y'' + p(t)y' + q(t)y = g(t)$. If $p$, $q$, $g$ are continuous on an open interval $I \ni t_0$, the IVP has exactly one solution on all of $I$.
- $W[y_1, y_2] = y_1y_2' - y_1'y_2$, the determinant of the system that matches initial conditions.
- Two solutions with $W(t_0) \ne 0$ form a **fundamental set**: every solution is $c_1y_1 + c_2y_2$.
- **Abel:** $`W = Ce^{-\int p\,dt}`$, so for two solutions $W$ is never zero or always zero.

## Practice

Problems sorted by difficulty: [practice/2-second-order/10-wronskian.md](../../practice/2-second-order/10-wronskian.md)
Full solutions: [solutions/2-second-order/10-wronskian.md](../../solutions/2-second-order/10-wronskian.md)

---

[Chapter index](../README.md) · Previous: [09 Homogeneous Equations with Constant Coefficients](09-constant-coefficients.md) · Next: [11 Reduction of Order](11-reduction-of-order.md)
