# 11 · Reduction of Order

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 10](10-wronskian.md) (fundamental sets, the Wronskian, standard form) and [Chapter 04](../1-first-order/04-linear-equations.md) or [Chapter 03](../1-first-order/03-separable-equations.md) (first-order equations). Integration by parts, for some of the integrals.
>
> **After this chapter you can:**
> - find a second solution $y_2$ from a known solution $y_1$ by substituting $`y = v\,y_1`$;
> - explain why the $v$ term always cancels, leaving a first-order equation for $v'$;
> - use the shortcut formula $`v' = e^{-\int p\,dt}/y_1^2`$;
> - derive the $te^{rt}$ solution for a repeated root instead of guessing it.

---

## The idea in one paragraph

Chapter 10 says the general solution needs **two** independent solutions. Often one is easy to find (by guessing, from a pattern, or because it's given) and the second isn't. **Reduction of order** builds the second from the first: try $`y = v(t)\,y_1(t)`$ with an unknown function $v$. A constant $v$ would only give a multiple of $y_1$, so we need a $v$ that **varies**. Substituting into the equation, every term with $v$ itself cancels (because $y_1$ is a solution), and what's left involves only $v'$ and $v''$. Setting $w = v'$ turns it into a **first-order** equation for $w$: the order has been reduced from two to one.

## When to use this chapter

- A **second-order linear homogeneous** equation $y'' + p(t)y' + q(t)y = 0$ where you **already know one nonzero solution** $y_1$.
- Variable coefficients, where the characteristic equation of Chapter 09 doesn't apply.
- Explaining the $te^{rt}$ solution in the repeated-root case.
- **Not here:** finding the first solution (it must be given or guessed), or nonzero right sides (Chapters [12](12-undetermined-coefficients.md)–[13](13-variation-of-parameters.md)). [Chapter 13](13-variation-of-parameters.md) reuses the same "multiply by an unknown function" idea.

---

## 11.1 The method

> [!IMPORTANT]
> **Reduction of order.** Given one solution $y_1$ of $y'' + p(t)y' + q(t)y = 0$:
> 1. Substitute $`y = v\,y_1`$, with $y' = v'y_1 + vy_1'$ and $y'' = v''y_1 + 2v'y_1' + vy_1''$.
> 2. Collect terms. The terms with $v$ (undifferentiated) cancel, leaving
>    ```math
>    y_1\,v'' + \big(2y_1' + p\,y_1\big)\,v' = 0.
>    ```
> 3. Set $w = v'$ and solve the first-order equation for $w$.
> 4. Integrate $w$ to get $v$. Drop the constants: $`y_2 = v\,y_1`$.

**Why the $v$ terms cancel.** Gather everything multiplying $v$ itself:

```math
v\,\big(y_1'' + p\,y_1' + q\,y_1\big) = v\cdot 0 = 0,
```

because $y_1$ is a solution. This always happens, and it's a built-in check: if the $v$ terms **don't** cancel in your work, either $y_1$ isn't a solution or there's an algebra slip.

**Why we can drop the constants.** Integrating twice gives something like $v = k_1 + k_2V(t)$, so $vy_1 = k_1y_1 + k_2Vy_1$. The $k_1y_1$ part is just the solution you already had. Taking $k_1 = 0$, $k_2 = 1$ gives the new one, $y_2 = Vy_1$.

> [!TIP]
> You don't have to divide by the leading coefficient before substituting. Work with the equation as given; the cancellation happens either way. Only the shortcut formula in Section 11.4 needs standard form.

## 11.2 Repeated roots revisited

Chapter 09 checked that $te^{rt}$ solves a repeated-root equation. Reduction of order *finds* it.

### Example 11.1: a repeated root

The equation $y'' - 4y' + 4y = 0$ has characteristic equation $(r - 2)^2 = 0$, so $y_1 = e^{2t}$. Find a second solution.

**Substitute** $y = ve^{2t}$. By the product rule,

```math
y' = (v' + 2v)\,e^{2t}, \qquad y'' = (v'' + 4v' + 4v)\,e^{2t}.
```

**Collect.** Divide the equation by $e^{2t}$:

```math
(v'' + 4v' + 4v) - 4(v' + 2v) + 4v = v'' + (4 - 4)\,v' + (4 - 8 + 4)\,v = v''.
```

So the equation becomes $v'' = 0$. The $v$ terms cancelled, as promised, and here the $v'$ terms did too.

**Solve.** $v = k_1 + k_2t$. Drop $k_1$ and take $k_2 = 1$: $v = t$, so

```math
y_2 = te^{2t}, \qquad y = (c_1 + c_2t)\,e^{2t}.
```

The same computation works for every repeated root (P11.D3). That's where the factor $t$ comes from: $v'' = 0$ forces $v$ to be linear.

## 11.3 Variable coefficients

### Example 11.2: an Euler equation with a repeated exponent

Consider $t^2y'' - 3ty' + 4y = 0$ for $t > 0$.

**(a)** Check that $y_1 = t^2$ is a solution, and find a second solution.

**(b)** Solve the IVP with $y(1) = 2$, $y'(1) = 3$.

**(a) Check.** $y_1' = 2t$, $y_1'' = 2$:

```math
t^2(2) - 3t(2t) + 4t^2 = 2t^2 - 6t^2 + 4t^2 = 0. \checkmark
```

**Substitute** $y = vt^2$:

```math
y' = v't^2 + 2tv, \qquad y'' = v''t^2 + 4tv' + 2v.
```

**Collect** each of $v''$, $v'$, $v$:

```math
\begin{aligned}
t^2y'' &= t^4v'' + 4t^3v' + 2t^2v \\
-3ty' &= \phantom{t^4v''} - 3t^3v' - 6t^2v \\
4y &= \phantom{t^4v'' - 3t^3v'} + 4t^2v
\end{aligned}
```

Adding: $t^4v'' + t^3v' + (2 - 6 + 4)t^2v = t^4v'' + t^3v'$. The $v$ terms cancel.

**Reduce.** With $w = v'$ and after dividing by $t^4$:

```math
w' + \frac{1}{t}\,w = 0.
```

This is separable: $\frac{w'}{w} = -\frac{1}{t}$, so $\ln\lvert w\rvert = -\ln t + K$ and $w = \frac{k}{t}$.

**Integrate.** Take $k = 1$: $`v = \int \frac{1}{t}\,dt = \ln t`$ (dropping the constant). So

```math
y_2 = t^2\ln t.
```

**Is it independent?** $W[t^2, t^2\ln t] = t^2(2t\ln t + t) - 2t\cdot t^2\ln t = t^3 \ne 0$ for $t > 0$. ✓

**(b)** $y = c_1t^2 + c_2t^2\ln t$, so $y' = 2c_1t + c_2(2t\ln t + t)$. At $t = 1$ (where $\ln 1 = 0$):

```math
c_1 = 2, \qquad 2c_1 + c_2 = 3 \;\Rightarrow\; c_2 = -1.
```

```math
y = 2t^2 - t^2\ln t.
```

![Two panels for Example 11.2 on 0 < t ≤ 3. Left: the solid curve y1 = t^2 rises from 0; the dashed curve y2 = t^2 ln t dips slightly below zero for t < 1, then rises faster and crosses y1 near t = e. Right: the ratio v = y2/y1 = ln t, which rises from very negative values through 0 at t = 1. A dotted horizontal line at v = 1 is labeled "a constant ratio would mean a multiple of y1".](../../assets/figures/ch11-ratio.svg)

The ratio $v = y_2/y_1$ is exactly the function we solved for. If it were constant, $y_2$ would be a multiple of $y_1$, and nothing new.

### Example 11.3: an equation that isn't an Euler equation

Given that $y_1 = e^{2t}$ solves

```math
(2t - 1)\,y'' - 4t\,y' + 4y = 0, \qquad t > \tfrac{1}{2},
```

find a second solution.

**Check.** $`(2t - 1)(4e^{2t}) - 4t(2e^{2t}) + 4e^{2t} = (8t - 4 - 8t + 4)\,e^{2t} = 0`$ ✓.

**Substitute** $y = ve^{2t}$, with $y' = (v' + 2v)e^{2t}$ and $y'' = (v'' + 4v' + 4v)e^{2t}$. Divide by $e^{2t}$:

```math
(2t - 1)(v'' + 4v' + 4v) - 4t(v' + 2v) + 4v.
```

**Collect.**
- $v''$: $(2t - 1)$.
- $v'$: $4(2t - 1) - 4t = 4t - 4$.
- $v$: $4(2t - 1) - 8t + 4 = 0$ ✓.

So $`(2t - 1)\,v'' + (4t - 4)\,v' = 0`$.

**Reduce.** With $w = v'$:

```math
\frac{w'}{w} = -\frac{4t - 4}{2t - 1}.
```

Split the fraction: $4t - 4 = 2(2t - 1) - 2$, so

```math
-\frac{4t - 4}{2t - 1} = -2 + \frac{2}{2t - 1}.
```

Integrate: $\ln\lvert w\rvert = -2t + \ln(2t - 1) + K$, so $`w = (2t - 1)\,e^{-2t}`$ (taking $e^K = 1$).

**Integrate $w$** by parts, with $u = 2t - 1$ and $`dv = e^{-2t}\,dt`$:

```math
v = \int (2t - 1)\,e^{-2t}\,dt = -\frac{(2t - 1)\,e^{-2t}}{2} + \int e^{-2t}\,dt = -\frac{(2t - 1)\,e^{-2t}}{2} - \frac{e^{-2t}}{2} = -t\,e^{-2t}.
```

**Second solution.** $`y_2 = v\,y_1 = -te^{-2t}\cdot e^{2t} = -t`$. Drop the sign:

```math
y_2 = t, \qquad y = c_1e^{2t} + c_2t.
```

**Check.** $(2t - 1)(0) - 4t(1) + 4t = 0$ ✓. The exponentials cancel completely, and the second solution turns out to be a plain polynomial, which would have been hard to guess.

## 11.4 A shortcut formula

Divide the reduced equation $y_1v'' + (2y_1' + py_1)v' = 0$ by $y_1$, with $w = v'$:

```math
w' + \left(\frac{2y_1'}{y_1} + p\right)w = 0.
```

This is separable. $`\int \frac{2y_1'}{y_1}\,dt = 2\ln\lvert y_1\rvert = \ln y_1^2`$, so $`\ln\lvert w\rvert = -\ln y_1^2 - \int p\,dt + K`$, and

> [!IMPORTANT]
> ```math
> v' = \frac{e^{-\int p(t)\,dt}}{y_1^2}, \qquad y_2 = y_1\int \frac{e^{-\int p(t)\,dt}}{y_1^2}\,dt.
> ```
> Here $p$ is the coefficient of $y'$ in **standard form** $y'' + p(t)y' + q(t)y = 0$.

### Example 11.4: Example 11.3 again, with the formula

**Standard form.** Divide by $2t - 1$:

```math
p(t) = -\frac{4t}{2t - 1} = -2 - \frac{2}{2t - 1}.
```

(Same split as before: $4t = 2(2t - 1) + 2$.)

**Exponent.** $`-\int p\,dt = 2t + \ln(2t - 1)`$, so $`e^{-\int p\,dt} = (2t - 1)\,e^{2t}`$.

**Formula.**

```math
v' = \frac{(2t - 1)\,e^{2t}}{\big(e^{2t}\big)^2} = (2t - 1)\,e^{-2t},
```

the same $w$ as in Example 11.3. From here, integrate as before.

**Connection with Abel.** The formula says $`y_1^2v' = e^{-\int p\,dt}`$. And $y_1^2v'$ is exactly the Wronskian of $y_1$ and $vy_1$:

```math
W[y_1, vy_1] = y_1(v'y_1 + vy_1') - y_1'(vy_1) = y_1^2\,v'.
```

So the formula is Abel's theorem from [Chapter 10](10-wronskian.md#105-abels-theorem) with $C = 1$. In particular $W \ne 0$, so **the $y_2$ from reduction of order is always independent of $y_1$**.

> [!TIP]
> **Formula or substitution?** The formula is faster when $`\int p\,dt`$ is easy. The substitution is safer when you're unsure of the formula, and it has the built-in "$v$ terms cancel" check. On an exam, show whichever your instructor expects; when in doubt, substitute.

---

## Common mistakes

1. **Using $p$ from the original equation in the formula** instead of from standard form. For $t^2y'' - 3ty' + 4y = 0$, $p = -\frac{3}{t}$, not $-3t$ (P11.C3).
2. **Product rule errors in $y''$.** It's $v''y_1 + 2v'y_1' + vy_1''$, with a **2** in the middle term.
3. **Stopping at $v$ or $w$.** The second solution is $`y_2 = v\,y_1`$, not $v$.
4. **Keeping the constants** from integrating, and then writing a "general solution" with four constants. Drop them in $v$, then write $y = c_1y_1 + c_2y_2$.
5. **Not noticing that the $v$ terms failed to cancel.** If they don't, stop and recheck $y_1$ and your derivatives.
6. **Forgetting the absolute value** in $\int \frac{dt}{t} = \ln\lvert t\rvert$ when the interval is $t < 0$.

## Special cases worth knowing

- **Constant coefficients, repeated root $r$:** the reduced equation is $v'' = 0$, so $y_2 = te^{rt}$ (Example 11.1, P11.D3).
- **Euler equations $t^2y'' + bty' + cy = 0$ with a repeated exponent $r$:** $y_1 = t^r$ and $y_2 = t^r\ln t$ (Example 11.2, P11.B3, P11.C1).
- **No $y'$ term ($p = 0$):** the formula becomes $v' = \frac{1}{y_1^2}$. For example, $y_1 = \sin 2t$ for $y'' + 4y = 0$ gives $v = -\frac{1}{2}\cot 2t$ and $y_2 = -\frac{1}{2}\cos 2t$ (P11.B4).
- **Answers that simplify a lot:** Example 11.3 started with exponentials and ended with $y_2 = t$. Always simplify $`v\,y_1`$ before writing the general solution.

## Exam strategy

- **Write the substitution and its derivatives first:** $y = vy_1$, $y'$, $y''$. Most errors happen here.
- **Collect by $v''$, $v'$, $v$** in a small table or in aligned lines. Confirm the $v$ column sums to zero before going on.
- **Name $w = v'$** and say which first-order method you're using (separable or integrating factor).
- **Finish with $y_2 = vy_1$, simplified, and the general solution** $y = c_1y_1 + c_2y_2$. If there's time, check $y_2$ in the original equation.

## Summary

- Know $y_1$? Try $`y = v\,y_1`$. The $v$ terms cancel, leaving $y_1v'' + (2y_1' + py_1)v' = 0$.
- With $w = v'$ it's first order: solve, integrate, drop constants, and set $y_2 = vy_1$.
- Shortcut (standard form): $`v' = e^{-\int p\,dt}/y_1^2`$. This is Abel's formula for $W[y_1, y_2]$, so $y_2$ is always independent of $y_1$.
- For a repeated root, the reduced equation is $v'' = 0$, which is where $te^{rt}$ comes from.

## Practice

Problems sorted by difficulty: [practice/2-second-order/11-reduction-of-order.md](../../practice/2-second-order/11-reduction-of-order.md)
Full solutions: [solutions/2-second-order/11-reduction-of-order.md](../../solutions/2-second-order/11-reduction-of-order.md)

---

[Chapter index](../README.md) · Previous: [10 The Wronskian and Fundamental Sets](10-wronskian.md) · Next: [12 Undetermined Coefficients](12-undetermined-coefficients.md)
