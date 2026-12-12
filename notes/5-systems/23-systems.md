# 23 · Systems of ODEs and a Matrix Review

> **Part 5 · Systems of First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 09](../2-second-order/09-constant-coefficients.md) (characteristic equations), [Chapter 10](../2-second-order/10-wronskian.md) (the Wronskian and fundamental sets). No linear algebra course is assumed: Section 23.3 reviews what's needed.
>
> **After this chapter you can:**
> - write a system of linear ODEs in matrix form $\mathbf{x}' = \mathbf{A}\mathbf{x} + \mathbf{g}(t)$;
> - turn a higher-order equation into a first-order system;
> - multiply matrices, and compute $2\times 2$ and $3\times 3$ determinants and $2\times 2$ inverses;
> - check that given vector functions solve a system, test whether they form a fundamental set, and solve an IVP with them;
> - eliminate one unknown to turn a $2\times 2$ system into a second-order equation.

---

## The idea in one paragraph

Many problems have **several** quantities that change together: salt in two connected tanks, the positions of two masses joined by springs, two interacting populations. Each rate depends on all the quantities, so you get one equation for each, and they have to be solved **together**. Stack the unknowns into a vector $\mathbf{x}(t)$ and the equations become one matrix equation, $\mathbf{x}' = \mathbf{A}\mathbf{x}$. It looks just like $y' = ay$, and Part 5 shows the analogy goes a long way: the solutions are built from exponentials $e^{\lambda t}$, and the right $\lambda$'s come from the matrix. This chapter sets up the language: matrix form, the matrix algebra you need, and what "general solution" means for a system.

## When to use this chapter

- A problem describes two or more quantities whose rates depend on each other.
- A higher-order equation needs to be written as a first-order system (for numerical methods, or to use Part 5's tools).
- You need to **check** a proposed solution of a system, or decide if two solutions are "enough".
- **Not here:** *finding* solutions from eigenvalues (Chapters 24–27).

---

## 23.1 What a system is

> [!IMPORTANT]
> A **first-order linear system** in $n$ unknowns $x_1(t), \ldots, x_n(t)$ has the form
>
> ```math
> \mathbf{x}' = \mathbf{A}(t)\,\mathbf{x} + \mathbf{g}(t), \qquad \mathbf{x} = \begin{pmatrix} x_1 \\ \vdots \\ x_n \end{pmatrix},
> ```
>
> where $\mathbf{A}(t)$ is an $n\times n$ matrix of coefficients and $\mathbf{g}(t)$ is a vector of forcing terms. It's **homogeneous** if $\mathbf{g} = \mathbf{0}$. An **initial value problem** adds $\mathbf{x}(t_0) = \mathbf{x}_0$: one starting value per unknown.

**Notation.** $x_1, x_2$ (plain, subscript) are the **components** of $\mathbf{x}$. Different **solutions** get superscripts: $\mathbf{x}^{(1)}$, $\mathbf{x}^{(2)}$. In running text, a column vector is written as a transposed row, $(2, 3)^T$.

Most of Part 5 is about **constant** $\mathbf{A}$ and $n = 2$, where everything can be drawn in a plane.

### Example 23.1: two connected tanks

Tank 1 holds 150 L of water and tank 2 holds 100 L. Brine with 3 g/L of salt flows into tank 1 at 20 L/min. Water is pumped from tank 1 to tank 2 at 30 L/min, from tank 2 back to tank 1 at 10 L/min, and out of tank 2 at 20 L/min. Both tanks are kept well mixed. Set up a system for the salt amounts $x_1(t)$, $x_2(t)$ (in grams).

![Two tanks side by side. Tank 1 holds 150 liters and x1(t) grams of salt; tank 2 holds 100 liters and x2(t) grams. Brine enters tank 1 at 20 liters per minute with 3 grams per liter. An arrow carries 30 liters per minute from tank 1 to tank 2, a second arrow carries 10 liters per minute back from tank 2 to tank 1, and 20 liters per minute leave tank 2.](../../assets/figures/ch23-tanks.svg)

**Volumes stay constant.** Tank 1: in $20 + 10 = 30$, out $30$. Tank 2: in $30$, out $10 + 20 = 30$. ✓

**Rate in − rate out**, for each tank (Chapter 05). Salt leaves a tank at (flow rate) × (concentration), and the concentration in tank $i$ is $\frac{x_i}{V_i}$.

```math
\begin{aligned}
x_1' &= \underbrace{20\cdot 3}_{\text{brine}} + \underbrace{10\cdot\frac{x_2}{100}}_{\text{from tank 2}} - \underbrace{30\cdot\frac{x_1}{150}}_{\text{to tank 2}} = 60 - \frac{1}{5}x_1 + \frac{1}{10}x_2, \\
x_2' &= \underbrace{30\cdot\frac{x_1}{150}}_{\text{from tank 1}} - \underbrace{(10 + 20)\cdot\frac{x_2}{100}}_{\text{to tank 1 and out}} = \frac{1}{5}x_1 - \frac{3}{10}x_2.
\end{aligned}
```

**Matrix form.**

```math
\mathbf{x}' = \begin{pmatrix} -\frac{1}{5} & \frac{1}{10} \\[2pt] \frac{1}{5} & -\frac{3}{10} \end{pmatrix}\mathbf{x} + \begin{pmatrix} 60 \\ 0 \end{pmatrix}.
```

Each row is one tank's equation; column $j$ says how $x_j$ affects each tank.

## 23.2 Higher-order equations as systems

> [!IMPORTANT]
> To turn an $n$th-order equation for $y$ into a first-order system, set
>
> ```math
> x_1 = y, \quad x_2 = y', \quad \ldots, \quad x_n = y^{(n-1)}.
> ```
>
> Then $x_1' = x_2$, $x_2' = x_3$, …, and the **last** equation is the original ODE solved for $y^{(n)}$.

Chapter 14 already did this for a spring–mass system. The initial conditions $y(t_0), y'(t_0), \ldots$ become the vector $\mathbf{x}(t_0)$.

### Example 23.2: a second-order equation

Write $y'' + 3y' + 2y = 0$ as a system.

With $x_1 = y$, $x_2 = y'$: $x_1' = y' = x_2$, and $x_2' = y'' = -2y - 3y' = -2x_1 - 3x_2$.

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}\mathbf{x}.
```

The equation's coefficients appear, with signs flipped, in the bottom row.

### Example 23.3: third order, with forcing

Write $y''' - 2y'' + y' - 5y = \sin t$ as a system.

**Solve for the top derivative:** $y''' = 5y - y' + 2y'' + \sin t$.

With $x_1 = y$, $x_2 = y'$, $x_3 = y''$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 5 & -1 & 2 \end{pmatrix}\mathbf{x} + \begin{pmatrix} 0 \\ 0 \\ \sin t \end{pmatrix}.
```

> [!WARNING]
> Solve for the highest derivative **first**. The bottom row is $(5, -1, 2)$, not $(-5, 1, -2)$: every term changes sides.

## 23.3 A matrix review

This section collects the matrix facts Part 5 uses. All examples are $2\times 2$ unless they say otherwise.

**Matrix times vector.** Each entry of $\mathbf{A}\mathbf{x}$ is a row of $\mathbf{A}$ times $\mathbf{x}$:

```math
\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} ax_1 + bx_2 \\ cx_1 + dx_2 \end{pmatrix}.
```

**Matrix times matrix.** Entry $(i, j)$ of $\mathbf{A}\mathbf{B}$ is row $i$ of $\mathbf{A}$ times column $j$ of $\mathbf{B}$. In general $\mathbf{A}\mathbf{B} \ne \mathbf{B}\mathbf{A}$ (P23.A3).

**Identity.** $\mathbf{I}$ has $1$'s on the diagonal and $0$'s elsewhere; $\mathbf{I}\mathbf{x} = \mathbf{x}$.

**Derivatives** of a vector or matrix function are taken entry by entry: $(e^{4t}, 3t)^T$ has derivative $(4e^{4t}, 3)^T$.

**Determinant.**

```math
\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc.
```

For $3\times 3$, expand along the first row, with alternating signs $+, -, +$:

```math
\det\begin{pmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{pmatrix} = a_1\det\begin{pmatrix} b_2 & b_3 \\ c_2 & c_3 \end{pmatrix} - a_2\det\begin{pmatrix} b_1 & b_3 \\ c_1 & c_3 \end{pmatrix} + a_3\det\begin{pmatrix} b_1 & b_2 \\ c_1 & c_2 \end{pmatrix}.
```

**Inverse.** If $\det\mathbf{A} \ne 0$,

```math
\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.
```

Swap the diagonal, negate the off-diagonal, divide by the determinant.

> [!IMPORTANT]
> **The one fact Part 5 relies on most.** For a square matrix $\mathbf{A}$, these are equivalent:
> - $\det\mathbf{A} = 0$;
> - $\mathbf{A}$ has no inverse (it's **singular**);
> - $\mathbf{A}\mathbf{v} = \mathbf{0}$ has a solution $\mathbf{v} \ne \mathbf{0}$;
> - the columns of $\mathbf{A}$ are **linearly dependent**.
>
> When $\det\mathbf{A} \ne 0$, $\mathbf{A}\mathbf{x} = \mathbf{b}$ has exactly one solution, $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$.

Chapter 24 finds eigenvalues by asking exactly this: for which $\lambda$ does $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$ have a nonzero solution?

### Example 23.4: solving with an inverse

Solve $2x_1 + x_2 = 4$, $5x_1 + 3x_2 = 7$.

**Matrix form:** $\mathbf{A}\mathbf{x} = \mathbf{b}$ with

```math
\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}, \qquad \mathbf{b} = \begin{pmatrix} 4 \\ 7 \end{pmatrix}.
```

**Determinant:** $2\cdot 3 - 1\cdot 5 = 1$.

**Inverse and solution:**

```math
\mathbf{A}^{-1} = \frac{1}{1}\begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}, \qquad \mathbf{x} = \mathbf{A}^{-1}\mathbf{b} = \begin{pmatrix} 3\cdot 4 - 1\cdot 7 \\ -5\cdot 4 + 2\cdot 7 \end{pmatrix} = \begin{pmatrix} 5 \\ -6 \end{pmatrix}.
```

**Check:** $2(5) + (-6) = 4$ ✓, $5(5) + 3(-6) = 7$ ✓.

### Example 23.5: a singular matrix

Find a nonzero $\mathbf{v}$ with $\mathbf{A}\mathbf{v} = \mathbf{0}$ for

```math
\mathbf{A} = \begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}.
```

**Determinant:** $2\cdot 2 - (-4)(-1) = 0$, so a nonzero solution exists.

**Solve.** Row 1 says $2v_1 - 4v_2 = 0$, i.e. $v_1 = 2v_2$. Row 2, $-v_1 + 2v_2 = 0$, says the same thing (that's what $\det = 0$ means for a $2\times 2$: the rows are multiples). Choose $v_2 = 1$:

```math
\mathbf{v} = \begin{pmatrix} 2 \\ 1 \end{pmatrix} \quad (\text{or any nonzero multiple}).
```

### Example 23.6: the tanks in the long run

For the tanks of Example 23.1, find the **equilibrium**: the constant solution, where $\mathbf{x}' = \mathbf{0}$.

**Set $\mathbf{x}' = \mathbf{0}$:** $\mathbf{A}\mathbf{x} + \mathbf{g} = \mathbf{0}$, so $\mathbf{x} = -\mathbf{A}^{-1}\mathbf{g}$.

**Inverse.** $\det\mathbf{A} = \left(-\frac{1}{5}\right)\left(-\frac{3}{10}\right) - \frac{1}{10}\cdot\frac{1}{5} = \frac{3}{50} - \frac{1}{50} = \frac{1}{25}$, so

```math
\mathbf{A}^{-1} = 25\begin{pmatrix} -\frac{3}{10} & -\frac{1}{10} \\[2pt] -\frac{1}{5} & -\frac{1}{5} \end{pmatrix} = \begin{pmatrix} -\frac{15}{2} & -\frac{5}{2} \\[2pt] -5 & -5 \end{pmatrix}.
```

**Equilibrium.**

```math
\mathbf{x} = -\mathbf{A}^{-1}\begin{pmatrix} 60 \\ 0 \end{pmatrix} = \begin{pmatrix} \frac{15}{2}\cdot 60 \\[2pt] 5\cdot 60 \end{pmatrix} = \begin{pmatrix} 450 \\ 300 \end{pmatrix}.
```

**Does it make sense?** $450$ g in $150$ L and $300$ g in $100$ L are both $3$ g/L, the concentration of the incoming brine. ✓

## 23.4 Solutions, fundamental sets, and IVPs

Everything from Chapter 10 carries over, with vectors in place of functions.

> [!IMPORTANT]
> For the homogeneous system $\mathbf{x}' = \mathbf{A}\mathbf{x}$ with $n = 2$:
> 1. **Superposition.** If $\mathbf{x}^{(1)}$ and $\mathbf{x}^{(2)}$ are solutions, so is $c_1\mathbf{x}^{(1)} + c_2\mathbf{x}^{(2)}$.
> 2. **Wronskian.** Put the solutions side by side as the columns of a matrix:
>    ```math
>    W(t) = \det\Big(\mathbf{x}^{(1)}(t) \;\; \mathbf{x}^{(2)}(t)\Big).
>    ```
> 3. **Fundamental set.** If $W(t) \ne 0$, then $\mathbf{x}^{(1)}$, $\mathbf{x}^{(2)}$ form a fundamental set, and the general solution is $\mathbf{x} = c_1\mathbf{x}^{(1)} + c_2\mathbf{x}^{(2)}$. (For solutions, $W$ is either never zero or always zero, so checking one $t$ is enough.)
> 4. **IVP.** Solve $c_1\mathbf{x}^{(1)}(t_0) + c_2\mathbf{x}^{(2)}(t_0) = \mathbf{x}_0$ for $c_1$, $c_2$.

The matrix whose columns are a fundamental set is called a **fundamental matrix**, $\boldsymbol{\Psi}(t)$. In that language, the general solution is $`\mathbf{x} = \boldsymbol{\Psi}(t)\,\mathbf{c}`$ and the IVP is $`\boldsymbol{\Psi}(t_0)\,\mathbf{c} = \mathbf{x}_0`$.

### Example 23.7: checking, the Wronskian, and an IVP

Consider

```math
\mathbf{x}' = \begin{pmatrix} 1 & 2 \\ 3 & 2 \end{pmatrix}\mathbf{x}, \qquad \mathbf{x}^{(1)} = e^{4t}\begin{pmatrix} 2 \\ 3 \end{pmatrix}, \qquad \mathbf{x}^{(2)} = e^{-t}\begin{pmatrix} 1 \\ -1 \end{pmatrix}.
```

**(a) Check $\mathbf{x}^{(1)}$.** Left side: $\mathbf{x}^{(1)\prime} = 4e^{4t}(2, 3)^T = e^{4t}(8, 12)^T$. Right side:

```math
\begin{pmatrix} 1 & 2 \\ 3 & 2 \end{pmatrix}e^{4t}\begin{pmatrix} 2 \\ 3 \end{pmatrix} = e^{4t}\begin{pmatrix} 2 + 6 \\ 6 + 6 \end{pmatrix} = e^{4t}\begin{pmatrix} 8 \\ 12 \end{pmatrix}. \checkmark
```

**Check $\mathbf{x}^{(2)}$.** Left: $-e^{-t}(1, -1)^T = e^{-t}(-1, 1)^T$. Right: $`e^{-t}(1 - 2,\, 3 - 2)^T = e^{-t}(-1, 1)^T`$ ✓.

**(b) Wronskian.**

```math
W(t) = \det\begin{pmatrix} 2e^{4t} & e^{-t} \\ 3e^{4t} & -e^{-t} \end{pmatrix} = -2e^{3t} - 3e^{3t} = -5e^{3t} \ne 0.
```

So they form a fundamental set, and $\mathbf{x} = c_1e^{4t}(2, 3)^T + c_2e^{-t}(1, -1)^T$.

**(c) IVP with $\mathbf{x}(0) = (1, 4)^T$.** At $t = 0$:

```math
c_1\begin{pmatrix} 2 \\ 3 \end{pmatrix} + c_2\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ 4 \end{pmatrix} \quad\Longleftrightarrow\quad \begin{cases} 2c_1 + c_2 = 1 \\ 3c_1 - c_2 = 4. \end{cases}
```

Adding: $5c_1 = 5$, so $c_1 = 1$ and $c_2 = -1$:

```math
\mathbf{x}(t) = e^{4t}\begin{pmatrix} 2 \\ 3 \end{pmatrix} - e^{-t}\begin{pmatrix} 1 \\ -1 \end{pmatrix}.
```

> [!NOTE]
> Each solution in Example 23.7 is $e^{\lambda t}$ times a **constant vector** $\mathbf{v}$, and checking it came down to $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$: $`\mathbf{A}(2, 3)^T = 4\,(2, 3)^T`$. That's the definition of an **eigenvector**, the subject of Chapter 24.

## 23.5 Elimination: back to one equation

A $2\times 2$ system can be turned into a **second-order equation** for $x_1$ alone, which Chapter 09 can solve.

> [!IMPORTANT]
> **Elimination** (for $x_1' = ax_1 + bx_2$, $x_2' = cx_1 + dx_2$ with $b \ne 0$):
> 1. Solve the first equation for $x_2$: $x_2 = \frac{1}{b}\big(x_1' - ax_1\big)$.
> 2. Differentiate it, and substitute both into the second equation.
> 3. Solve the resulting second-order equation for $x_1$, then get $x_2$ from step 1.

### Example 23.8: eliminating $x_2$

Solve the system of Example 23.7 by elimination.

**Step 1.** $x_1' = x_1 + 2x_2$, so $x_2 = \frac{1}{2}(x_1' - x_1)$.

**Step 2.** Then $x_2' = \frac{1}{2}(x_1'' - x_1')$. The second equation, $x_2' = 3x_1 + 2x_2$, becomes

```math
\frac{1}{2}(x_1'' - x_1') = 3x_1 + (x_1' - x_1) \quad\Longrightarrow\quad x_1'' - 3x_1' - 4x_1 = 0.
```

**Step 3.** $r^2 - 3r - 4 = (r - 4)(r + 1)$, so $x_1 = c_1e^{4t} + c_2e^{-t}$, and

```math
x_2 = \frac{1}{2}\big(4c_1e^{4t} - c_2e^{-t} - c_1e^{4t} - c_2e^{-t}\big) = \frac{3}{2}c_1e^{4t} - c_2e^{-t}.
```

This is Example 23.7's answer with different names for the constants (replace $c_1$ by $2c_1$).

**A preview.** The characteristic polynomial $r^2 - 3r - 4$ is exactly

```math
\det\begin{pmatrix} 1 - r & 2 \\ 3 & 2 - r \end{pmatrix} = (1 - r)(2 - r) - 6 = r^2 - 3r - 4.
```

That's no accident (P23.D2), and it's how Chapter 24 finds the exponents without eliminating anything.

## 23.6 Two pictures of a solution

A solution of a $2\times 2$ system can be drawn in two ways:

- **Component plots:** $x_1(t)$ and $x_2(t)$ as two graphs against $t$.
- **Phase plane:** the point $(x_1(t), x_2(t))$ traces a curve, a **trajectory**, in the $x_1x_2$-plane. Time is hidden, but the direction of motion is shown by arrows. At each point, $\mathbf{A}\mathbf{x}$ is the velocity, so the arrows of $\mathbf{A}\mathbf{x}$ form a **direction field**, like Chapter 02's.

### Example 23.9: the tanks with pure water

Suppose pure water (no salt) flows into tank 1 instead, so $\mathbf{g} = \mathbf{0}$. Tank 1 starts with $150$ g of salt and tank 2 with none. Check that

```math
\mathbf{x}(t) = 100\,e^{-t/10}\begin{pmatrix} 1 \\ 1 \end{pmatrix} + 50\,e^{-2t/5}\begin{pmatrix} 1 \\ -2 \end{pmatrix}
```

is the solution.

**Initial value.** $`\mathbf{x}(0) = (100 + 50,\, 100 - 100)^T = (150, 0)^T`$ ✓.

**Each term solves the system.** With $\mathbf{A}$ from Example 23.1:

```math
\mathbf{A}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} -\frac{1}{5} + \frac{1}{10} \\[2pt] \frac{1}{5} - \frac{3}{10} \end{pmatrix} = -\frac{1}{10}\begin{pmatrix} 1 \\ 1 \end{pmatrix}, \qquad \mathbf{A}\begin{pmatrix} 1 \\ -2 \end{pmatrix} = \begin{pmatrix} -\frac{1}{5} - \frac{1}{5} \\[2pt] \frac{1}{5} + \frac{3}{5} \end{pmatrix} = -\frac{2}{5}\begin{pmatrix} 1 \\ -2 \end{pmatrix}.
```

So $\frac{d}{dt}\big[e^{-t/10}(1, 1)^T\big] = -\frac{1}{10}e^{-t/10}(1, 1)^T = \mathbf{A}\big[e^{-t/10}(1, 1)^T\big]$, and the same for the other term. By superposition, the sum solves the system.

**The story.** Salt flows from tank 1 into tank 2, so $x_2$ rises at first, peaking at $t = \frac{10}{3}\ln 4 \approx 4.6$ min. Then both tanks drain toward $0$.

![Left panel: x1(t) starts at 150 and decays; x2(t) starts at 0, rises to a peak of about 47 near t = 5, then decays; the two curves merge after about t = 15. Right panel: the same solution as one curve in the x1-x2 plane, starting at (150, 0), arching up to about (68, 47) at t = 5, and coming down toward the origin, with dots at t = 0, 5, 10 and 20 and faint direction arrows.](../../assets/figures/ch23-two-views.svg)

*Left: two graphs against time. Right: one trajectory in the phase plane. The dots mark equal times on both. Late in time the trajectory runs into the origin along the line $x_2 = x_1$, the direction $(1, 1)^T$ of the slower exponential.*

---

## Common mistakes

1. **Forgetting to solve for the highest derivative** before writing the last row of a companion system (Example 23.3).
2. **Mixing up rows and columns.** Row $i$ of $\mathbf{A}$ holds the coefficients of the equation for $x_i'$.
3. **Assuming $\mathbf{A}\mathbf{B} = \mathbf{B}\mathbf{A}$.** Matrix multiplication doesn't commute.
4. **Inverse errors:** swapping the off-diagonal entries instead of negating them, or forgetting to divide by the determinant.
5. **$\det(k\mathbf{A}) = k\det\mathbf{A}$ is wrong.** For $2\times 2$, $\det(k\mathbf{A}) = k^2\det\mathbf{A}$ (P23.C3).
6. **Tanks: using the wrong volume.** The concentration leaving tank $i$ is $\frac{x_i}{V_i}$, with that tank's own volume.
7. **Checking only the first component** of a proposed solution. Both rows must match.

## Special cases worth knowing

- **Companion matrices.** A system built from $y'' + by' + cy = 0$ has top row $(0, 1)$ and bottom row $(-c, -b)$, as in Example 23.2. Its "characteristic polynomial" $\det(\mathbf{A} - \lambda\mathbf{I})$ is the usual $\lambda^2 + b\lambda + c$ (P23.D3).
- **Decoupled systems.** If $\mathbf{A}$ is diagonal, each equation involves one unknown: $x_i' = a_{ii}x_i$, so $x_i = c_ie^{a_{ii}t}$.
- **Triangular systems.** If $\mathbf{A}$ is triangular, solve the equation with one unknown first, then substitute (a first-order linear equation, Chapter 04).
- **Elimination when $b = 0$:** the first equation is already decoupled. Use the second equation to eliminate $x_1$ instead if $c \ne 0$.
- **Nonhomogeneous systems with constant $\mathbf{g}$:** if $\det\mathbf{A} \ne 0$, the equilibrium $-\mathbf{A}^{-1}\mathbf{g}$ is a particular solution.

## Exam strategy

- **Setting up a model:** write one "rate in − rate out" equation per unknown, then read off $\mathbf{A}$ row by row. Check the units and the volume balance.
- **"Verify that ... is a solution":** compute $\mathbf{x}'$ and $\mathbf{A}\mathbf{x}$ separately, and show both components agree.
- **"Is this a fundamental set":** one determinant. State "$W \ne 0$, so yes".
- **IVPs:** write the $2\times 2$ linear system for $c_1$, $c_2$ explicitly before solving.
- **No time for eigenvalues?** Elimination always works for $2\times 2$ constant systems, and it reuses Chapter 09.

## Summary

- Linear systems: $\mathbf{x}' = \mathbf{A}\mathbf{x} + \mathbf{g}$. An $n$th-order equation becomes an $n\times n$ system with $x_1 = y$, $x_2 = y'$, ….
- $\det\mathbf{A} = 0$ ⇔ $\mathbf{A}$ is singular ⇔ $\mathbf{A}\mathbf{v} = \mathbf{0}$ has nonzero solutions. Otherwise $\mathbf{A}\mathbf{x} = \mathbf{b}$ has the unique solution $\mathbf{A}^{-1}\mathbf{b}$.
- Two solutions of a $2\times 2$ system form a fundamental set when $`W = \det\big(\mathbf{x}^{(1)}\;\mathbf{x}^{(2)}\big) \ne 0`$; then $\mathbf{x} = c_1\mathbf{x}^{(1)} + c_2\mathbf{x}^{(2)}$.
- Elimination turns a $2\times 2$ system into a second-order equation whose characteristic polynomial is $\det(\mathbf{A} - r\mathbf{I})$.
- Solutions can be drawn against $t$ or as trajectories in the phase plane.

## Practice

Problems sorted by difficulty: [practice/5-systems/23-systems.md](../../practice/5-systems/23-systems.md)
Full solutions: [solutions/5-systems/23-systems.md](../../solutions/5-systems/23-systems.md)

---

[Chapter index](../README.md) · Previous: [22 General Solutions and the Radius of Convergence](../4-power-series/22-radius-of-convergence.md) · Next: 24 Eigenvalues and Eigenvectors (coming soon)
