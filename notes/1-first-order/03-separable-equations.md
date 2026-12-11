# 03 · Separable Equations

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 01](01-what-is-an-ode.md) (solutions on an interval, Example 1.6) and integration techniques from Calculus II: substitution, partial fractions, polynomial division.
>
> **After this chapter you can:**
> - recognize a separable equation, including ones that need factoring first;
> - solve it, and say why "separate and integrate" is legitimate;
> - leave an answer in implicit form when that's best, or solve for $y$ and pick the right sign;
> - find the largest interval on which a solution exists;
> - recover the constant solutions the method loses;
> - locate and justify the maximum or minimum of a solution.

---

## The idea in one paragraph

Some equations let you **put everything with $y$ on one side and everything with $t$ on the other**. When $`y' = g(t)\,h(y)`$, dividing by $h(y)$ gives $`\frac{1}{h(y)}\,y' = g(t)`$, and both sides can be integrated with respect to $t$. The left side becomes an integral in $y$ thanks to the chain rule. That's the whole method. Most of what can go wrong comes from the surrounding details: dividing by zero (which loses solutions), square roots (which force a choice of sign), and formulas that only make sense on part of the $t$-axis (which limit where the solution lives).

## When to use this chapter

- The right side of $y' = f(t, y)$ **factors** into (a function of $t$) × (a function of $y$). Watch for disguised cases: $y' = e^{t+y} = e^te^y$, $y' = ty + t = t(y + 1)$.
- The equation is autonomous, $y' = f(y)$. Every autonomous equation is separable, with $g(t) = 1$.
- **Not separable:** $y' = t + y$, $y' = \sin(ty)$. Use Chapter 04 (linear equations) or other methods.

---

## 3.1 The method, and why it works

> [!IMPORTANT]
> **Separable equation:** $`\dfrac{dy}{dt} = g(t)\,h(y)`$.
>
> **Method.**
> 1. **Find constant solutions first.** Every root $y = c$ of $h(c) = 0$ gives a solution $y \equiv c$.
> 2. **Separate** (where $h(y) \ne 0$): $`\dfrac{1}{h(y)}\,\dfrac{dy}{dt} = g(t)`$.
> 3. **Integrate both sides with respect to $t$:** $`\displaystyle\int\frac{dy}{h(y)} = \int g(t)\,dt + C`$, with **one** constant.
> 4. **Use the initial condition**, then solve for $y$ if you can.
> 5. **State the interval** where the solution is valid.

**Why step 3 is allowed.** Let $H(y)$ be an antiderivative of $1/h(y)$. By the chain rule,

```math
\frac{d}{dt}H\big(y(t)\big) = H'\big(y(t)\big)\,y'(t) = \frac{1}{h(y)}\,\frac{dy}{dt}.
```

So step 2 says $\frac{d}{dt}H(y(t)) = g(t)$. Integrating both sides in $t$ gives $H(y) = G(t) + C$. The familiar shorthand "multiply both sides by $dt$" is just a way of remembering this.

**Why only one constant.** Integrating both sides gives $H(y) + C_1 = G(t) + C_2$. Moving $C_1$ across leaves a single arbitrary constant $C = C_2 - C_1$.

### Example 3.1: a clean explicit answer

Solve $y' = 3t^2(y + 1)$, $y(0) = 2$.

**Step 1: constant solutions.** $h(y) = y + 1 = 0$ at $y = -1$. So $y \equiv -1$ is a solution (check: $0 = 3t^2\cdot 0$ ✓).

**Step 2: separate** (for $y \ne -1$): $`\dfrac{1}{y+1}\,y' = 3t^2`$.

**Step 3: integrate.** $\ln|y + 1| = t^3 + C$.

**Step 4: solve for $y$.** Exponentiate: $|y + 1| = e^{C}e^{t^3}$, so $y + 1 = Ke^{t^3}$ with $K = \pm e^C \ne 0$. Allowing $K = 0$ brings back the constant solution $y = -1$, so the general solution is

```math
y = -1 + Ke^{t^3}, \qquad K \text{ any real number}.
```

With $y(0) = 2$: $2 = -1 + K$, so $K = 3$ and $y = -1 + 3e^{t^3}$.

**Step 5: interval.** The formula is defined for every $t$, so the solution lives on $(-\infty, \infty)$.

**Check.** $y' = 9t^2e^{t^3}$ and $3t^2(y + 1) = 3t^2\cdot 3e^{t^3}$ ✓.

## 3.2 Implicit solutions, square roots, and intervals

Integrating often gives an equation like $H(y) = G(t) + C$ that's hard or impossible to solve for $y$. That's fine: an **implicit solution** is an acceptable answer unless the problem asks for $y$ explicitly. But two things need care: which branch you're on, and where the solution stops.

### Example 3.2: picking the sign and finding the interval

Solve $y' = \dfrac{1 - t}{y + 2}$, $y(0) = -4$, and find the largest interval on which the solution is defined.

**Separate and integrate.** $`(y + 2)\,y' = 1 - t`$ (no constant solutions here: $\frac{1}{y+2}$ is never zero).

```math
\frac{(y+2)^2}{2} = t - \frac{t^2}{2} + C.
```

**Initial condition.** At $t = 0$, $y = -4$: $\frac{(-2)^2}{2} = 2 = C$. Multiply by 2:

```math
(y + 2)^2 = 4 + 2t - t^2.
```

**Solve for $y$, and pick the sign.** $y + 2 = \pm\sqrt{4 + 2t - t^2}$. At $t = 0$, $y + 2 = -2 < 0$, so take the **minus** sign:

```math
y = -2 - \sqrt{4 + 2t - t^2}.
```

The plus sign would give $y(0) = 0$, which is the wrong initial condition.

**Interval.** Two things can go wrong:
- The square root needs $4 + 2t - t^2 \ge 0$.
- The original equation divides by $y + 2$, so we need $y \ne -2$, which means $4 + 2t - t^2 \ne 0$.

So we need $4 + 2t - t^2 > 0$, i.e. $t^2 - 2t - 4 < 0$. The roots are $t = 1 \pm \sqrt 5$, and the parabola is negative between them:

```math
1 - \sqrt5 < t < 1 + \sqrt5 \qquad (\text{about } -1.24 < t < 3.24).
```

**The picture.** Rewrite $(y + 2)^2 = 4 + 2t - t^2$ by completing the square in $t$: $(t - 1)^2 + (y + 2)^2 = 5$. The implicit solution is a **circle**, and our solution is its lower half.

![The circle (t − 1)² + (y + 2)² = 5 in the ty-plane, centered at (1, −2) with radius √5. The lower arc is drawn solid and labeled "solution: lower arc", and passes through the initial point (0, −4). The upper arc is dashed and labeled "the other branch". The circle meets the dotted line y = −2 (where y′ is undefined) at open circles at t = 1 − √5 and t = 1 + √5, which bound the interval of existence.](../../assets/figures/ch03-implicit-circle.svg)

At the ends of the interval the circle has **vertical** tangents, so the slope $y'$ is infinite there. A circle isn't the graph of a single function; only one arc at a time is.

### Example 3.3: when you can't solve for y, and finding the maximum

Solve $y' = \dfrac{4 - 2t}{3y^2 + 1}$, $y(0) = 1$. Then find the maximum value of the solution and justify that it is a maximum.

**Separate and integrate.** $`(3y^2 + 1)\,y' = 4 - 2t`$, so

```math
y^3 + y = 4t - t^2 + C.
```

At $t = 0$, $y = 1$: $1 + 1 = C$, so $C = 2$. The solution is

```math
y^3 + y = 4t - t^2 + 2 \qquad\text{(implicit form)}.
```

Solving this cubic for $y$ is possible but messy, so leave it implicit.

**Does it define $y$ for every $t$?** The left side $y^3 + y$ is strictly increasing in $y$ (its derivative $3y^2 + 1$ is always positive), and it takes every real value. So for each $t$ there's exactly one $y$. The denominator $3y^2 + 1$ is never 0. The solution exists on $(-\infty, \infty)$.

**The maximum.** Read it straight from the ODE: $y' = \dfrac{4 - 2t}{3y^2 + 1}$, and the denominator is always positive, so

- $y' > 0$ for $t < 2$ (increasing), and
- $y' < 0$ for $t > 2$ (decreasing).

So $y$ has a **global** maximum at $t = 2$: it increases all the way up to $t = 2$ and decreases all the way after. At $t = 2$ the right side is $8 - 4 + 2 = 6$, so the maximum value satisfies

```math
y^3 + y = 6 \quad\Longrightarrow\quad y \approx 1.634.
```

This cubic has exactly one real root (its discriminant is negative), so there's no ambiguity.

> [!TIP]
> "The derivative is zero at $t = 2$" is not enough to call it a maximum. You also need the **sign of $y'$ on each side**, or some other argument that rules out a minimum or a flat spot. Graders look for that sentence.

## 3.3 Losing solutions, and the integrals you'll meet

### Example 3.4: partial fractions and lost equilibria

Solve $y' = y^2 - 4$, $y(0) = 0$.

**Step 1: constant solutions.** $y^2 - 4 = 0$ at $y = 2$ and $y = -2$. Both $y \equiv 2$ and $y \equiv -2$ are solutions. The separation step divides by $y^2 - 4$, so it would **miss** them. Write them down now.

**Step 2: separate.** $`\dfrac{1}{y^2 - 4}\,y' = 1`$.

**Step 3: partial fractions.** $\dfrac{1}{y^2 - 4} = \dfrac{1}{(y-2)(y+2)} = \dfrac{1}{4}\left(\dfrac{1}{y-2} - \dfrac{1}{y+2}\right)$, using cover-up: at $y = 2$, $\frac{1}{4}$; at $y = -2$, $-\frac{1}{4}$. Integrating:

```math
\frac{1}{4}\ln\left|\frac{y - 2}{y + 2}\right| = t + C
\quad\Longrightarrow\quad
\frac{y - 2}{y + 2} = Ke^{4t}.
```

**Step 4: initial condition.** At $t = 0$, $y = 0$: $\frac{-2}{2} = -1 = K$. Solve for $y$:

```math
y - 2 = -e^{4t}(y + 2) \;\Longrightarrow\; y\left(1 + e^{4t}\right) = 2 - 2e^{4t} \;\Longrightarrow\; y = \frac{2\left(1 - e^{4t}\right)}{1 + e^{4t}} = -2\tanh(2t).
```

**Step 5: interval.** The denominator $1 + e^{4t}$ is never 0, so $(-\infty, \infty)$.

![Direction field of y′ = y² − 4 for −2 ≤ t ≤ 2 and −4 ≤ y ≤ 4, with dashed horizontal lines at y = 2 and y = −2 labeled "lost when dividing". The solution y = −2 tanh 2t passes through the origin and falls from near 2 (as t → −∞) to near −2 (as t → ∞). A second solution starting at (0, 1.8) does the same, shifted right. A third, starting at (0, −3), rises toward −2 from below.](../../assets/figures/ch03-equilibria.svg)

The picture shows why the equilibria matter: the solution is trapped between them, approaching $y = 2$ in the far past and $y = -2$ in the far future. It can't cross either line, because they are solutions too.

### Example 3.5: polynomial division first

Find the solutions of $y' = \dfrac{e^{t}(y + 1)}{y^2}$.

**Step 1: constant solutions.** The numerator vanishes at $y = -1$, so $y \equiv -1$ is a solution.

**Step 2: separate.** $`\dfrac{y^2}{y + 1}\,y' = e^{t}`$.

**Step 3: the $y$-integral needs division.** The degree on top (2) isn't less than on the bottom (1). Divide:

```math
\frac{y^2}{y + 1} = y - 1 + \frac{1}{y + 1},
```

(check: $(y - 1)(y + 1) + 1 = y^2 - 1 + 1 = y^2$ ✓). Now integrate:

```math
\frac{y^2}{2} - y + \ln|y + 1| = e^{t} + C.
```

**Answer.** The solutions are the implicit family above, together with the constant solution $y \equiv -1$.

---

## Common mistakes

1. **Dividing by $h(y)$ without checking where $h(y) = 0$.** Those constant solutions are real solutions, and an initial condition can pick one of them (Practice P03.C3).
2. **Adding a constant on both sides,** or forgetting it entirely. Use exactly one constant, and add it immediately after integrating.
3. **Plugging in the initial condition too late.** If you exponentiate or square first, sign information can get lost. It's safest to find $C$ right after integrating.
4. **Choosing the wrong square-root sign.** Look at the sign of the quantity at the initial point.
5. **Dropping absolute values in $\ln|y|$.** They are what make the constant $K = \pm e^C$ allowed to be negative.
6. **Giving a union of intervals,** or forgetting points where the original equation divides by zero. The interval must contain the initial time.
7. **Claiming a max or min from $y' = 0$ alone.** Show the sign change of $y'$.
8. **Treating $y' = t + y$ as separable.** A sum of a $t$-part and a $y$-part doesn't factor.

## Special cases worth knowing

- **Finite-time blow-up.** $y' = 1 + y^2$ gives $y = \tan(t + C)$, which escapes to infinity at finite $t$. Nonlinear equations can do this even when the right side looks harmless (P03.B1, P03.D3).
- **Every autonomous equation is separable,** but the $y$-integral may need partial fractions (Example 3.4) or may not be elementary at all.
- **A substitution can create separability.** $y' = (t + y)^2$ isn't separable, but $v = t + y$ turns it into $v' = 1 + v^2$ (P03.D2).
- **Linear homogeneous equations** $y' + p(t)y = 0$ are separable: $`y = Ce^{-\int p\,dt}`$. That's the starting point of [Chapter 04](04-linear-equations.md).

## Exam strategy

- **List the constant solutions first**, in one line. It's easy credit and protects you from the most common error.
- **Find $C$ right after integrating,** while the equation still contains all the sign information.
- **Leave the answer implicit** unless the question asks for $y(t)$. Otherwise you risk algebra errors for no credit.
- **For "largest interval" questions,** list every restriction (square roots, logs, denominators in the formula *and* in the original ODE), solve each, then take the piece containing the initial time.
- **For max/min questions,** read the sign of $y'$ directly from the ODE. You often don't need the solution at all.

## Summary

- Separable: $y' = g(t)h(y)$. Separate, integrate both sides in $t$ (justified by the chain rule), use one constant.
- Constant solutions $y \equiv c$ with $h(c) = 0$ are lost by dividing. Find them first.
- Implicit answers are fine. When solving for $y$, the initial condition chooses the branch.
- The solution lives on the largest interval containing $t_0$ where the formula and the original equation both make sense.
- Extremes: find where $y' = 0$, then justify with the sign of $y'$ on each side.

## Practice

Problems sorted by difficulty: [practice/1-first-order/03-separable-equations.md](../../practice/1-first-order/03-separable-equations.md)
Full solutions: [solutions/1-first-order/03-separable-equations.md](../../solutions/1-first-order/03-separable-equations.md)

---

[Chapter index](../README.md) · Previous: [02 Direction Fields](02-direction-fields.md) · Next: [04 Linear Equations](04-linear-equations.md)
