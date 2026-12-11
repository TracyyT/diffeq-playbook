# 04 · Linear Equations and Integrating Factors

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 01](01-what-is-an-ode.md) (classification) and [Chapter 03](03-separable-equations.md). From Calculus: the product rule, integration by parts, and $e^{\ln a} = a$.
>
> **After this chapter you can:**
> - put a first-order linear equation in standard form and read off $p(t)$ and $g(t)$;
> - find an integrating factor and explain *why* it works;
> - solve linear IVPs, including when the final integral can't be done in closed form;
> - state the interval on which the solution is valid;
> - split a solution into the part that remembers the initial condition and the part driven by the forcing.

---

## The idea in one paragraph

A first-order linear equation $y' + p(t)y = g(t)$ usually isn't separable. The trick is to multiply the whole equation by a cleverly chosen function $\mu(t)$, the **integrating factor**, so that the left side becomes the derivative of a single product: $\mu y' + \mu p y = (\mu y)'$. Then the equation reads $(\mu y)' = \mu g$, and one integration finishes the job. Finding $\mu$ is a small separable problem of its own, with answer $`\mu = e^{\int p\,dt}`$. **The whole method is the product rule run backwards.**

## When to use this chapter

- The equation is **linear** in $y$ (Chapter 01): $y$ and $y'$ appear only to the first power, never multiplied together, with any functions of $t$ as coefficients.
- Typical shapes: $a(t)y' + b(t)y = f(t)$, such as $ty' - y = t^2\cos t$, $y' - 2ty = 1$, or $(1 + t^2)y' + 2ty = 4t$.
- If the equation is also separable (like $y' + 2ty = 2t$), either method works. Pick whichever is quicker.

---

## 4.1 Standard form

> [!IMPORTANT]
> **Standard form:** $`\quad y' + p(t)\,y = g(t)`$.
>
> The coefficient of $y'$ must be **exactly 1**. If the equation is $a(t)y' + b(t)y = f(t)$, divide by $a(t)$ first: $p = \dfrac{b}{a}$, $g = \dfrac{f}{a}$, valid where $a(t) \ne 0$.

**Why this matters.** The formula $`\mu = e^{\int p\,dt}`$ was derived for the coefficient of $y'$ being 1. Using it on $ty' + 2y = 1$ with "$p = 2$" gives the wrong $\mu$ (Practice P04.C4). Dividing by $a(t)$ also tells you where trouble can happen: the solution can only be guaranteed between zeros of $a(t)$.

## 4.2 The integrating factor

**What we want.** Multiply $y' + py = g$ by some $\mu(t)$:

```math
\mu y' + \mu p\,y = \mu g.
```

We'd like the left side to equal $(\mu y)'$, which by the product rule is $\mu y' + \mu' y$. Comparing the two, we need

```math
\mu' = \mu p.
```

**Solving for $\mu$.** This is separable: $\frac{\mu'}{\mu} = p$, so $`\ln|\mu| = \int p\,dt`$. We need just *one* nonzero $\mu$, so drop the constant and the absolute value:

> [!IMPORTANT]
> ```math
> \mu(t) = e^{\int p(t)\,dt}.
> ```
> Then the equation becomes $(\mu y)' = \mu g$, so
> ```math
> y(t) = \frac{1}{\mu(t)}\left[\int \mu(t)\,g(t)\,dt + C\right].
> ```

**The method in five steps.**
1. Write the equation in standard form; identify $p$ and $g$.
2. Compute $`\mu = e^{\int p\,dt}`$ (no constant needed). Simplify, using $e^{\ln a} = a$ when possible.
3. Multiply through and **write the left side as $(\mu y)'$**. Check it with the product rule.
4. Integrate both sides, adding the constant $C$ now.
5. Divide by $\mu$, apply the initial condition, and state the interval.

### Example 4.1: constant coefficient

Solve $y' + 3y = 6t$, $y(0) = 1$.

**Steps 1–2.** $p = 3$, $g = 6t$, so $`\mu = e^{\int 3\,dt} = e^{3t}`$.

**Step 3.** Multiply: $e^{3t}y' + 3e^{3t}y = 6te^{3t}$. The left side is exactly $(e^{3t}y)'$.

**Step 4.** Integrate. The right side needs integration by parts ($u = 6t$, $dv = e^{3t}dt$, so $v = \frac{1}{3}e^{3t}$):

```math
\int 6te^{3t}\,dt = 6t\cdot\tfrac{1}{3}e^{3t} - \int 6\cdot\tfrac{1}{3}e^{3t}\,dt = 2te^{3t} - \tfrac{2}{3}e^{3t}.
```

So $e^{3t}y = 2te^{3t} - \frac{2}{3}e^{3t} + C$.

**Step 5.** Divide by $e^{3t}$:

```math
y = 2t - \frac{2}{3} + Ce^{-3t}.
```

With $y(0) = 1$: $1 = -\frac{2}{3} + C$, so $C = \frac{5}{3}$:

```math
y(t) = 2t - \frac{2}{3} + \frac{5}{3}e^{-3t}, \qquad -\infty < t < \infty.
```

**Check.** $y' = 2 - 5e^{-3t}$, and $y' + 3y = 2 - 5e^{-3t} + 6t - 2 + 5e^{-3t} = 6t$ ✓.

### Example 4.2: put it in standard form first

Solve $ty' - y = t^2\cos t$, $y(\pi) = 2\pi$.

**Step 1.** Divide by $t$ (allowed for $t \ne 0$):

```math
y' - \frac{1}{t}\,y = t\cos t, \qquad p = -\frac{1}{t},\quad g = t\cos t.
```

**Step 2.** $`\int p\,dt = -\ln|t|`$. The initial time $t = \pi$ is positive, so work on $t > 0$, where $|t| = t$:

```math
\mu = e^{-\ln t} = \frac{1}{t}.
```

**Step 3.** Multiply by $\frac{1}{t}$: $\frac{1}{t}y' - \frac{1}{t^2}y = \cos t$. The left side is $\left(\frac{y}{t}\right)'$. Check with the quotient rule: $\left(\frac{y}{t}\right)' = \frac{ty' - y}{t^2}$ ✓.

**Step 4.** Integrate: $\dfrac{y}{t} = \sin t + C$.

**Step 5.** $y = t\sin t + Ct$. At $t = \pi$: $2\pi = 0 + C\pi$, so $C = 2$:

```math
y(t) = t\sin t + 2t, \qquad t > 0.
```

**The interval.** We divided by $t$, so the method only works on an interval avoiding $t = 0$. The initial time $\pi$ lies in $(0, \infty)$, so that's our interval. [Chapter 06](06-existence-uniqueness.md) shows how to find this interval *before* solving.

### Example 4.3: sometimes the product is already there

Solve $(1 + t^2)y' + 2ty = 4t$.

**Look first.** The left side is $(1 + t^2)y' + (1 + t^2)'y$, which is exactly $\big((1 + t^2)y\big)'$ by the product rule. So the equation already says

```math
\big((1 + t^2)\,y\big)' = 4t \quad\Longrightarrow\quad (1 + t^2)\,y = 2t^2 + C \quad\Longrightarrow\quad y = \frac{2t^2 + C}{1 + t^2}.
```

**With the formula.** Standard form has $p = \frac{2t}{1 + t^2}$, so $`\int p\,dt = \ln(1 + t^2)`$ and $\mu = 1 + t^2$. Multiplying the standard form by $\mu$ just gives back the original equation. Either way, same answer.

> [!TIP]
> Before computing $\mu$, check whether the coefficient of $y$ is the derivative of the coefficient of $y'$. If it is, the left side is already a product-rule derivative and you can integrate immediately.

### Example 4.4: when the last integral isn't elementary

Solve $y' - 2ty = 1$, $y(0) = 3$.

**Steps 1–3.** $p = -2t$, so $\mu = e^{-t^2}$, and $(e^{-t^2}y)' = e^{-t^2}$.

**Step 4.** The function $e^{-t^2}$ has no elementary antiderivative. Instead of an indefinite integral, **integrate from the initial time** $0$ to $t$:

```math
e^{-t^2}y(t) - e^{0}y(0) = \int_0^t e^{-s^2}\,ds.
```

(The variable inside is renamed $s$ so it doesn't clash with the upper limit $t$.) With $y(0) = 3$:

```math
y(t) = e^{t^2}\left(3 + \int_0^t e^{-s^2}\,ds\right), \qquad -\infty < t < \infty.
```

That's a complete answer, with the initial condition built in. You can evaluate it numerically when needed: for example $y(1) = e\left(3 + 0.7468\ldots\right) \approx 10.18$. (The integral is a named function, $\frac{\sqrt\pi}{2}\operatorname{erf}(t)$, but you don't need that name.)

> [!NOTE]
> The definite-integral form always works:
> ```math
> y(t) = \frac{1}{\mu(t)}\left[\mu(t_0)\,y_0 + \int_{t_0}^{t}\mu(s)\,g(s)\,ds\right].
> ```
> For most problems the indefinite route (find $C$ at the end) is simpler. Use this form when the integral can't be done in closed form.

### Example 4.5: periodic forcing, transient and steady state

Find the general solution of $y' + y = \sin t$, and describe what every solution does for large $t$.

**Steps 1–3.** $\mu = e^{t}$, and $(e^{t}y)' = e^{t}\sin t$.

**Step 4: the integral.** Integrate by parts twice. Let $`I = \int e^{t}\sin t\,dt`$. With $u = \sin t$, $`dv = e^t\,dt`$: $`I = e^t\sin t - \int e^t\cos t\,dt`$. Again, with $u = \cos t$: $`\int e^t\cos t\,dt = e^t\cos t + \int e^t\sin t\,dt = e^t\cos t + I`$. So

```math
I = e^{t}\sin t - e^{t}\cos t - I \quad\Longrightarrow\quad I = \frac{e^{t}(\sin t - \cos t)}{2}.
```

**Step 5.**

```math
y = \underbrace{\tfrac{1}{2}(\sin t - \cos t)}_{\text{steady state}} + \underbrace{Ce^{-t}}_{\text{transient}}.
```

![Five solutions of y′ + y = sin t, starting at different heights at t = 0. Four thin curves (for different C) start between −2 and 2.5 and merge, within about t = 4, onto one thick wave, the steady state (sin t − cos t)/2, which oscillates between about −0.7 and 0.7 forever.](../../assets/figures/ch04-transient-steady.svg)

The term $Ce^{-t}$ dies out, whatever $C$ is, so every solution eventually follows the same wave $\frac{1}{2}(\sin t - \cos t)$, which has amplitude $\frac{1}{\sqrt 2} \approx 0.71$. The initial condition only affects the short-term transient. This is what Chapter 02's direction field for $y' = \sin t - y$ predicted.

## 4.3 The structure of every solution

The general solution always has the same shape:

```math
y(t) = \underbrace{\frac{C}{\mu(t)}}_{\text{solves } y' + py = 0} + \underbrace{\frac{1}{\mu(t)}\int \mu g\,dt}_{\text{one particular solution}}.
```

- The first piece, $`y_h = Ce^{-\int p\,dt}`$, is the general solution of the **homogeneous** equation $y' + py = 0$ (which is also separable).
- The second piece, $y_p$, is any one solution of the full equation.

So the general solution is $y = y_h + y_p$. This pattern returns, much more powerfully, for second-order equations (Chapters 09–13). Check it in Example 4.1: $y_h = Ce^{-3t}$ and $y_p = 2t - \frac{2}{3}$.

---

## Common mistakes

1. **Not dividing by the coefficient of $y'$ first.** $\mu$ is built from $p$ in *standard form*. For $ty' + 2y = 1$, $p = \frac{2}{t}$, not 2.
2. **Sign of $p$.** In $y' - \frac{1}{t}y$, $p = -\frac{1}{t}$. Keep the sign attached.
3. **Adding a constant inside $\mu$.** You don't need one; any single $\mu$ works.
4. **Forgetting $e^{\ln a} = a$.** $e^{2\ln t} = t^2$, $e^{-\ln t} = \frac{1}{t}$, $e^{\ln(1+t^2)} = 1 + t^2$. Simplify before multiplying.
5. **Adding the constant after dividing by $\mu$.** $y = \frac{1}{\mu}\int\mu g + C$ is wrong; it must be $\frac{1}{\mu}\left(\int\mu g + C\right)$. The constant gets divided by $\mu$ too.
6. **Skipping the product-rule check in step 3.** If the left side isn't $(\mu y)'$, $\mu$ is wrong. It's a ten-second check.
7. **Forgetting the interval** when you divided by something that can be zero.

## Special cases worth knowing

- **Constant $p$:** $\mu = e^{pt}$.
- **$p = k/t$:** $\mu = |t|^k$; on $t > 0$ just $t^k$.
- **$p = \tan t$:** $\mu = e^{-\ln|\cos t|} = |\sec t|$; on an interval where $\cos t > 0$, $\mu = \sec t$.
- **$g = 0$:** the equation is homogeneous and separable, $y = Ce^{-\int p}$.
- **Nonlinear but reducible:** $`y' + py = q\,y^n`$ (a Bernoulli equation) becomes linear with $v = y^{1-n}$ (Practice P04.D3).

## Exam strategy

- **Write the standard form and "$p = \ldots$" explicitly** as your first line. It shows the grader you know the method, and it prevents mistake 1.
- **Show the product-rule check** $(\mu y)' = \mu y' + \mu' y$ once. It's quick and often worth a point.
- **Plan the integral $`\int\mu g\,dt`$ before you start.** Most of the time goes into integration by parts. If it's not elementary, switch to the definite-integral form.
- **State the interval**: the largest interval containing $t_0$ on which $p$ and $g$ are continuous.
- **Check the answer** by substituting into the *original* equation, not the standard form, which catches division mistakes.

## Summary

- Standard form $y' + p(t)y = g(t)$, with coefficient 1 on $y'$.
- Integrating factor $`\mu = e^{\int p\,dt}`$ makes the left side $(\mu y)'$: the product rule backwards.
- Then $`\mu y = \int\mu g\,dt + C`$. Divide by $\mu$, constant included.
- If $\int\mu g$ isn't elementary, integrate from $t_0$ to $t$ and keep the integral.
- Every solution is $y_h + y_p$, and for damped problems the $y_h$ part is a transient that dies out.

## Practice

Problems sorted by difficulty: [practice/1-first-order/04-linear-equations.md](../../practice/1-first-order/04-linear-equations.md)
Full solutions: [solutions/1-first-order/04-linear-equations.md](../../solutions/1-first-order/04-linear-equations.md)

---

[Chapter index](../README.md) · Previous: [03 Separable Equations](03-separable-equations.md) · Next: [05 Modeling with First-Order Equations](05-modeling.md)
