# 08 · Exact Equations

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 03](03-separable-equations.md) (implicit solutions and intervals). From Calculus III: partial derivatives and the multivariable chain rule.
>
> **After this chapter you can:**
> - test whether $`M(x, y) + N(x, y)\,y' = 0`$ is exact;
> - find the potential function $F$ reliably and write the general solution $F(x, y) = C$;
> - solve exact IVPs, explicitly when possible, and find the interval of validity;
> - find a parameter value that makes an equation exact, and recognize when another method is needed.

---

## The idea in one paragraph

Suppose you already knew a function $F(x, y)$ and someone handed you its level curves, $F(x, y) = C$. Differentiating along one of those curves (with $y$ depending on $x$) gives $`F_x + F_y\,y' = 0`$. So any equation that *looks like* $`F_x + F_y\,y' = 0`$ is secretly saying "stay on a level curve of $F$", and its solutions are $F(x, y) = C$. Such equations are called **exact**. The work is (1) checking whether an equation has this form, which takes one quick test, and (2) recovering $F$ from its two partial derivatives, which takes two integrations.

## When to use this chapter

- The equation is written as $`M(x, y) + N(x, y)\,y' = 0`$, or in differential form $`M\,dx + N\,dy = 0`$, and it isn't separable or linear.
- A problem says "show the equation is exact", "find the potential function", or "find the value of $k$ that makes it exact".
- **First check** for the easier types: separable (Chapter 03) and linear (Chapter 04). Exact equations are rarer, but nice when they appear.

> [!NOTE]
> This section follows the usual convention for exact equations and uses $x$ as the independent variable, so $y' = \frac{dy}{dx}$.

---

## 8.1 What "exact" means

> [!IMPORTANT]
> The equation $`M(x, y) + N(x, y)\,y' = 0`$ is **exact** if there is a function $F(x, y)$, a **potential function**, with
> ```math
> \frac{\partial F}{\partial x} = M \qquad\text{and}\qquad \frac{\partial F}{\partial y} = N.
> ```
> Then the general solution is given implicitly by
> ```math
> F(x, y) = C.
> ```

**Why.** If $y = y(x)$, the multivariable chain rule gives

```math
\frac{d}{dx}F\big(x, y(x)\big) = F_x + F_y\,y' = M + N\,y'.
```

So the equation says $\frac{d}{dx}F(x, y(x)) = 0$: $F$ stays constant along every solution.

### Example 8.1: checking a given potential

Show that $`(2xy + 3) + (x^2 - 4y)\,y' = 0`$ is exact using $F = x^2y + 3x - 2y^2$, and give the general solution.

**Solution.** $F_x = 2xy + 3 = M$ ✓ and $F_y = x^2 - 4y = N$ ✓. So the equation is exact, and the general solution is

```math
x^2y + 3x - 2y^2 = C.
```

## 8.2 The test for exactness

You usually aren't given $F$. The test:

> [!IMPORTANT]
> If $M$, $N$, $M_y$, $N_x$ are continuous on a rectangle, then the equation is exact there **if and only if**
> ```math
> \frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}.
> ```

**Why it's necessary.** If the equation is exact, $M = F_x$ and $N = F_y$, so $M_y = F_{xy}$ and $N_x = F_{yx}$. Mixed partials of a smooth function are equal (Clairaut's theorem), so $M_y = N_x$. That the converse holds too, so that the test guarantees an $F$ exists, is the more surprising half; we'll use it without proof.

> [!WARNING]
> The test compares the **$y$**-derivative of $M$ with the **$x$**-derivative of $N$: cross over, not straight down. Checking $M_x = N_y$ is a common mix-up.

## 8.3 Finding the potential function

A reliable method that works every time:

1. **Integrate $M$ with respect to $x$**, treating $y$ as a constant. Add an unknown function of $y$ alone, since anything depending only on $y$ disappears when you differentiate in $x$:
   ```math
   F(x, y) = \int M\,dx + h(y).
   ```
2. **Differentiate with respect to $y$** and set it equal to $N$: $F_y = N$.
3. **Solve for $h'(y)$.** All the $x$'s must cancel; if they don't, there's an error (or the equation isn't exact). Integrate to get $h(y)$, with no constant needed.
4. **Write the solution** $F(x, y) = C$, and use the initial condition if there is one.

(You can equally start by integrating $N$ with respect to $y$ and adding $g(x)$. Choose whichever integral is easier.)

### Example 8.2: the full method

Solve $`(e^{x}y + 2x) + (e^{x} + 3y^2)\,y' = 0`$, $y(0) = 1$.

**Test.** $M_y = e^{x}$ and $N_x = e^{x}$. Equal, so the equation is exact.

**Step 1.** $`F = \displaystyle\int(e^{x}y + 2x)\,dx = e^{x}y + x^2 + h(y)`$.

**Step 2.** $F_y = e^{x} + h'(y)$. Set it equal to $N = e^{x} + 3y^2$.

**Step 3.** $h'(y) = 3y^2$. The $e^x$ cancelled, as it must. So $h(y) = y^3$.

**Step 4.** $F = e^{x}y + x^2 + y^3$, so the general solution is $e^{x}y + x^2 + y^3 = C$. At $(0, 1)$: $1 + 0 + 1 = 2$, so

```math
e^{x}y + x^2 + y^3 = 2.
```

**Check.** $F_x = e^xy + 2x = M$ ✓ and $F_y = e^x + 3y^2 = N$ ✓.

### Example 8.3: products inside a function

Solve $`\big(y\cos(xy) + 1\big) + \big(x\cos(xy) + 2y\big)\,y' = 0`$, $y(0) = 2$.

**Test.** By the product rule:

```math
M_y = \cos(xy) - xy\sin(xy), \qquad N_x = \cos(xy) - xy\sin(xy). \;✓
```

**Find $F$.** Integrating $y\cos(xy)$ with respect to $x$ gives $\sin(xy)$, since $\frac{\partial}{\partial x}\sin(xy) = y\cos(xy)$. So

```math
F = \sin(xy) + x + h(y), \qquad F_y = x\cos(xy) + h'(y) = x\cos(xy) + 2y,
```

giving $h' = 2y$ and $h = y^2$.

**Solution.** $\sin(xy) + x + y^2 = C$, and at $(0, 2)$: $0 + 0 + 4 = 4$. So $\sin(xy) + x + y^2 = 4$.

### Example 8.4: choosing a parameter

For what $k$ is $`(kxy^2 + y) + (2x^2y + x)\,y' = 0`$ exact? Solve it for that $k$.

**Test.** $M_y = 2kxy + 1$ and $N_x = 4xy + 1$. Equal for all $x, y$ exactly when $2k = 4$, so $k = 2$.

**Solve with $k = 2$.** $`F = \int(2xy^2 + y)\,dx = x^2y^2 + xy + h(y)`$. Then $F_y = 2x^2y + x + h'(y) = N$, so $h' = 0$. General solution:

```math
x^2y^2 + xy = C.
```

### Example 8.5: when it isn't exact

Is $`(2y + x) + (x + y)\,y' = 0`$ exact?

$M_y = 2$ and $N_x = 1$. Not equal, so **not exact**. Trying to find $F$ anyway would fail at step 3, where $h'(y)$ would still contain $x$. (This equation can be solved with a substitution, but that's beyond this chapter.)

**Separable equations are always exact.** Writing $y' = \frac{g(x)}{f(y)}$ as $`-g(x) + f(y)\,y' = 0`$ gives $M = -g(x)$ and $N = f(y)$, so $M_y = 0 = N_x$. Exact equations generalize separable ones.

## 8.4 Solving explicitly, and the interval

### Example 8.6: back to an explicit solution

Solve $`(2x + y) + (x + 2y)\,y' = 0`$, $y(1) = 1$, explicitly, and find the interval of validity.

**Test and potential.** $M_y = 1 = N_x$. Integrate: $F = x^2 + xy + h(y)$, and $F_y = x + h'(y) = x + 2y$, so $h = y^2$:

```math
x^2 + xy + y^2 = C, \qquad C = 1 + 1 + 1 = 3.
```

**Solve for $y$.** It's a quadratic in $y$: $y^2 + xy + (x^2 - 3) = 0$. The quadratic formula gives

```math
y = \frac{-x \pm \sqrt{x^2 - 4(x^2 - 3)}}{2} = \frac{-x \pm \sqrt{12 - 3x^2}}{2}.
```

At $x = 1$: $\frac{-1 \pm 3}{2}$ is $1$ (plus sign) or $-2$ (minus sign). Our condition is $y(1) = 1$, so take **plus**:

```math
y = \frac{-x + \sqrt{12 - 3x^2}}{2}.
```

**Interval.** We need $12 - 3x^2 > 0$, i.e. $-2 < x < 2$. At $x = \pm 2$ the square root is 0 and $N = x + 2y = 0$, so $y' = -M/N$ is undefined: the curve has a **vertical tangent**. The interval is $(-2, 2)$.

![Level curves of F = x² + xy + y², a family of tilted ellipses centered at the origin. The level curve F = 3 is dashed, and its upper arc, from (−2, 1) to (2, −1), is drawn solid and labeled as the solution; it passes through (1, 1). Open circles at (−2, 1) and (2, −1) mark the vertical tangents where the interval of validity ends.](../../assets/figures/ch08-level-curves.svg)

The picture explains everything: solutions of an exact equation live on level curves of $F$. A closed level curve like this ellipse isn't the graph of a function, so a single solution is only one arc of it, ending where the tangent becomes vertical.

---

## Common mistakes

1. **Crossing the wrong partials.** The test is $M_y = N_x$.
2. **Forgetting $h(y)$**, or writing a constant instead. It must be a *function of $y$*.
3. **Integrating $M$ in $x$ and $N$ in $y$, then adding the results.** Terms that appear in both get counted twice (P08.C3). Use the four-step method.
4. **Leaving $x$ in $h'(y)$.** If $x$ survives in step 3, stop and recheck your work. Something is wrong.
5. **Writing $F$ as the answer.** The solution is the *equation* $F(x, y) = C$.
6. **Getting the IVP constant wrong.** Evaluate $F$ at the initial point; that number is $C$.
7. **Choosing the wrong sign** when solving for $y$ explicitly. Check it at the initial point.
8. **Applying this method to non-exact equations.** If the test fails, use another method.

## Special cases worth knowing

- **Separable ⊂ exact:** every separable equation is exact (Example 8.5).
- **Integrating factors (beyond this course).** A non-exact equation can sometimes be made exact by multiplying by a well-chosen function $\mu(x, y)$, the same idea as Chapter 04 in a new setting (P08.D3).
- **Physics connection:** $F$ is like a potential energy, and $M$, $N$ like the components of a conservative force. The test $M_y = N_x$ is the "curl-free" condition from Calculus III.

## Exam strategy

- **Write the test line first:** "$M_y = \ldots$, $N_x = \ldots$, equal, so exact." It's usually worth points by itself.
- **Pick the easier integration** for step 1, $`\int M\,dx`$ or $`\int N\,dy`$.
- **Check $F$ at the end** by computing $F_x$ and $F_y$. It takes thirty seconds and catches everything.
- **Leave the solution implicit** unless asked for $y$ explicitly. If asked, use the initial point to choose the sign, and state the interval.
- **For "find $k$" problems,** set $M_y = N_x$ and match coefficients. The equality must hold for all $x$ and $y$.

## Summary

- $M + Ny' = 0$ is exact when $M = F_x$ and $N = F_y$ for some $F$; then the solutions are $F(x, y) = C$.
- Test: $M_y = N_x$ (on a rectangle where everything is continuous).
- Find $F$: integrate $M$ in $x$, add $h(y)$, differentiate in $y$, match $N$, solve for $h$.
- For IVPs, $C = F(x_0, y_0)$. Solutions live on level curves of $F$; explicit solutions stop where the tangent is vertical ($N = 0$).
- Separable equations are a special case of exact ones.

## Practice

Problems sorted by difficulty: [practice/1-first-order/08-exact-equations.md](../../practice/1-first-order/08-exact-equations.md)
Full solutions: [solutions/1-first-order/08-exact-equations.md](../../solutions/1-first-order/08-exact-equations.md)

---

[Chapter index](../README.md) · Previous: [07 Autonomous Equations](07-autonomous-equations.md) · Next: [09 Homogeneous Equations with Constant Coefficients](../2-second-order/09-constant-coefficients.md)
