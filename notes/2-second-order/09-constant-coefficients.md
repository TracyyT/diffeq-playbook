# 09 · Homogeneous Equations with Constant Coefficients

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 01](../1-first-order/01-what-is-an-ode.md) (Example 1.4 found exponential solutions by trying $e^{rt}$). The quadratic formula and complex numbers: $i^2 = -1$, and Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$.
>
> **After this chapter you can:**
> - write the characteristic equation of $ay'' + by' + cy = 0$ and solve it;
> - write the general solution in each of the three cases: distinct real, complex, and repeated roots;
> - explain where each solution form comes from;
> - solve initial value problems and describe the long-term behavior from the roots alone.

---

## The idea in one paragraph

For $ay'' + by' + cy = 0$ with constant $a$, $b$, $c$, guess a solution of the form $y = e^{rt}$. Every derivative of $e^{rt}$ is a multiple of $e^{rt}$, so substituting turns the differential equation into the **algebra** equation $ar^2 + br + c = 0$. Its two roots give two solutions, and because the equation is linear, any combination $c_1y_1 + c_2y_2$ is also a solution. The only complications come from the quadratic itself: its roots can be real and different, complex, or equal, and each case needs its own form for the real-valued answer.

## When to use this chapter

- A **second-order, linear, homogeneous** equation with **constant** coefficients: $ay'' + by' + cy = 0$, with $a$, $b$, $c$ numbers.
- The same idea works for higher-order constant-coefficient equations (Practice P09.C5).
- **Not here:** variable coefficients like $t^2y'' + ty' - y = 0$ (Chapters [10](10-wronskian.md)–[11](11-reduction-of-order.md)), or a nonzero right side (Chapters [12](12-undetermined-coefficients.md)–[13](13-variation-of-parameters.md)).

---

## 9.1 The characteristic equation

Try $y = e^{rt}$. Then $y' = re^{rt}$ and $y'' = r^2e^{rt}$, and substituting gives

```math
a r^2e^{rt} + b r e^{rt} + c e^{rt} = (ar^2 + br + c)\,e^{rt} = 0.
```

Since $e^{rt}$ is never zero, $y = e^{rt}$ is a solution exactly when $r$ solves

> [!IMPORTANT]
> ```math
> ar^2 + br + c = 0 \qquad \text{(the characteristic equation)},
> \qquad
> r = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.
> ```

**Read it off directly:** replace $y''$ by $r^2$, $y'$ by $r$, and $y$ by $1$. For example, $2y'' - 5y' + 3y = 0$ becomes $2r^2 - 5r + 3 = 0$.

**Superposition.** If $y_1$ and $y_2$ solve the equation, so does $c_1y_1 + c_2y_2$ for any constants. Substitute and group:

```math
a(c_1y_1 + c_2y_2)'' + b(c_1y_1 + c_2y_2)' + c(c_1y_1 + c_2y_2) = c_1\big(ay_1'' + by_1' + cy_1\big) + c_2\big(ay_2'' + by_2' + cy_2\big) = 0.
```

This works because every term is linear in $y$. A second-order equation needs **two** independent solutions, so that the two constants can match the two initial conditions $y(t_0)$ and $y'(t_0)$. [Chapter 10](10-wronskian.md) makes "independent" precise; in this chapter it means "not a constant multiple of each other".

The discriminant $b^2 - 4ac$ decides which of three cases you're in.

## 9.2 Case 1: two distinct real roots

> [!IMPORTANT]
> If $b^2 - 4ac > 0$, the roots $r_1 \ne r_2$ are real, and
> ```math
> y = c_1e^{r_1t} + c_2e^{r_2t}.
> ```

### Example 9.1: an IVP with integer roots

Solve $y'' - y' - 6y = 0$, $y(0) = 3$, $y'(0) = -1$.

**Characteristic equation.** $r^2 - r - 6 = (r - 3)(r + 2) = 0$, so $r = 3$ and $r = -2$.

**General solution.** $y = c_1e^{3t} + c_2e^{-2t}$, so $y' = 3c_1e^{3t} - 2c_2e^{-2t}$.

**Initial conditions.** At $t = 0$:

```math
c_1 + c_2 = 3, \qquad 3c_1 - 2c_2 = -1.
```

From the first, $c_2 = 3 - c_1$. Substitute: $3c_1 - 6 + 2c_1 = -1$, so $c_1 = 1$ and $c_2 = 2$.

```math
y = e^{3t} + 2e^{-2t}.
```

**Check.** $y(0) = 3$ ✓, $y'(0) = 3 - 4 = -1$ ✓.

### Example 9.2: irrational roots

Find the general solution of $y'' + 4y' + y = 0$.

$r^2 + 4r + 1 = 0$ gives $r = \frac{-4 \pm\sqrt{16 - 4}}{2} = -2 \pm\sqrt 3$. Both roots are real and different:

```math
y = c_1e^{(-2 + \sqrt3)t} + c_2e^{(-2 - \sqrt3)t}.
```

Both roots are negative ($\sqrt 3 < 2$), so every solution decays to 0.

## 9.3 Case 2: complex roots

If $b^2 - 4ac < 0$, the roots are complex conjugates, $r = \lambda \pm i\mu$ with $\mu \ne 0$. The solutions $e^{(\lambda + i\mu)t}$ are complex-valued, but we want real ones. Euler's formula gives

```math
e^{(\lambda + i\mu)t} = e^{\lambda t}e^{i\mu t} = e^{\lambda t}\cos\mu t + i\,e^{\lambda t}\sin\mu t.
```

When the coefficients $a$, $b$, $c$ are **real**, the real and imaginary parts of a complex solution are each real solutions. (Substitute $u + iv$; the equation's real and imaginary parts must each be zero. See P09.D2.) So:

> [!IMPORTANT]
> If $b^2 - 4ac < 0$ and the roots are $\lambda \pm i\mu$, then
> ```math
> y = e^{\lambda t}\big(c_1\cos\mu t + c_2\sin\mu t\big).
> ```
> The **real part** $\lambda = -\dfrac{b}{2a}$ goes in the exponential; the **imaginary part** $\mu = \dfrac{\sqrt{4ac - b^2}}{2a}$ goes inside cosine and sine.

### Example 9.3: decaying oscillation

Solve $y'' + 2y' + 10y = 0$, $y(0) = 1$, $y'(0) = 2$.

**Roots.** $r = \frac{-2 \pm\sqrt{4 - 40}}{2} = \frac{-2 \pm 6i}{2} = -1 \pm 3i$. So $\lambda = -1$ and $\mu = 3$.

**General solution.** $y = e^{-t}(c_1\cos 3t + c_2\sin 3t)$.

**Initial conditions.** $y(0) = c_1 = 1$. For $y'$, use the product rule:

```math
y' = -e^{-t}(c_1\cos 3t + c_2\sin 3t) + e^{-t}(-3c_1\sin 3t + 3c_2\cos 3t),
```

so $y'(0) = -c_1 + 3c_2 = 2$, giving $c_2 = 1$.

```math
y = e^{-t}(\cos 3t + \sin 3t).
```

It oscillates with angular frequency 3 inside a shrinking envelope $`\pm\sqrt2\,e^{-t}`$.

### Example 9.4: pure imaginary roots

Find the general solution of $4y'' + 25y = 0$.

$4r^2 + 25 = 0$ gives $r^2 = -\frac{25}{4}$, so $r = \pm\frac{5}{2}i$. Here $\lambda = 0$:

```math
y = c_1\cos\tfrac{5}{2}t + c_2\sin\tfrac{5}{2}t.
```

With no $y'$ term (no damping), the oscillation never decays.

## 9.4 Case 3: a repeated root

If $b^2 - 4ac = 0$, there's only one root, $r = -\frac{b}{2a}$, which gives only one exponential solution $e^{rt}$. A second solution is

> [!IMPORTANT]
> If $b^2 - 4ac = 0$ and $r = -\dfrac{b}{2a}$, then
> ```math
> y = c_1e^{rt} + c_2\,t\,e^{rt} = (c_1 + c_2t)\,e^{rt}.
> ```

**Why $te^{rt}$ works.** Let $y = te^{rt}$. Then $y' = (1 + rt)e^{rt}$ and $y'' = (2r + r^2t)e^{rt}$. Substitute and collect:

```math
ay'' + by' + cy = \Big[\underbrace{(ar^2 + br + c)}_{=\,0\text{ (r is a root)}}\,t + \underbrace{(2ar + b)}_{=\,0\text{ since } r = -b/(2a)}\Big]e^{rt} = 0.
```

The second bracket vanishes *only* for a repeated root, which is why this trick is special to Case 3. ([Chapter 11](11-reduction-of-order.md#112-repeated-roots-revisited) shows how to *discover* $te^{rt}$ instead of verifying it.)

### Example 9.5: a repeated-root IVP

Solve $y'' + 6y' + 9y = 0$, $y(0) = 2$, $y'(0) = -1$.

**Root.** $r^2 + 6r + 9 = (r + 3)^2$, so $r = -3$ (double).

**General solution.** $y = (c_1 + c_2t)e^{-3t}$, so $y' = c_2e^{-3t} - 3(c_1 + c_2t)e^{-3t}$.

**Initial conditions.** $y(0) = c_1 = 2$. $y'(0) = c_2 - 3c_1 = -1$, so $c_2 = 5$.

```math
y = (2 + 5t)\,e^{-3t}.
```

## 9.5 What the roots tell you

### Example 9.6: one family, three cases

Solve $y'' + by' + 4y = 0$, $y(0) = 1$, $y'(0) = 0$, for $b = 5$, $4$, and $2$.

The discriminant $b^2 - 16$ is positive, zero, and negative for these three values.

- **$b = 5$:** $r^2 + 5r + 4 = (r+1)(r+4)$, so $y = c_1e^{-t} + c_2e^{-4t}$. The conditions give $c_1 + c_2 = 1$ and $-c_1 - 4c_2 = 0$, so $c_1 = \frac{4}{3}$, $c_2 = -\frac{1}{3}$.
- **$b = 4$:** $(r + 2)^2$, so $y = (c_1 + c_2t)e^{-2t}$, with $c_1 = 1$ and $c_2 - 2c_1 = 0$, so $y = (1 + 2t)e^{-2t}$.
- **$b = 2$:** $r = -1 \pm i\sqrt3$, so $y = e^{-t}(c_1\cos\sqrt3 t + c_2\sin\sqrt3 t)$, with $c_1 = 1$ and $-c_1 + \sqrt3 c_2 = 0$, so $y = e^{-t}\left(\cos\sqrt3t + \frac{1}{\sqrt3}\sin\sqrt3t\right)$.

![The three solutions of Example 9.6 plotted for 0 ≤ t ≤ 6, all starting at y = 1 with zero slope. The dotted curve (b = 5, two real roots) decays slowly to 0 without crossing it. The dashed curve (b = 4, repeated root) decays a bit faster, also without crossing. The solid curve (b = 2, complex roots) drops fastest, crosses below zero to about −0.16 near t = 1.8, and then settles back to 0.](../../assets/figures/ch09-three-cases.svg)

This is a preview of the spring–mass system in [Chapter 14](14-spring-mass.md#143-damping): $b$ plays the role of friction. A lot of friction (real roots) means no oscillation; a little (complex roots) means the solution overshoots and oscillates while decaying.

**The general rule.** The **real parts** of the roots control growth or decay, and **imaginary parts** mean oscillation:

| Roots | Long-term behavior |
|---|---|
| both real and negative | decays to 0, crossing zero at most once |
| at least one real root positive | grows without bound (for most initial conditions) |
| complex, $\lambda < 0$ | oscillates with shrinking amplitude |
| complex, $\lambda = 0$ | oscillates forever with constant amplitude |
| complex, $\lambda > 0$ | oscillates with growing amplitude |
| repeated, $r < 0$ | decays to 0 (the $te^{rt}$ term still loses to $e^{rt}$) |

---

## Common mistakes

1. **Using $\mu$ in the exponential or $\lambda$ in the trig functions.** For roots $\lambda \pm i\mu$: $e^{\lambda t}$ outside, $\cos\mu t$ and $\sin\mu t$ inside.
2. **Writing $c_1e^{rt} + c_2e^{rt}$ for a repeated root.** That's just one solution, $(c_1 + c_2)e^{rt}$. The second one needs the factor $t$.
3. **Forgetting the product rule** when differentiating $e^{\lambda t}\cos\mu t$ or $te^{rt}$ for the initial condition $y'(t_0)$.
4. **Dividing by $a$ incorrectly.** The roots come from $ar^2 + br + c$, not from $r^2 + br + c$, when $a \ne 1$.
5. **Leaving the answer in complex form** like $c_1e^{(1+2i)t} + c_2e^{(1-2i)t}$ when real solutions are expected.
6. **Using a sign from the quadratic formula wrongly.** Double-check by substituting each root back into the characteristic equation.
7. **Confusing "homogeneous" here** (right side zero) with "homogeneous" as in Chapter 01. They're the same meaning: no term without $y$.

## Special cases worth knowing

- **$b = 0$:** $ay'' + cy = 0$. If $a$ and $c$ have the same sign, the solution is pure oscillation; if opposite signs, it's exponentials (or equivalently $\cosh$ and $\sinh$).
- **Initial conditions at $t_0 \ne 0$:** write the solution as $c_1e^{r_1(t - t_0)} + c_2e^{r_2(t - t_0)}$ to make the algebra easy (P09.B5).
- **Higher order:** for $y''' + \cdots$, the characteristic polynomial has degree 3, with one solution per root, and $te^{rt}, t^2e^{rt}, \ldots$ for repeated roots (P09.C5).
- **Boundary value problems** (conditions at two different times) may have no solution or infinitely many, unlike IVPs (P09.D3).

## Exam strategy

- **Write the characteristic equation and its roots on the first line.** Then name the case: "distinct real", "complex $\lambda \pm i\mu$", or "repeated".
- **Write the general solution in the matching form** before using the initial conditions.
- **Compute $y'$ carefully**, especially with products, then evaluate at $t_0$.
- **Check $y(t_0)$ and $y'(t_0)$ at the end.** Most errors show up here.
- **For "describe the behavior" questions,** read the answer straight off the roots using the table above.

## Summary

- $ay'' + by' + cy = 0$: try $e^{rt}$ to get $ar^2 + br + c = 0$.
- **Distinct real $r_1 \ne r_2$:** $y = c_1e^{r_1t} + c_2e^{r_2t}$.
- **Complex $\lambda \pm i\mu$:** $y = e^{\lambda t}(c_1\cos\mu t + c_2\sin\mu t)$.
- **Repeated $r$:** $y = (c_1 + c_2t)e^{rt}$.
- Use $y(t_0)$ and $y'(t_0)$ to find $c_1$, $c_2$. The real parts of the roots decide decay vs growth; imaginary parts mean oscillation.

## Practice

Problems sorted by difficulty: [practice/2-second-order/09-constant-coefficients.md](../../practice/2-second-order/09-constant-coefficients.md)
Full solutions: [solutions/2-second-order/09-constant-coefficients.md](../../solutions/2-second-order/09-constant-coefficients.md)

---

[Chapter index](../README.md) · Previous: [08 Exact Equations](../1-first-order/08-exact-equations.md) · Next: [10 The Wronskian and Fundamental Sets](10-wronskian.md)
