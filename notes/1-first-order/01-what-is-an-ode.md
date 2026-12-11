# 01 · What an ODE Is

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** derivatives and basic integration from Calculus I. That's all.
>
> **After this chapter you can:**
> - read a model and name its independent variable, dependent variable, and parameters;
> - check whether a given function solves an ODE, and on what interval;
> - tell a general solution from a particular solution, and use an initial condition to pick one;
> - classify an ODE by order, linearity, homogeneity, and whether it's autonomous;
> - solve the three simplest ODEs: $y' = f(t)$, $y' = ky$, and $y' = ay - b$.

---

## The idea in one paragraph

Most laws of nature describe **how fast things change**, not what they are. "A drug leaves the bloodstream at a rate proportional to how much is there." "A hot object cools at a rate proportional to its temperature difference with the room." Each sentence is an equation involving an unknown *function* and its *derivative*: a **differential equation**. Solving it means finding the function. This chapter sets up the vocabulary for the whole course: what counts as a solution, why there are usually infinitely many, how one condition picks out the one you want, and how to sort equations into types so you know which method to use later.

## When to use this chapter

This chapter is the foundation, so you'll use it everywhere. In particular:
- **Before solving anything:** classify the equation (Section 1.4). The type decides the method.
- **After solving anything:** substitute your answer back in (Section 1.2). That's the single most reliable check in the course.

---

## 1.1 Equations whose unknown is a function

### Example 1.1: reading a model

A patient receives a drug through an IV at a constant rate of 5 mg per hour, and the body clears the drug at a rate proportional to the amount present, with proportionality constant $0.25$ per hour. Let $A(t)$ be the amount of drug in the body (mg) at time $t$ (hours).

"Rate of change = rate in − rate out" gives

```math
\frac{dA}{dt} = 5 - 0.25A.
```

Before doing anything else, name the pieces:

| Piece | Here | Meaning |
|---|---|---|
| **Independent variable** | $t$ (hours) | what everything depends on, usually time |
| **Dependent variable** | $A$ (mg) | the unknown function we want, $A(t)$ |
| **Parameters** | $5$ (mg/h), $0.25$ (1/h) | fixed numbers given by the problem |

Units are a free check: every term in the equation must have the same units. Here $\frac{dA}{dt}$ is in mg/h, $5$ is in mg/h, and $0.25A$ is in $\frac{1}{\text{h}}\cdot\text{mg} = \text{mg/h}$ ✓.

> [!IMPORTANT]
> An **ordinary differential equation (ODE)** is an equation involving an unknown function of **one** variable and some of its derivatives. If the unknown depends on two or more variables and partial derivatives appear, it's a **partial differential equation (PDE)**. This course is about ODEs.

We'll usually write an ODE in **standard form**, solved for the highest derivative:

```math
y' = f(t, y), \qquad y'' = f(t, y, y'), \qquad \ldots
```

Notation: $y'$, $\frac{dy}{dt}$, and $\dot y$ all mean the derivative of $y$ with respect to $t$. When a problem writes just $y' = 2y$, the independent variable is understood (usually $t$, sometimes $x$).

## 1.2 What counts as a solution

> [!IMPORTANT]
> A **solution** of an ODE on an interval $(\alpha, \beta)$ is a function $y(t)$ that
> 1. has all the derivatives that appear in the equation, at every $t$ in $(\alpha, \beta)$, and
> 2. makes the equation true at every $t$ in $(\alpha, \beta)$.

**Checking a proposed solution is easy, and you should always do it.** Compute the derivatives, substitute, and simplify. If you get a true statement for every $t$, it's a solution.

### Example 1.2: checking by substitution

Show that $y = 3e^{2t} - e^{-t}$ solves $y'' - y' - 2y = 0$.

**Solution.** Differentiate twice:

```math
y' = 6e^{2t} + e^{-t}, \qquad y'' = 12e^{2t} - e^{-t}.
```

Substitute, and group the $e^{2t}$ terms and the $e^{-t}$ terms:

```math
\begin{aligned}
y'' - y' - 2y &= \big(12e^{2t} - e^{-t}\big) - \big(6e^{2t} + e^{-t}\big) - 2\big(3e^{2t} - e^{-t}\big)\\
&= (12 - 6 - 6)\,e^{2t} + (-1 - 1 + 2)\,e^{-t} = 0. \;✓
\end{aligned}
```

It holds for every $t$, so $y$ is a solution on $(-\infty, \infty)$.

### Solutions live on one interval

The word "interval" in the definition matters. A formula can make sense on several separate pieces of the $t$-axis, but a solution is only allowed to live on **one** of them.

### Example 1.3: a formula that breaks

Show that $y = \dfrac{1}{1-t}$ solves $y' = y^2$, and decide where it's a solution if we also require $y(0) = 1$.

**Solution.** $y = (1 - t)^{-1}$, so by the chain rule $y' = -(1-t)^{-2}\cdot(-1) = \dfrac{1}{(1-t)^2} = y^2$ ✓.

The formula is undefined at $t = 1$, so it splits into two pieces: $(-\infty, 1)$ and $(1, \infty)$. Each piece separately is a solution. They can't be glued together into one solution, because a solution has to be defined (and differentiable) on a single interval, and no interval containing both sides avoids $t = 1$.

The condition $y(0) = 1$ involves $t = 0$, which lies in $(-\infty, 1)$. So the solution of that problem is $y = \frac{1}{1-t}$ **on $(-\infty, 1)$**, and it shoots up to $+\infty$ as $t \to 1^-$.

![Graph of y = 1/(1 − t). On the left of the dotted line t = 1, the solid curve passes through (0, 1) and rises steeply to +∞ as t approaches 1; it is labeled "solution of the IVP y(0) = 1: lives on (−∞, 1)". On the right, a dashed curve comes up from −∞ just after t = 1 and approaches 0; it is labeled "a different solution, on (1, ∞)".](../../assets/figures/ch01-one-interval.svg)

Notice that nothing in the equation $y' = y^2$ "looks" dangerous at $t = 1$. The blow-up comes from the solution, not the equation. That's typical of nonlinear equations, and [Chapter 06](06-existence-uniqueness.md) explains how to predict it.

## 1.3 General solutions, particular solutions, and IVPs

An ODE usually has infinitely many solutions. Integrating introduces a constant, and each value of the constant gives a different solution.

- The **general solution** is the whole family, written with arbitrary constants.
- A **particular solution** is one member, with specific values for the constants.
- An **initial value problem (IVP)** is an ODE together with **initial conditions** like $y(t_0) = y_0$ that pick out one particular solution. A first-order ODE needs one condition; a second-order ODE needs two ($y(t_0)$ and $y'(t_0)$).

### Example 1.4: guessing a solution shape

For which numbers $r$ is $y = e^{rt}$ a solution of $y'' + y' - 6y = 0$?

**Solution.** With $y = e^{rt}$, we have $y' = re^{rt}$ and $y'' = r^2e^{rt}$. Substitute:

```math
r^2e^{rt} + re^{rt} - 6e^{rt} = (r^2 + r - 6)\,e^{rt} = 0.
```

Since $e^{rt}$ is never zero, we need $r^2 + r - 6 = (r + 3)(r - 2) = 0$, so $r = 2$ or $r = -3$. Both $e^{2t}$ and $e^{-3t}$ are solutions. (This trick of turning an ODE into an equation for a number is the main idea of [Chapter 09](../2-second-order/09-constant-coefficients.md).)

### The simplest ODEs: just integrate

If the right side doesn't involve $y$ at all, $y' = f(t)$, then $y$ is an antiderivative of $f$:

```math
y(t) = \int f(t)\,dt + C.
```

### Example 1.5: an IVP by integration

Solve $y' = 6t^2 - 4$, $y(1) = 3$.

**Solution.** Integrate: $y = 2t^3 - 4t + C$. Use the condition at $t = 1$:

```math
3 = y(1) = 2(1)^3 - 4(1) + C = -2 + C \quad\Longrightarrow\quad C = 5.
```

So $y = 2t^3 - 4t + 5$. **Check:** $y' = 6t^2 - 4$ ✓ and $y(1) = 2 - 4 + 5 = 3$ ✓.

### Example 1.6: exponential growth and decay

Find the general solution of $y' = ky$, where $k$ is a constant. Then solve $y' = -0.2y$, $y(0) = 50$.

**Solution.** First, $y \equiv 0$ is a solution (both sides are 0). Otherwise, divide by $y$:

```math
\frac{1}{y}\frac{dy}{dt} = k.
```

The left side is the derivative of $\ln|y|$ (chain rule), so integrating both sides with respect to $t$ gives

```math
\ln|y| = kt + C_1 \quad\Longrightarrow\quad |y| = e^{C_1}e^{kt} \quad\Longrightarrow\quad y = \pm e^{C_1}e^{kt}.
```

The constant $\pm e^{C_1}$ can be any **nonzero** number. Including the solution $y \equiv 0$ fills in the missing value, so

```math
y(t) = Ce^{kt}, \qquad C \text{ any real constant}.
```

For the IVP: $y(0) = Ce^0 = C = 50$, so $y = 50e^{-0.2t}$. With $k < 0$ the solution decays toward 0. With $k > 0$ it would grow exponentially.

> [!NOTE]
> The step "divide by $y$" quietly assumes $y \ne 0$. That's why we checked $y \equiv 0$ separately. Forgetting such solutions is a common mistake, and it comes back in separable equations (Chapter 03).

### Example 1.7: the equation y' = ay − b

Solve $y' = 2y - 6$, $y(0) = 1$. Then find the general formula for $y' = ay - b$ with $a \ne 0$.

**Step 1: find the equilibrium.** A constant solution $y \equiv c$ has $y' = 0$, so $0 = 2c - 6$ and $c = 3$. Check: $y \equiv 3$ gives $0 = 6 - 6$ ✓.

**Step 2: shift to the equilibrium.** Write the equation as $y' = 2(y - 3)$, and let $w = y - 3$. Then $w' = y'$, so $w' = 2w$. That's Example 1.6 with $k = 2$: $w = Ce^{2t}$. So

```math
y = 3 + Ce^{2t}.
```

**Step 3: use the initial condition.** $1 = y(0) = 3 + C$, so $C = -2$:

```math
y(t) = 3 - 2e^{2t}.
```

**Check:** $y' = -4e^{2t}$, and $2y - 6 = 6 - 4e^{2t} - 6 = -4e^{2t}$ ✓. $y(0) = 1$ ✓.

![The family y = 3 + Ce^(2t) for several values of C, plotted for −2 ≤ t ≤ 1. Every curve approaches the dashed horizontal line y = 3 (the equilibrium, C = 0) as t goes to −∞. Curves with C > 0 bend upward away from it; curves with C < 0 bend downward. One curve, through the dot at (0, 1), is drawn thicker and labeled as the particular solution with C = −2.](../../assets/figures/ch01-solution-family.svg)

**The general formula.** The same steps work for any $a \ne 0$. The equilibrium is $y = b/a$, and

```math
y(t) = \frac{b}{a} + \left(y_0 - \frac{b}{a}\right)e^{at}, \qquad y(0) = y_0.
```

Read it as: start at $y_0$, and the gap $y_0 - \frac{b}{a}$ from the equilibrium grows (if $a > 0$) or shrinks (if $a < 0$) exponentially. If $a = 0$, the equation is just $y' = -b$, so $y = y_0 - bt$.

## 1.4 Classifying ODEs

Classifying first tells you which methods apply. Here are the labels:

**Order** is the highest derivative that appears. $y'' + y = 0$ is second order. $(y')^3 = y$ is first order: a *power* of $y'$ doesn't raise the order.

**Linear** means the equation can be written as

```math
a_n(t)\,y^{(n)} + \cdots + a_1(t)\,y' + a_0(t)\,y = g(t).
```

In words: $y$ and its derivatives appear only to the first power, are never multiplied together, and never sit inside another function. The coefficients $a_k(t)$ and $g(t)$ can be *any* functions of $t$. Otherwise the equation is **nonlinear**.

**Homogeneous** (for linear equations only) means $g(t) = 0$: every term contains $y$ or one of its derivatives.

**Autonomous** means $t$ doesn't appear explicitly; only $y$ and its derivatives do. For first order, that's $y' = f(y)$.

> [!TIP]
> **Linearity test:** replace $y, y', y'', \ldots$ by symbols and ask whether the equation is "a linear expression in those symbols, plus a function of $t$". Things that make an equation **nonlinear**: $y^2$, $yy'$, $(y')^2$, $\sin y$, $e^y$, $\frac{1}{y}$, $\sqrt{y}$. Things that are **fine**: $t^2y$, $e^ty'$, $`\sin(t)\,y`$, $\frac{1}{t}y$.

### Example 1.8: classify them

| ODE | Order | Linear? | Homogeneous? | Autonomous? |
|---|---|---|---|---|
| (a) $t^2y'' + ty' - y = 0$ | 2 | yes | yes | no ($t$ appears) |
| (b) $y' = y(1 - y)$ | 1 | no ($y^2$) | — | yes |
| (c) $y''' + y = \sin t$ | 3 | yes | no ($g = \sin t$) | no |
| (d) $(y')^2 + y = 1$ | 1 | no ($(y')^2$) | — | yes |
| (e) $y'' + \sin y = 0$ | 2 | no ($\sin y$) | — | yes |
| (f) $y' + e^{t}y = 2$ | 1 | yes | no ($g = 2$) | no |

"Homogeneous" is only defined for linear equations, hence the dashes. A PDE like $\dfrac{\partial u}{\partial t} = \dfrac{\partial^2 u}{\partial x^2}$ isn't an ODE at all.

---

## Common mistakes

1. **"A constant on the right is still homogeneous."** It isn't. $y'' + y = 1$ has $g(t) = 1 \ne 0$, so it's nonhomogeneous.
2. **Mixing up homogeneous and autonomous.** $y' = ty$ is homogeneous but not autonomous. $y' = y + 1$ is autonomous but not homogeneous.
3. **Calling $t^2 y$ nonlinear.** Coefficients can be any functions of $t$. Linearity is only about how $y$ appears.
4. **Confusing order with power.** $(y')^3 = y$ is first order (and nonlinear).
5. **Losing a solution when dividing by $y$.** Check $y \equiv 0$ (or the equilibrium) separately.
6. **Giving a solution on a union of intervals.** Pick the single interval that contains the initial time.
7. **Skipping the check.** Substituting back takes a minute and catches almost every algebra error.

## Special cases worth knowing

- **Equilibrium (constant) solutions** have $y' = 0$. For $y' = f(y)$ they're the roots of $f$. Look for them first; they organize the whole picture ([Chapter 07](07-autonomous-equations.md)).
- **The family $y = Ce^{kt}$** includes $C = 0$. Its constant multiplies, unlike $y = \int f + C$, where it adds.
- **Implicit solutions.** Sometimes the answer is an equation like $t^2 + y^2 = 25$ rather than a formula for $y$. It still counts, on an interval where it defines $y$ as a differentiable function of $t$ (Practice P01.C3, and Chapter 03).

## Exam strategy

- **Name the variables, parameters, and units first** in any word problem. It's often worth points on its own, and it catches mistakes in setting up the equation.
- **Classify before solving.** Write "first order, linear, nonhomogeneous" (or whatever applies) at the top. It tells you which chapter's method to use.
- **Verify every final answer** by substitution, and check the initial condition. If time is short, at least check $y(t_0)$.
- **State the interval** whenever the formula has a point where it breaks.

## Summary

- An ODE relates an unknown function of one variable to its derivatives. Identify the independent variable, the dependent variable, and the parameters.
- A solution must satisfy the equation at every point of **one** interval. Check by substituting.
- The general solution is a family; initial conditions pick a particular solution. First order needs one condition, second order needs two.
- Classify by order, linear/nonlinear, homogeneous (linear only), and autonomous.
- $y' = f(t)$: integrate. $y' = ky$: $y = Ce^{kt}$. $y' = ay - b$: $y = \frac{b}{a} + \left(y_0 - \frac{b}{a}\right)e^{at}$.

## Practice

Problems sorted by difficulty: [practice/1-first-order/01-what-is-an-ode.md](../../practice/1-first-order/01-what-is-an-ode.md)
Full solutions: [solutions/1-first-order/01-what-is-an-ode.md](../../solutions/1-first-order/01-what-is-an-ode.md)

---

[Chapter index](../README.md) · Next: [02 Direction Fields](02-direction-fields.md)
