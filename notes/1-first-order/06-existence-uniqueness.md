# 06 · Existence and Uniqueness

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 03](03-separable-equations.md) and [Chapter 04](04-linear-equations.md) (you'll compare what these theorems predict with actual solutions). Partial derivatives from Calculus III, just $\partial f/\partial y$.
>
> **After this chapter you can:**
> - find the interval on which a linear IVP's solution is guaranteed to exist, **without solving it**;
> - apply the nonlinear theorem and write a complete justification;
> - explain why solution curves can't cross, and use that to trap solutions between equilibria;
> - recognize when uniqueness can fail, and why nonlinear solutions can blow up at times that depend on the initial value.

---

## The idea in one paragraph

Before spending ten minutes solving an IVP, it's worth knowing two things: **does a solution exist, and is there only one?** For most equations in this course the answer is yes, and two theorems tell you exactly when. The linear theorem is strong: it hands you the whole interval where the solution lives, just by looking at where the coefficients are continuous. The nonlinear theorem is weaker: it guarantees a unique solution only on *some* small interval around the starting time, because nonlinear solutions can blow up at times you can't see in the equation. Knowing the difference explains most of the surprising behavior you've met in Chapters 01–05.

## When to use this chapter

- A problem says "**without solving**, find the interval on which the solution exists" or "explain why a unique solution exists".
- You want to know if a solution curve can cross another one (for example, an equilibrium).
- A separable solution blows up and you want to know why the equation didn't warn you.

---

## 6.1 Linear equations: the interval comes for free

> [!IMPORTANT]
> **Theorem (linear).** If $p(t)$ and $g(t)$ are continuous on an open interval $(\alpha, \beta)$ containing $t_0$, then the IVP
> ```math
> y' + p(t)\,y = g(t), \qquad y(t_0) = y_0
> ```
> has **exactly one** solution, and it is defined on the **whole** interval $(\alpha, \beta)$.

Take the largest such interval and you have the interval of existence, found without solving anything. The integrating-factor formula from Chapter 04 is the proof: every step makes sense wherever $p$ and $g$ are continuous.

### A template for the linear case

1. **Standard form.** Divide by the coefficient of $y'$; write down $p(t)$ and $g(t)$.
2. **Where are $p$ and $g$ continuous?** List every point where either one fails: zeros of denominators, logs of nonpositive numbers, square roots of negatives, points where $\tan$ is undefined. Mark them on a number line.
3. **Choose the interval.** It's the largest open interval containing $t_0$ that avoids all those points.
4. **Conclude** in one sentence: "By the existence and uniqueness theorem for linear equations, the IVP has a unique solution on $(\alpha, \beta)$."

### Example 6.1: one equation, three answers

Without solving, find the interval of existence for

```math
(t^2 - 4)\,y' + e^{t}y = \ln(5 - t)
```

with each initial condition: (a) $y(0) = 7$, (b) $y(3) = 1$, (c) $y(-3) = 0$.

**Step 1: standard form.** Divide by $t^2 - 4$:

```math
p(t) = \frac{e^{t}}{t^2 - 4}, \qquad g(t) = \frac{\ln(5 - t)}{t^2 - 4}.
```

**Step 2: where things break.**
- $t^2 - 4 = 0$ at $t = \pm 2$: both $p$ and $g$ are undefined there.
- $\ln(5 - t)$ needs $5 - t > 0$, i.e. $t < 5$.
- $e^t$ is continuous everywhere.

So $p$ and $g$ are both continuous on $(-\infty, -2)$, $(-2, 2)$, and $(2, 5)$.

**Step 3: pick the piece containing $t_0$.**
- (a) $t_0 = 0$: **$(-2, 2)$**.
- (b) $t_0 = 3$: **$(2, 5)$**.
- (c) $t_0 = -3$: **$(-\infty, -2)$**.

**Step 4.** In each case the linear theorem guarantees a unique solution on that interval.

> [!NOTE]
> The theorem gives an interval on which the solution is **guaranteed**. The actual solution sometimes extends further (Practice P06.C3), but it can't be shorter.

## 6.2 Nonlinear equations: a smaller promise

> [!IMPORTANT]
> **Theorem (nonlinear).** Consider $y' = f(t, y)$, $y(t_0) = y_0$. If $f$ and $\dfrac{\partial f}{\partial y}$ are continuous on an open rectangle $(\alpha, \beta) \times (\gamma, \delta)$ containing $(t_0, y_0)$, then there is **some** interval $(t_0 - h, t_0 + h)$, with $h > 0$, on which the IVP has exactly one solution.

Notice what changed:
- The conditions are on $f$ and $\partial f/\partial y$, functions of **two** variables, so you look at a region of the $ty$-plane, not just the $t$-axis.
- The conclusion only promises **some** interval around $t_0$, possibly very short. The theorem doesn't say how big $h$ is.

### A template for the nonlinear case

1. **Write $f(t, y)$** and compute $\dfrac{\partial f}{\partial y}$.
2. **Where are $f$ and $\partial f/\partial y$ both continuous?** Describe that region of the plane ("everywhere except the line $y = t$", "the quarter-plane $t > 0$, $y > 0$").
3. **Choose an open rectangle** inside that region that contains $(t_0, y_0)$, and write it out: $(\alpha, \beta) \times (\gamma, \delta)$.
4. **Conclude** precisely: "Since $f$ and $f_y$ are continuous on this rectangle, which contains $(t_0, y_0)$, the theorem guarantees a unique solution on some interval $(t_0 - h, t_0 + h)$."

### Example 6.2: using the theorem when you can't solve

Explain why $y' = \ln t + \sqrt{y}$, $y(1) = 4$, has a unique solution near $t = 1$.

**Step 1.** $f(t, y) = \ln t + \sqrt{y}$, so $\dfrac{\partial f}{\partial y} = \dfrac{1}{2\sqrt{y}}$.

**Step 2.** $\ln t$ needs $t > 0$. $\sqrt{y}$ needs $y \ge 0$, and $\frac{1}{2\sqrt y}$ needs $y > 0$. So $f$ and $f_y$ are both continuous on the quarter-plane $t > 0$, $y > 0$.

**Step 3.** Take the rectangle $(0, \infty) \times (0, \infty)$. It contains $(1, 4)$.

**Step 4.** By the nonlinear existence and uniqueness theorem, the IVP has exactly one solution on some interval $(1 - h, 1 + h)$, $h > 0$.

This equation isn't separable or linear, so we can't solve it by hand, yet we still know a unique solution exists. That's the theorem's main value.

## 6.3 Why the nonlinear interval can be short

### Example 6.3: blow-up time depends on where you start

Solve $y' = e^{t}y^2$, $y(0) = y_0$, and find the interval of existence for different $y_0$.

**What the theorem says.** $f = e^ty^2$ and $f_y = 2e^ty$ are continuous **everywhere**. So for every $y_0$ there's a unique solution near $t = 0$. But the theorem doesn't say for how long.

**Solve (separable).** For $y_0 \ne 0$: $\frac{y'}{y^2} = e^t$, so $-\frac{1}{y} = e^t + C$, and $C = -1 - \frac{1}{y_0}$. Rearranging:

```math
y(t) = \frac{y_0}{y_0 + 1 - y_0e^{t}}.
```

**Where does the denominator vanish?** At $e^{t} = 1 + \frac{1}{y_0}$.

| Initial value | Blow-up time | Interval of existence |
|---|---|---|
| $y_0 > 0$ | $`t^* = \ln\!\left(1 + \frac{1}{y_0}\right) > 0`$ | $`(-\infty, t^*)`$ |
| $-1 \le y_0 < 0$ | none ($1 + \frac{1}{y_0} \le 0$) | $(-\infty, \infty)$ |
| $y_0 < -1$ | $`t^* = \ln\!\left(1 + \frac{1}{y_0}\right) < 0`$ | $`(t^*, \infty)`$ |
| $y_0 = 0$ | none ($y \equiv 0$) | $(-\infty, \infty)$ |

![Solutions of y′ = e^t y² starting at y(0) = 2 (solid), 1 (dashed), and 1/2 (dotted). Each rises and shoots up to infinity at a vertical dotted line marking its blow-up time t* = ln(1 + 1/y₀): about 0.41, 0.69, and 1.10. The larger the starting value, the earlier the blow-up. A dashed curve starting at y(0) = −1/2 stays negative, approaching 0, and exists for all t.](../../assets/figures/ch06-blowup.svg)

Nothing about the equation's formula changes at $t = 0.41$ or $t = 1.10$. The blow-up comes from the solution's own growth: $y^2$ feeds on itself. This is why the nonlinear theorem can only promise *some* interval.

**Compare with linear equations**, where the interval depends only on where $p$ and $g$ are continuous, never on $y_0$.

| | Linear | Nonlinear |
|---|---|---|
| Check | $p(t)$, $g(t)$ continuous | $f(t,y)$, $f_y(t,y)$ continuous |
| Guaranteed interval | the whole interval of continuity | some $(t_0 - h, t_0 + h)$ |
| Can depend on $y_0$? | no | yes |
| Blow-up at points where the equation looks fine? | no | yes |

## 6.4 When uniqueness fails

### Example 6.4: infinitely many solutions

Find all solutions of $y' = 3y^{2/3}$, $y(0) = 0$, defined for $t \ge 0$.

**Check the theorem.** $f = 3y^{2/3}$ is continuous everywhere, but $f_y = 2y^{-1/3}$ is **undefined at $y = 0$**. So no rectangle around $(0, 0)$ satisfies the hypothesis, and the theorem says nothing.

**There really are many solutions.**
- $y \equiv 0$ works: $0 = 3\cdot 0$ ✓.
- $y = t^3$ works: $y' = 3t^2$ and $3(t^3)^{2/3} = 3t^2$ ✓.
- For any $c \ge 0$, "stay at 0 until $t = c$, then follow $(t - c)^3$" works too:

```math
y(t) = \begin{cases} 0, & 0 \le t < c,\\ (t - c)^3, & t \ge c. \end{cases}
```

The two pieces join smoothly at $t = c$, where both have value 0 and slope 0.

![Several solutions of y′ = 3y^(2/3), all passing through the origin: the zero solution (dashed), y = t³, y = (t − 0.6)³, and y = (t − 1.2)³ (each zero until it starts to rise). They all satisfy the same initial condition y(0) = 0.](../../assets/figures/ch06-nonuniqueness.svg)

So this IVP has infinitely many solutions. The physical meaning: a system described by this equation could sit at rest for any amount of time and then start moving on its own, which tells you the model is missing something.

> [!WARNING]
> "The theorem doesn't apply" is **not** the same as "the solution isn't unique". It only means the theorem gives no guarantee. For $y' = |y|$, $y(0) = 0$, the hypothesis fails (since $|y|$ isn't differentiable at 0), but the solution $y \equiv 0$ is still unique (Practice P06.D1).

## 6.5 Solution curves can't cross

**Consequence of uniqueness.** If two solution curves met at a point $(t_1, y_1)$, both would solve the IVP with $y(t_1) = y_1$. Wherever the theorem applies, that's impossible. So:

> Where the theorem's hypotheses hold, **solution curves never cross or touch.**

**A powerful use: trapping.** Equilibrium solutions are solution curves too. If $y \equiv 1$ and $y \equiv 4$ are both solutions, a solution starting between them **stays between them forever**, without being solved. (Practice P06.C4; you saw this in Chapter 03's Example 3.4.)

---

## Common mistakes

1. **Using the linear theorem on a nonlinear equation,** or vice versa. Classify first (Chapter 01).
2. **Not putting the equation in standard form** before reading off $p$ and $g$. The zeros of the leading coefficient are exactly the trouble points.
3. **Forgetting domain restrictions** like $\ln$, $\sqrt{\ }$, and $\tan$, not just zero denominators.
4. **Giving a union of intervals,** or an interval that doesn't contain $t_0$.
5. **Closed intervals.** The theorems use **open** intervals. Write $(-2, 2)$, not $[-2, 2]$.
6. **Claiming the nonlinear theorem gives the whole rectangle's $t$-range.** It only promises *some* interval around $t_0$.
7. **Checking $f_t$ instead of $f_y$.** The nonlinear theorem needs the partial derivative with respect to $y$.
8. **Concluding "no unique solution"** from "the hypotheses fail".

## Special cases worth knowing

- **Coefficients continuous everywhere** (constant coefficients, polynomials, $e^t$, $\sin t$): linear IVPs have solutions on $(-\infty, \infty)$.
- **Equilibria and uniqueness:** if $f(y_0) = 0$ and $f'$ is continuous, the solution starting at $y_0$ is the equilibrium and nothing else. Solutions can approach equilibria but never reach them in finite time.
- **The theorem only describes the starting point's neighborhood.** A solution can leave the nice region later (for example, reach $y = 0$ in Example 6.2), and the theorem says nothing about what happens then.
- **Blow-up is a nonlinear phenomenon.** A linear equation's solution can only blow up where $p$ or $g$ does.

## Exam strategy

- **Linear "without solving" questions:** write the standard form, list the bad points, draw a number line with $t_0$ marked, and box the interval. Graders look for all three.
- **Nonlinear justification:** write the four template lines, and actually name a rectangle with numbers. "Some rectangle" is weaker than $(0, 2) \times (1, 5)$.
- **Say what the theorem guarantees, and no more.** "Unique solution on $(-2, 2)$" for linear; "unique solution on some interval around $t_0$" for nonlinear.
- **For trapping arguments,** name the equilibria and cite uniqueness: "solutions can't cross the equilibrium solutions."

## Summary

- **Linear:** $p$, $g$ continuous on $(\alpha, \beta) \ni t_0$ gives a unique solution on all of $(\alpha, \beta)$. Find it by listing where $p$ or $g$ fails and taking the piece containing $t_0$.
- **Nonlinear:** $f$, $f_y$ continuous on a rectangle containing $(t_0, y_0)$ gives a unique solution on some $(t_0 - h, t_0 + h)$.
- Nonlinear solutions can blow up at times that depend on $y_0$, even when $f$ is continuous everywhere.
- If the hypotheses fail, uniqueness *may* fail (for $y' = 3y^{2/3}$ it does), but it doesn't have to.
- Uniqueness means solution curves can't cross, which traps solutions between equilibria.

## Practice

Problems sorted by difficulty: [practice/1-first-order/06-existence-uniqueness.md](../../practice/1-first-order/06-existence-uniqueness.md)
Full solutions: [solutions/1-first-order/06-existence-uniqueness.md](../../solutions/1-first-order/06-existence-uniqueness.md)

---

[Chapter index](../README.md) · Previous: [05 Modeling](05-modeling.md) · Next: [07 Autonomous Equations and Phase Lines](07-autonomous-equations.md)
