# 22 · General Solutions and the Radius of Convergence

> **Part 4 · Power Series Solutions** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 21](21-series-solutions.md) (series solutions and recurrences), [Chapter 20](20-power-series.md) (radius of convergence), [Chapter 10](../2-second-order/10-wronskian.md) (the Wronskian and fundamental sets).
>
> **After this chapter you can:**
> - show that the two series solutions from $(a_0, a_1) = (1, 0)$ and $(0, 1)$ form a fundamental set;
> - solve an initial value problem with a series, using a recurrence or by differentiating the equation;
> - give a lower bound for the radius of convergence of a series solution without solving anything;
> - explain why the bound depends on **complex** zeros of $P(x)$, and why it is only a lower bound.

---

## The idea in one paragraph

Chapter 21 produced two series $y_1$, $y_2$ but left two questions open. **Are they enough?** Yes: their Wronskian at $x_0$ is $1$, so they form a fundamental set, and every solution is $`y = y(x_0)\,y_1 + y'(x_0)\,y_2`$. **Where do they converge?** The recurrence answers that in some cases, but there's a shortcut that needs no computation at all. Divide by $P(x)$. The series for $y$ converges at least out to the nearest point, **in the complex plane**, where $\frac{Q}{P}$ or $\frac{R}{P}$ blows up. For polynomial coefficients that's the nearest complex zero of $P$. So $(1 + x^2)y'' + \cdots = 0$, which has no real singular points at all, still only gets a guaranteed radius of $1$ about $x_0 = 0$: the zeros $\pm i$ are at distance $1$.

## When to use this chapter

- A question asks for the **general solution** or a **fundamental set** from series.
- A question gives **initial conditions** at an ordinary point and asks for the first few terms.
- A question asks "**what is the minimum radius of convergence**" or "on what interval is the series guaranteed to converge".
- **Not here:** series about singular points (beyond this course).

---

## 22.1 The fundamental set

> [!IMPORTANT]
> Let $x_0$ be an ordinary point. Let $y_1$ be the series solution with $(a_0, a_1) = (1, 0)$ and $y_2$ the one with $(a_0, a_1) = (0, 1)$. Then
>
> ```math
> W(y_1, y_2)(x_0) = y_1(x_0)\,y_2'(x_0) - y_1'(x_0)\,y_2(x_0) = 1\cdot 1 - 0\cdot 0 = 1 \ne 0,
> ```
>
> so $y_1$, $y_2$ form a **fundamental set**, and the general solution is $y = a_0y_1 + a_1y_2$.

**Why this works.** For any series $y = \sum a_n(x - x_0)^n$, the value and slope at the center are the first two coefficients: $y(x_0) = a_0$ and $y'(x_0) = a_1$. So the Wronskian at $x_0$ only needs those coefficients. For two solutions with first coefficients $(a_0, a_1)$ and $(b_0, b_1)$,

```math
W(x_0) = a_0b_1 - a_1b_0.
```

That's a $2\times 2$ determinant. The pair is fundamental exactly when $(a_0, a_1)$ and $(b_0, b_1)$ aren't multiples of each other (Chapter 10).

### Example 22.1: checking the Wronskian with the series

For $y'' - 2xy = 0$ (Example 21.2),

```math
y_1 = 1 + \frac{x^3}{3} + \frac{x^6}{45} + \cdots, \qquad y_2 = x + \frac{x^4}{6} + \frac{x^7}{126} + \cdots.
```

**At the center:** $W(0) = 1\cdot 1 - 0\cdot 0 = 1$.

**Everywhere (a check).** The equation has no $y'$ term, so Abel's formula ([Section 10.5](../2-second-order/10-wronskian.md#105-abels-theorem)) says $W$ is constant. Multiply out the first terms:

```math
\begin{aligned}
y_1y_2' &= \left(1 + \frac{x^3}{3}\right)\left(1 + \frac{2x^3}{3}\right) + \cdots = 1 + x^3 + \cdots, \\
y_1'y_2 &= (x^2)(x) + \cdots = x^3 + \cdots, \\
W &= y_1y_2' - y_1'y_2 = 1 + 0\cdot x^3 + \cdots.
\end{aligned}
```

The $x^3$ terms cancel, as they must.

## 22.2 Initial value problems

> [!IMPORTANT]
> For $y(x_0) = \alpha$, $y'(x_0) = \beta$ at an ordinary point $x_0$:
>
> ```math
> a_0 = \alpha, \qquad a_1 = \beta, \qquad y = \alpha\,y_1 + \beta\,y_2.
> ```
>
> Either run the recurrence starting from $(\alpha, \beta)$, or combine $y_1$ and $y_2$.

### Example 22.2: an IVP from the recurrence

Solve $y'' - 2xy = 0$, $y(0) = 2$, $y'(0) = -1$, through the $x^7$ term.

**Recurrence** (Example 21.2): $a_2 = 0$ and $a_{n+2} = \dfrac{2a_{n-1}}{(n + 2)(n + 1)}$ for $n \ge 1$.

**Start** with $a_0 = 2$, $a_1 = -1$:

| $n$ | step | value |
|---|---|---|
| 1 | $a_3 = \frac{2a_0}{3\cdot 2}$ | $\frac{2}{3}$ |
| 2 | $a_4 = \frac{2a_1}{4\cdot 3}$ | $-\frac{1}{6}$ |
| 3 | $a_5 = \frac{2a_2}{5\cdot 4}$ | $0$ |
| 4 | $a_6 = \frac{2a_3}{6\cdot 5}$ | $\frac{2}{45}$ |
| 5 | $a_7 = \frac{2a_4}{7\cdot 6}$ | $-\frac{1}{126}$ |

```math
y = 2 - x + \frac{2}{3}x^3 - \frac{1}{6}x^4 + \frac{2}{45}x^6 - \frac{1}{126}x^7 + \cdots.
```

**Check:** this is $2y_1 - y_2$ from Example 22.1, term by term.

### Taylor coefficients straight from the equation

There's a second way to get the first few terms, without a recurrence. Since $a_n = \dfrac{y^{(n)}(x_0)}{n!}$, it's enough to know the derivatives at $x_0$:

1. $y(x_0)$ and $y'(x_0)$ are given.
2. Solve the equation for $y''$ and plug in $x_0$.
3. **Differentiate the equation** to get $y'''$, plug in, and repeat.

This works even when the coefficients aren't polynomials, where the recurrence method would mean multiplying series.

### Example 22.3: a coefficient that isn't a polynomial

Find the first five terms of the solution of $y'' + e^xy = 0$, $y(0) = 1$, $y'(0) = 1$.

**Step 1.** $y(0) = 1$, $y'(0) = 1$.

**Step 2.** $y'' = -e^xy$, so $y''(0) = -1\cdot 1 = -1$.

**Step 3.** Differentiate $y'' = -e^xy$ with the product rule:

```math
\begin{aligned}
y''' &= -e^xy - e^xy' &&\Rightarrow\quad y'''(0) = -1 - 1 = -2, \\
y^{(4)} &= -e^xy - 2e^xy' - e^xy'' &&\Rightarrow\quad y^{(4)}(0) = -1 - 2 - (-1) = -2.
\end{aligned}
```

**Divide by $n!$:**

```math
y = 1 + x - \frac{1}{2}x^2 - \frac{2}{3!}x^3 - \frac{2}{4!}x^4 + \cdots = 1 + x - \frac{1}{2}x^2 - \frac{1}{3}x^3 - \frac{1}{12}x^4 + \cdots.
```

> [!TIP]
> Keep the derivatives **unevaluated** until the end of each line ($y^{(4)} = -e^xy - 2e^xy' - e^xy''$), then substitute all the values you already know. Each new line reuses every earlier value.

## 22.3 How far does a series reach?

> [!IMPORTANT]
> **Lower bound for the radius.** Let $x_0$ be an ordinary point of $P(x)y'' + Q(x)y' + R(x)y = 0$, with $P$, $Q$, $R$ polynomials with no common factor. Then every series solution about $x_0$ converges at least for
>
> ```math
> \lvert x - x_0\rvert < \rho, \qquad \rho = \text{distance from } x_0 \text{ to the nearest zero of } P \text{ in the complex plane}.
> ```
>
> If $P$ has no zeros (a nonzero constant), $\rho = \infty$.

**Recipe.**
1. Find **all** zeros of $P$, including complex ones.
2. Measure the distance from $x_0$ to each. A zero $c + di$ is at distance $\sqrt{(c - x_0)^2 + d^2}$.
3. $\rho$ is the smallest distance.

### Example 22.4: complex zeros set the bound

Find a lower bound for the radius of convergence of series solutions of $(x^2 - 2x + 5)y'' + xy' - y = 0$ about $x_0 = 0$, $x_0 = 1$ and $x_0 = -2$.

**Zeros of $P$:**

```math
x = \frac{2 \pm \sqrt{4 - 20}}{2} = 1 \pm 2i.
```

$P$ has no real zeros, so every real point is ordinary. That doesn't make the radius infinite.

**Distances.** The two zeros are mirror images, so they're the same distance from any real $x_0$:

| $x_0$ | distance to $1 \pm 2i$ | $\rho$ |
|---|---|---|
| $0$ | $\sqrt{1^2 + 2^2}$ | $\sqrt{5}$ |
| $1$ | $\sqrt{0^2 + 2^2}$ | $2$ |
| $-2$ | $\sqrt{3^2 + 2^2}$ | $\sqrt{13}$ |

About $x_0 = 0$ the series is guaranteed to converge on $(-\sqrt{5}, \sqrt{5})$:

![The complex plane with the zeros 1 + 2i and 1 − 2i of P marked by crosses. A dashed circle of radius square root of 5, centered at x0 = 0, passes through both zeros. The part of the real axis inside the circle, from minus square root of 5 to square root of 5, is highlighted.](../../assets/figures/ch22-radius-disk.svg)

*The disk of convergence grows until it hits a zero of $P$. The guaranteed real interval is where that disk crosses the real axis.*

> [!NOTE]
> $y = x$ happens to solve this equation (check: $0 + x - x = 0$), and its radius is $\infty$. The theorem only promises that **every** solution converges for $\lvert x\rvert < \sqrt{5}$. Some solutions may converge further.

### Example 22.5: when the bound is exactly right

Solve $(1 + x^2)y'' + 4xy' + 2y = 0$ about $x_0 = 0$ and compare the radius with the bound.

**Bound.** The zeros of $1 + x^2$ are $\pm i$, at distance $1$. So $\rho \ge 1$.

**Combine.**

```math
\begin{aligned}
(1 + x^2)y'' &= \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n + \sum_{n=0}^{\infty} n(n - 1)\,a_nx^n, \\
4xy' + 2y &= \sum_{n=0}^{\infty} (4n + 2)\,a_nx^n.
\end{aligned}
```

The coefficient of $a_n$ is $n^2 - n + 4n + 2 = n^2 + 3n + 2 = (n + 1)(n + 2)$. So the coefficient of $x^n$ is

```math
(n + 2)(n + 1)\big(a_{n+2} + a_n\big) = 0 \quad\Rightarrow\quad a_{n+2} = -a_n.
```

**Solutions.**

```math
y_1 = 1 - x^2 + x^4 - x^6 + \cdots = \frac{1}{1 + x^2}, \qquad y_2 = x - x^3 + x^5 - \cdots = \frac{x}{1 + x^2}.
```

Both are geometric series with ratio $-x^2$, so both converge **exactly** for $\lvert x\rvert < 1$. The bound can't be improved here.

![The function 1/(1 + x^2) is a smooth bump on the whole real line. Its partial sums up to x^8 and up to x^18 follow it closely between −1 and 1, then shoot off to plus or minus infinity just outside. Dotted vertical lines mark x = −1 and x = 1.](../../assets/figures/ch22-sharp-bound.svg)

*$\frac{1}{1 + x^2}$ is perfectly smooth for every real $x$. Its series still stops at $\lvert x\rvert = 1$, because of the "invisible" zeros $\pm i$. Adding more terms makes the fit better inside and worse outside.*

Example 21.4, $(1 + x^2)y'' - 2y = 0$, shows both behaviors at once: $y_1 = 1 + x^2$ has radius $\infty$, while $y_2 = \frac{1}{2}\big[x + (1 + x^2)\arctan x\big]$ has radius exactly $1$ (the arctangent series stops there).

## 22.4 Coefficients that aren't polynomials

> [!IMPORTANT]
> In general, write the equation as $y'' + p(x)y' + q(x)y = 0$. If $p$ and $q$ have power series about $x_0$ with radii $\rho_p$ and $\rho_q$, every solution's series about $x_0$ has radius at least $\min(\rho_p, \rho_q)$.

For rational $p$ and $q$ this is the polynomial rule above. For other functions, use what you know: $e^x$, $\sin x$ and $\cos x$ have radius $\infty$ everywhere; $\ln x$ about $x_0 > 0$ has radius $x_0$; $\tan x$ and $\sec x$ about $0$ have radius $\frac{\pi}{2}$.

### Example 22.6: a cosine in front

Find a lower bound for the radius of series solutions of $`(\cos x)\,y'' + y = 0`$ about $x_0 = 0$.

**Standard form.** $`y'' + (\sec x)\,y = 0`$, so $p = 0$ and $q = \sec x = \frac{1}{\cos x}$.

**Where $q$ blows up.** $\cos x = 0$ at $x = \pm\frac{\pi}{2}, \pm\frac{3\pi}{2}, \ldots$ (all real). The nearest are at distance $\frac{\pi}{2}$.

**Answer:** $\rho \ge \frac{\pi}{2}$. Example 22.3 had $q = e^x$, which never blows up, so its solution converges for every $x$.

---

## Common mistakes

1. **Ignoring complex zeros.** $x^2 + 4$ has no real zeros, but the bound about $0$ is $2$, not $\infty$.
2. **Reading the bound as the exact radius.** It's a **lower** bound. A particular solution (often a polynomial) can converge further.
3. **Measuring from the wrong point.** The distance is from the **center** $x_0$, not from $0$, once you center elsewhere.
4. **Using only the nearest real zero.** In $1 + x^3$ about $x_0 = 1$, the real zero $-1$ is at distance $2$, but the complex zeros $\frac{1}{2} \pm \frac{\sqrt3}{2}i$ are at distance $1$ (P22.B2).
5. **Forgetting the $n!$** in the derivative method: $a_n = \frac{y^{(n)}(x_0)}{n!}$, not $y^{(n)}(x_0)$.
6. **Dropping a term in the product rule** when differentiating the equation. $(e^xy')' = e^xy' + e^xy''$ has two terms.

## Special cases worth knowing

- **Constant $P$** (for example $y'' + x^2y = 0$, or $y'' - 2xy = 0$): $\rho = \infty$. Every series converges for all $x$.
- **Shifted center:** with $x_0 \ne 0$, only the distances change; the zeros of $P$ stay where they are.
- **Common factors:** cancel any factor shared by $P$, $Q$ and $R$ first. For example, $xy'' + xy = 0$ is really $y'' + y = 0$, and $\rho = \infty$.
- **A singular center:** if $P(x_0) = 0$, the theorem says nothing; the methods of this part don't apply.

## Exam strategy

- **"Find a lower bound for the radius":** factor $P$ (quadratic formula if needed), list **all** zeros, compute distances from $x_0$, take the minimum. State it as $\rho \ge \ldots$, not $\rho = \ldots$.
- **"Guaranteed interval":** $`(x_0 - \rho,\, x_0 + \rho)`$.
- **"Fundamental set":** one line, $W(x_0) = a_0b_1 - a_1b_0 \ne 0$.
- **IVPs:** write $a_0 = y(x_0)$, $a_1 = y'(x_0)$ first. For non-polynomial coefficients, use the derivative method.
- **Sanity check:** if the recurrence is simple, the ratio test on it gives the exact radius, which must be at least the bound.

## Summary

- The solutions with $(a_0, a_1) = (1, 0)$ and $(0, 1)$ have $W(x_0) = 1$, so they form a fundamental set; the IVP solution is $`y = y(x_0)\,y_1 + y'(x_0)\,y_2`$.
- Taylor coefficients can come from a recurrence or from repeatedly differentiating the equation: $a_n = \frac{y^{(n)}(x_0)}{n!}$.
- Every series solution about an ordinary point converges at least out to the nearest complex zero of $P$ (more generally, the nearest singularity of $p$ or $q$).
- The bound can be exact ($\frac{1}{1 + x^2}$) or not (polynomial solutions).

## Practice

Problems sorted by difficulty: [practice/4-power-series/22-radius-of-convergence.md](../../practice/4-power-series/22-radius-of-convergence.md)
Full solutions: [solutions/4-power-series/22-radius-of-convergence.md](../../solutions/4-power-series/22-radius-of-convergence.md)

---

[Chapter index](../README.md) · Previous: [21 Series Solutions Near Ordinary Points](21-series-solutions.md) · Next: [23 Systems of ODEs and a Matrix Review](../5-systems/23-systems.md)
