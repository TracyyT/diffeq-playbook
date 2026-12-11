# 07 · Autonomous Equations and Phase Lines

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 02](02-direction-fields.md) (direction fields), [Chapter 03](03-separable-equations.md) (separable equations, partial fractions), and [Chapter 06](06-existence-uniqueness.md) (solution curves can't cross).
>
> **After this chapter you can:**
> - find the equilibrium solutions of $y' = f(y)$ and draw its phase line;
> - classify each equilibrium as asymptotically stable, unstable, or semi-stable, and justify it;
> - sketch solution curves in the $ty$-plane, including where they change concavity;
> - analyze logistic growth, harvesting, and threshold models without solving them, and solve the logistic equation when needed.

---

## The idea in one paragraph

When the rate of change depends only on the current state, $y' = f(y)$, time plays no special role: a solution starting at height 2 behaves the same whether it starts today or next week. So everything about the equation is captured by **one number line** for $y$, marked with where $f$ is positive (solutions rise), negative (they fall), or zero (they stay put). That picture is the **phase line**. From it you can read off the long-term fate of every solution, decide which equilibria attract and which repel, and sketch accurate graphs, usually without solving anything.

## When to use this chapter

- The equation is **autonomous**: $t$ doesn't appear on the right side. Population models, cooling, logistic growth, harvesting.
- A question asks for equilibria, stability, long-term behavior, or a sketch of solutions for several initial values.
- Solving is possible but messy, and the question is qualitative.

---

## 7.1 Equilibria and the phase line

> [!IMPORTANT]
> For $y' = f(y)$:
> - An **equilibrium** (or critical point) is a number $`y^*`$ with $`f(y^*) = 0`$. The constant function $`y \equiv y^*`$ is then a solution.
> - Where $f(y) > 0$, solutions **increase**; where $f(y) < 0$, they **decrease**.

**Drawing the phase line.**
1. Find all equilibria: solve $f(y) = 0$.
2. Mark them on a vertical $y$-axis.
3. In each gap, test one value of $y$ to get the sign of $f$.
4. Draw an arrow in each gap: **up** where $f > 0$, **down** where $f < 0$.

> [!TIP]
> Sketching the graph of $f(y)$ against $y$ makes step 3 automatic: wherever the graph is above the axis, $f > 0$. Then turn that axis on its side to get the phase line.

### Example 7.1: two equilibria

Draw the phase line for $y' = y^2 - 2y - 3$.

**Step 1.** $y^2 - 2y - 3 = (y - 3)(y + 1) = 0$ at $y = -1$ and $y = 3$.

**Step 3.** Test one point in each gap:

| Region | Test $y$ | $f(y) = (y-3)(y+1)$ | Arrow |
|---|---|---|---|
| $y > 3$ | $4$ | $(1)(5) > 0$ | up |
| $-1 < y < 3$ | $0$ | $(-3)(1) < 0$ | down |
| $y < -1$ | $-2$ | $(-5)(-1) > 0$ | up |

**Reading it.** Near $y = -1$ the arrows point **toward** it from both sides: it attracts. Near $y = 3$ they point **away** on both sides: it repels.

So: a solution starting anywhere below 3 ends up approaching $-1$; a solution starting above 3 increases without bound (in fact it blows up in finite time, like Example 6.3).

## 7.2 Classifying equilibria

> [!IMPORTANT]
> - **Asymptotically stable:** arrows point toward $`y^*`$ from both sides. Nearby solutions approach $`y^*`$ as $t \to \infty$.
> - **Unstable:** arrows point away on at least one side. Some solutions starting arbitrarily close move away.
> - **Semi-stable:** toward on one side, away on the other. (A special kind of unstable.)

**Why arrows tell the whole story.** Solutions can't cross the equilibrium (Chapter 06), and between equilibria they move monotonically in the arrow's direction. A solution trapped between an equilibrium and the direction it's heading must approach that equilibrium.

### The derivative test (a shortcut)

Near an equilibrium, $`f(y) \approx f'(y^*)(y - y^*)`$, because $`f(y^*) = 0`$. So:

- $`f'(y^*) < 0`$: $f$ goes from positive to negative across $`y^*`$, so arrows point inward: **asymptotically stable**.
- $`f'(y^*) > 0`$: arrows point outward: **unstable**.
- $`f'(y^*) = 0`$: **the test says nothing.** Go back to the signs of $f$.

### Example 7.2: the derivative test

For $y' = y^2 - 2y - 3$, $f'(y) = 2y - 2$. Then $f'(-1) = -4 < 0$, so $y = -1$ is asymptotically stable, and $f'(3) = 4 > 0$, so $y = 3$ is unstable. Same answers as the phase line.

### Example 7.3: when the test fails

Classify the equilibria of $y' = (y - 2)^2(y + 1)$.

**Equilibria:** $y = -1$ and $y = 2$.

**Derivative test.** $f'(y) = 2(y-2)(y+1) + (y-2)^2$. At $y = 2$, $f'(2) = 0$, which is inconclusive. Use signs.

| Region | Test $y$ | Sign of $(y-2)^2(y+1)$ | Arrow |
|---|---|---|---|
| $y > 2$ | $3$ | $(+)(+) > 0$ | up |
| $-1 < y < 2$ | $0$ | $(+)(+) > 0$ | up |
| $y < -1$ | $-2$ | $(+)(-) < 0$ | down |

- $y = -1$: below, arrows go down (away); above, arrows go up (away). **Unstable.**
- $y = 2$: below, arrows go up (toward); above, arrows go up (away). **Semi-stable.**

The squared factor $(y - 2)^2$ doesn't change sign, which is exactly why the arrows keep the same direction through $y = 2$.

## 7.3 From the phase line to solution curves

Each arrow on the phase line becomes a family of curves in the $ty$-plane:

- Equilibria are horizontal lines.
- Between equilibria, curves rise or fall monotonically and approach the equilibria above or below them, never crossing.
- Every curve is a horizontal **shift** of every other curve in the same gap (since $f$ doesn't depend on $t$).

**Concavity.** Differentiate $y' = f(y)$ with the chain rule:

```math
y'' = f'(y)\,y' = f'(y)\,f(y).
```

So solution curves **change concavity** where $f'(y) = 0$, the heights where the graph of $f$ has a peak or a valley. Those are the inflection points of the solution curves.

## 7.4 Population models

### Example 7.4: harvesting creates a threshold

A fish population, in thousands, grows logistically and is harvested at a constant 3 thousand per year:

```math
P' = P(4 - P) - 3.
```

**Equilibria.** $P(4 - P) - 3 = -P^2 + 4P - 3 = -(P - 1)(P - 3) = 0$ at $P = 1$ and $P = 3$.

**Signs.** The graph of $f$ is a downward parabola, positive between its roots: $f > 0$ for $1 < P < 3$, negative outside. So $P = 3$ is asymptotically stable and $P = 1$ is unstable.

![Left: the phase line for P′ = P(4 − P) − 3, with a filled dot at P = 3 labeled "stable" (arrows from above and below point to it) and an open dot at P = 1 labeled "unstable" (arrows point away from it, upward toward 3 and downward toward 0). Right: solution curves in the tP-plane. Curves starting above 1 all approach the dashed line P = 3. Curves starting below the dashed line P = 1 fall and hit zero in finite time.](../../assets/figures/ch07-phase-line.svg)

**What it means.**
- If the population starts above 1 thousand, it settles at 3 thousand.
- If it starts below 1 thousand, harvesting outpaces reproduction and the population collapses, reaching zero **in finite time** (the model stops there).

The unstable equilibrium is a **threshold**: a population just above it recovers; just below it, it's doomed.

**How much harvesting is too much?** With harvest rate $h$, equilibria solve $P(4 - P) = h$. The left side is at most 4 (at $P = 2$), so for $h > 4$ there are **no** equilibria and every population collapses. At $h = 4$ the two equilibria merge into one semi-stable point at $P = 2$ (Practice P07.B4). This sudden change in behavior as a parameter crosses a critical value is called a **bifurcation**.

### Example 7.5: solving the logistic equation

Solve $y' = 2y\left(1 - \dfrac{y}{5}\right)$, $y(0) = 1$, and find when the solution grows fastest.

**Qualitatively first.** Equilibria at $y = 0$ (unstable) and $y = 5$ (asymptotically stable). The value $K = 5$ is the **carrying capacity**: every positive solution approaches it.

**Solve (separable, Chapter 03).** Write $2y\left(1 - \frac{y}{5}\right) = \frac{2}{5}y(5 - y)$, and use partial fractions:

```math
\frac{5}{y(5 - y)} = \frac{1}{y} + \frac{1}{5 - y}
\quad\Longrightarrow\quad
\ln\left|\frac{y}{5 - y}\right| = 2t + C.
```

At $t = 0$: $\ln\frac{1}{4} = C$. So $\frac{y}{5 - y} = \frac{1}{4}e^{2t}$. Solving for $y$: $4y = (5 - y)e^{2t}$, so $y(4 + e^{2t}) = 5e^{2t}$, and dividing top and bottom by $e^{2t}$:

```math
y(t) = \frac{5}{1 + 4e^{-2t}}.
```

**Fastest growth.** $y'' = f'(y)f(y)$, and $f'(y) = 2 - \frac{4y}{5} = 0$ at $y = \frac{5}{2}$, half the carrying capacity. Set $y = \frac{5}{2}$: $1 + 4e^{-2t} = 2$, so $e^{-2t} = \frac{1}{4}$ and $t = \frac{\ln 4}{2} = \ln 2 \approx 0.69$.

![The logistic solution y = 5/(1 + 4e^(−2t)), an S-shaped curve passing through (0, 1), rising toward the dashed line y = 5 labeled "carrying capacity K = 5". A dot at (ln 2, 2.5) marks the inflection point, where growth is fastest; below the dotted line y = 2.5 the curve is concave up, above it concave down.](../../assets/figures/ch07-logistic.svg)

The general version: $y' = ry\left(1 - \frac{y}{K}\right)$, $y(0) = y_0 > 0$, has solution

```math
y(t) = \frac{K y_0}{y_0 + (K - y_0)e^{-rt}},
```

which works whether $y_0$ is below or above $K$.

---

## Common mistakes

1. **Drawing arrows in the wrong direction.** Up means $f > 0$, so $y$ increases. Test an actual number in each region.
2. **Trusting the derivative test when $`f'(y^*) = 0`$.** It says nothing then. Use the signs.
3. **Calling a semi-stable point stable.** It must attract from **both** sides to be asymptotically stable.
4. **Forgetting equilibria from repeated factors**, or from factors like $e^y - c$ or $\sin y$.
5. **Drawing solution curves that cross equilibria** or oscillate. Autonomous first-order solutions are monotonic and can't cross.
6. **Mixing up the axes.** The phase line is a line of $y$-values; the solution sketch has $t$ horizontal.
7. **Treating "approaches" as "reaches".** A solution approaches a stable equilibrium as $t \to \infty$ but never gets there in finite time.

## Special cases worth knowing

- **Linear autonomous equations** $y' = ay - b$ have one equilibrium $b/a$: stable if $a < 0$, unstable if $a > 0$ (Chapter 01).
- **Every solution of $y' = f(y)$ is monotonic** (P07.D2), so no oscillation is possible in first-order autonomous equations. Oscillations need second order or systems.
- **Finite-time behavior:** solutions heading to $\pm\infty$ may blow up in finite time, and in models like harvesting they can hit zero in finite time.
- **Bifurcations:** as a parameter changes, equilibria can merge and disappear (P07.D3).

## Exam strategy

- **Always draw the graph of $f(y)$ first.** The phase line, the stability, and the concavity all come from it.
- **Justify stability with the sign table or $`f'(y^*)`$**, and say which one you're using. If $`f'(y^*) = 0`$, write "inconclusive" and switch to signs.
- **Sketch at least one solution in each region**, plus every equilibrium as a horizontal line. Label the equilibria.
- **Describe long-term behavior in words**, by starting value: "If $y_0 > 3$, the solution increases without bound; if $y_0 < 3$, it approaches $-1$."

## Summary

- Autonomous: $y' = f(y)$. Equilibria are roots of $f$; the phase line shows the sign of $f$ between them.
- Stable: arrows point in from both sides. Unstable: out on at least one side. Semi-stable: in on one side, out on the other.
- Derivative test: $`f'(y^*) < 0`$ stable, $> 0$ unstable, $= 0$ inconclusive.
- Solutions are monotonic, never cross equilibria, and change concavity where $f'(y) = 0$, since $y'' = f'(y)f(y)$.
- Logistic: $y' = ry(1 - y/K)$ has $K$ stable and 0 unstable, with fastest growth at $K/2$. Harvesting can create a threshold or destroy all equilibria.

## Practice

Problems sorted by difficulty: [practice/1-first-order/07-autonomous-equations.md](../../practice/1-first-order/07-autonomous-equations.md)
Full solutions: [solutions/1-first-order/07-autonomous-equations.md](../../solutions/1-first-order/07-autonomous-equations.md)

---

[Chapter index](../README.md) · Previous: [06 Existence and Uniqueness](06-existence-uniqueness.md) · Next: [08 Exact Equations](08-exact-equations.md)
