# 21 · Series Solutions Near Ordinary Points

> **Part 4 · Power Series Solutions** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 20](20-power-series.md) (differentiating series, shifting the index, combining sums, the identity principle).
>
> **After this chapter you can:**
> - decide whether a point is an ordinary point of $P(x)y'' + Q(x)y' + R(x)y = 0$;
> - find a recurrence relation for the coefficients of a series solution;
> - solve recurrences that step by two (even/odd split) or by three, including ones that stop;
> - find series solutions centered at a point $x_0 \ne 0$;
> - check a series answer against a known closed form.

---

## The idea in one paragraph

For an equation like $y'' - 2xy = 0$, none of the earlier methods apply: the coefficients aren't constant, and there's no obvious first solution to reduce from. So assume $y = \sum a_nx^n$ and let the equation decide the coefficients. Substituting and combining into one series (Chapter 20) gives an expression $\sum c_nx^n$ that must be zero, so each $c_n = 0$. Each of these equations expresses a later coefficient in terms of earlier ones: a **recurrence relation**. The first two coefficients, $a_0 = y(0)$ and $a_1 = y'(0)$, are free; everything else follows. Choosing $(a_0, a_1) = (1, 0)$ and $(0, 1)$ gives two solutions.

## When to use this chapter

- A second-order linear homogeneous equation $P(x)y'' + Q(x)y' + R(x)y = 0$ with **polynomial** coefficients (or, more generally, coefficients with power series).
- The point $x_0$ where you want the solution is an **ordinary point** (defined below).
- **Not here:** singular points (where $P(x_0) = 0$), which need a modified method beyond this course; the radius of convergence and the fundamental set ([Chapter 22](22-radius-of-convergence.md)).

---

## 21.1 Ordinary points

> [!IMPORTANT]
> For $P(x)y'' + Q(x)y' + R(x)y = 0$ with polynomial coefficients, a point $x_0$ is an **ordinary point** if $P(x_0) \ne 0$. Otherwise it's a **singular point**.
>
> Near an ordinary point, every solution has a power series $y = \sum a_n(x - x_0)^n$, and $a_0$, $a_1$ can be chosen freely.

**Why $P(x_0) \ne 0$.** Dividing by $P$ gives the standard form $y'' + \frac{Q}{P}y' + \frac{R}{P}y = 0$. When $P(x_0) \ne 0$, the coefficients $\frac{Q}{P}$ and $\frac{R}{P}$ are smooth near $x_0$ and have power series there.

For example, $(1 + x^2)y'' - 2y = 0$ has $P = 1 + x^2$, which is never zero for real $x$, so **every** real point is ordinary. The equation $(x^2 - 4)y'' + y = 0$ has singular points $x = \pm 2$.

## 21.2 The algorithm

> [!IMPORTANT]
> **Series solution about an ordinary point $x_0 = 0$.**
> 1. Write $y = \sum_{n=0}^{\infty} a_nx^n$, $y' = \sum_{n=1}^{\infty} na_nx^{n-1}$, $y'' = \sum_{n=2}^{\infty} n(n - 1)a_nx^{n-2}$.
> 2. Substitute, multiply out the coefficients, and **shift** every sum to the power $x^n$.
> 3. **Peel off** early terms so all sums start at the same $n$, then combine.
> 4. Set every coefficient to zero. The peeled-off terms give a few special equations; the combined sum gives the **recurrence**.
> 5. Solve for the highest-index coefficient, and generate terms starting from $a_0$ and $a_1$.
> 6. Group the terms with $a_0$ and with $a_1$: $y = a_0y_1(x) + a_1y_2(x)$.

### Example 21.1: an even/odd split

Find two series solutions of $y'' + xy' + y = 0$ about $x_0 = 0$.

**Steps 1–3.** This is Example 20.7:

```math
y'' + xy' + y = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + (n + 1)\,a_n\Big]x^n.
```

**Step 4.** Every coefficient is zero. Divide by $n + 1$:

```math
a_{n+2} = -\frac{a_n}{n + 2}, \qquad n \ge 0.
```

**Step 5.** The recurrence steps by **two**, so the even and odd coefficients never mix.

- **Even** (from $a_0$): $a_2 = -\frac{a_0}{2}$, $a_4 = -\frac{a_2}{4} = \frac{a_0}{2\cdot 4}$, $a_6 = -\frac{a_4}{6} = -\frac{a_0}{2\cdot 4\cdot 6}$. Since $2\cdot 4\cdots(2k) = 2^kk!$,
  ```math
  a_{2k} = \frac{(-1)^k a_0}{2^k\,k!}.
  ```
- **Odd** (from $a_1$): $a_3 = -\frac{a_1}{3}$, $a_5 = -\frac{a_3}{5} = \frac{a_1}{3\cdot 5}$, $a_7 = -\frac{a_1}{3\cdot 5\cdot 7}$, so
  ```math
  a_{2k+1} = \frac{(-1)^k a_1}{1\cdot 3\cdot 5\cdots(2k + 1)}.
  ```

**Step 6.**

```math
y = a_0\underbrace{\sum_{k=0}^{\infty} \frac{(-1)^k x^{2k}}{2^k\,k!}}_{y_1} + a_1\underbrace{\left(x - \frac{x^3}{3} + \frac{x^5}{15} - \frac{x^7}{105} + \cdots\right)}_{y_2}.
```

**Closed form check.** $y_1 = \sum \frac{(-x^2/2)^k}{k!} = e^{-x^2/2}$. Check: $y_1' = -xe^{-x^2/2}$ and $y_1'' = (x^2 - 1)e^{-x^2/2}$, so $y_1'' + xy_1' + y_1 = (x^2 - 1 - x^2 + 1)e^{-x^2/2} = 0$ ✓. The odd solution $y_2$ has no elementary closed form; the series **is** the answer.

> [!TIP]
> **Writing the general term.** Write out three or four terms with the numbers **unmultiplied** ($2\cdot 4\cdot 6$, not $48$). The pattern is much easier to see. Useful products: $2\cdot 4\cdots(2k) = 2^kk!$ and $1\cdot 3\cdots(2k - 1) = \frac{(2k)!}{2^kk!}$.

### Example 21.2: a recurrence that steps by three

Find the first few terms of two series solutions of $y'' - 2xy = 0$.

**Shift.** $y'' = \sum_{n=0}^{\infty} (n + 2)(n + 1)a_{n+2}x^n$ and $2xy = \sum_{n=0}^{\infty} 2a_nx^{n+1} = \sum_{n=1}^{\infty} 2a_{n-1}x^n$.

**Peel off** $n = 0$ from $y''$ and combine:

```math
y'' - 2xy = 2a_2 + \sum_{n=1}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} - 2a_{n-1}\Big]x^n.
```

**Equations.**

```math
a_2 = 0, \qquad a_{n+2} = \frac{2a_{n-1}}{(n + 2)(n + 1)}\quad (n \ge 1).
```

The recurrence links $a_{n+2}$ to $a_{n-1}$: it steps by **three**. So the coefficients split into three chains:

| Chain | Starts at | Terms |
|---|---|---|
| $a_0, a_3, a_6, \ldots$ | $a_0$ | $a_3 = \frac{2a_0}{3\cdot 2} = \frac{a_0}{3}$, $a_6 = \frac{2a_3}{6\cdot 5} = \frac{a_0}{45}$, $a_9 = \frac{2a_6}{9\cdot 8} = \frac{a_0}{1620}$ |
| $a_1, a_4, a_7, \ldots$ | $a_1$ | $a_4 = \frac{2a_1}{4\cdot 3} = \frac{a_1}{6}$, $a_7 = \frac{2a_4}{7\cdot 6} = \frac{a_1}{126}$ |
| $a_2, a_5, a_8, \ldots$ | $a_2 = 0$ | all zero |

```math
y = a_0\left(1 + \frac{x^3}{3} + \frac{x^6}{45} + \frac{x^9}{1620} + \cdots\right) + a_1\left(x + \frac{x^4}{6} + \frac{x^7}{126} + \cdots\right).
```

![The solution of y'' − 2xy = 0 with y(0) = 1, y'(0) = 0 for −3 ≤ x ≤ 1.8, computed numerically (thick solid), with two partial sums of its series. Near 0 all three curves coincide. The dashed partial sum with terms up to x^6 peels away from the solution below about x = −1.8, rising steeply. The dotted partial sum with terms up to x^12 follows the solution much farther, separating only near x = −2.8.](../../assets/figures/ch21-partial-sums.svg)

More terms extend the agreement farther from $0$. Here the series converges for **every** $x$ (P21.D3; [Chapter 22](22-radius-of-convergence.md) explains why), so enough terms reach any point.

### Example 21.3: a series that stops

Find series solutions of $y'' - 2xy' + 6y = 0$.

**Combine.** $-2xy' = \sum_{n=0}^{\infty} -2na_nx^n$, so the coefficient of $x^n$ is $(n + 2)(n + 1)a_{n+2} - 2na_n + 6a_n$, and

```math
a_{n+2} = \frac{2(n - 3)\,a_n}{(n + 2)(n + 1)}.
```

**Odd chain.** $a_3 = \frac{2(1 - 3)a_1}{3\cdot 2} = -\frac{2}{3}a_1$. Next, $n = 3$ gives $a_5 = \frac{2(3 - 3)a_3}{5\cdot 4} = 0$, and then every later odd coefficient is $0$. The series **terminates**:

```math
y_2 = x - \frac{2}{3}x^3.
```

Check: $y_2'' - 2xy_2' + 6y_2 = -4x - 2x(1 - 2x^2) + 6x - 4x^3 = 0$ ✓.

**Even chain.** $a_2 = \frac{2(-3)a_0}{2} = -3a_0$, $a_4 = \frac{2(-1)a_2}{12} = \frac{a_0}{2}$, $a_6 = \frac{2(1)a_4}{30} = \frac{a_0}{30}$. The factor $n - 3$ is never zero for even $n$, so this series doesn't stop:

```math
y_1 = 1 - 3x^2 + \frac{x^4}{2} + \frac{x^6}{30} + \cdots.
```

> [!NOTE]
> A factor like $(n - 3)$ in the recurrence is a signal: when it hits zero, one chain stops and gives a **polynomial solution**. Always check for it (P21.D2).

## 21.3 Checking against a closed form

### Example 21.4: a polynomial and an arctangent

Solve $(1 + x^2)y'' - 2y = 0$ by series, and identify both solutions.

**Combine.** $x^2y'' = \sum_{n=0}^{\infty} n(n - 1)a_nx^n$ (the $n = 0, 1$ terms are zero), so

```math
(n + 2)(n + 1)\,a_{n+2} + \big[n(n - 1) - 2\big]a_n = (n + 2)(n + 1)\,a_{n+2} + (n - 2)(n + 1)\,a_n = 0,
```

```math
a_{n+2} = -\frac{n - 2}{n + 2}\,a_n.
```

**Even chain.** $a_2 = -\frac{-2}{2}a_0 = a_0$, then $a_4 = -\frac{0}{4}a_2 = 0$, and the chain stops:

```math
y_1 = 1 + x^2.
```

**Odd chain.** $a_3 = -\frac{-1}{3}a_1 = \frac{a_1}{3}$, $a_5 = -\frac{1}{5}a_3 = -\frac{a_1}{15}$, $a_7 = -\frac{3}{7}a_5 = \frac{a_1}{35}$:

```math
y_2 = x + \frac{x^3}{3} - \frac{x^5}{15} + \frac{x^7}{35} - \cdots.
```

**Closed form.** Reduction of order (Chapter 11) with $y_1 = 1 + x^2$ suggests trying $y = \frac{1}{2}\big[x + (1 + x^2)\arctan x\big]$. Using $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \cdots$:

```math
(1 + x^2)\arctan x = x + \frac{2}{3}x^3 - \frac{2}{15}x^5 + \frac{2}{35}x^7 - \cdots,
```

so $\frac{1}{2}\big[x + (1 + x^2)\arctan x\big] = x + \frac{x^3}{3} - \frac{x^5}{15} + \frac{x^7}{35} - \cdots = y_2$ ✓.

Matching a series to a known function is a strong check: if four or five coefficients agree, an algebra slip is unlikely.

## 21.4 Centering at another point

To find a series about $x_0 \ne 0$, substitute $t = x - x_0$. Then $\frac{dy}{dx} = \frac{dy}{dt}$, so only the **coefficients** change: rewrite each in powers of $t$, using $x = t + x_0$.

### Example 21.5: centered at 1

Find the first terms of two series solutions of $xy'' + y = 0$ about $x_0 = 1$.

**Ordinary point.** $P(1) = 1 \ne 0$ ✓.

**Rewrite.** With $t = x - 1$, $x = 1 + t$, and the equation becomes

```math
(1 + t)\,y'' + y = 0, \qquad y = \sum_{n=0}^{\infty} a_nt^n.
```

**Shift.** $y'' = \sum_{n=0}^{\infty} (n + 2)(n + 1)a_{n+2}t^n$, and

```math
t\,y'' = \sum_{n=2}^{\infty} n(n - 1)\,a_nt^{n-1} = \sum_{n=1}^{\infty} (n + 1)n\,a_{n+1}\,t^n = \sum_{n=0}^{\infty} (n + 1)n\,a_{n+1}\,t^n.
```

**Recurrence.** All three sums start at $n = 0$:

```math
(n + 2)(n + 1)\,a_{n+2} + (n + 1)n\,a_{n+1} + a_n = 0.
```

This one involves **three** consecutive coefficients, so there's no even/odd split. Just compute terms in order.

- $a_0 = 1$, $a_1 = 0$: $n = 0$: $2a_2 + 0 + 1 = 0$, so $a_2 = -\frac{1}{2}$. $n = 1$: $6a_3 + 2a_2 + a_1 = 0$, so $a_3 = \frac{1}{6}$. $n = 2$: $12a_4 + 6a_3 + a_2 = 0$, so $a_4 = -\frac{1}{24}$.
- $a_0 = 0$, $a_1 = 1$: $a_2 = 0$; $6a_3 + 0 + 1 = 0$ gives $a_3 = -\frac{1}{6}$; $12a_4 + 6a_3 + 0 = 0$ gives $a_4 = \frac{1}{12}$.

```math
\begin{aligned}
y_1 &= 1 - \tfrac{1}{2}(x - 1)^2 + \tfrac{1}{6}(x - 1)^3 - \tfrac{1}{24}(x - 1)^4 + \cdots, \\
y_2 &= (x - 1) - \tfrac{1}{6}(x - 1)^3 + \tfrac{1}{12}(x - 1)^4 + \cdots.
\end{aligned}
```

> [!WARNING]
> Don't substitute $t = x - x_0$ in $y$ and forget the coefficients. Every $x$ in $P$, $Q$, $R$ must become $t + x_0$ **before** you expand.

---

## Common mistakes

1. **Dropping the peeled-off terms.** In Example 21.2, $2a_2 = 0$ is what kills the third chain. Without it, $a_2$ looks free.
2. **Dividing by something that can be zero** when solving the recurrence. Divide by $(n + 2)(n + 1)$, which is never zero for $n \ge 0$; don't divide by $n - 3$.
3. **Missing a terminating chain.** If a factor in the recurrence can vanish, check where.
4. **Mixing the chains.** For a two-step recurrence, $a_0$ only feeds even coefficients and $a_1$ only odd ones.
5. **Multiplying out factorial-like products too early,** which hides the pattern.
6. **Centering at $x_0$ without rewriting the coefficients** in powers of $x - x_0$.

## Special cases worth knowing

- **Constant coefficients:** the series method still works and reproduces Chapter 09's answers (P21.A3, P21.C4). It's a good way to check your algebra.
- **Two-term recurrences** ($a_{n+2}$ in terms of $a_n$): even/odd split. **"Gap" recurrences** ($a_{n+2}$ in terms of $a_{n-1}$ or $a_{n-2}$): three or four chains, some of them forced to zero by the peeled-off terms.
- **Three-term recurrences** ($a_{n+2}$, $a_{n+1}$ and $a_n$ together): usually no closed form for the general term; compute a few terms.
- **Initial conditions at $x_0$** give $a_0 = y(x_0)$ and $a_1 = y'(x_0)$ directly.

## Exam strategy

- **Check the point is ordinary** in one line.
- **Show the shift of each sum** and the peeled-off terms. That's where partial credit lives.
- **Box the recurrence** with its range of $n$.
- **For "first few terms"** questions, compute up to the requested power for both $(a_0, a_1) = (1, 0)$ and $(0, 1)$, and stop. For "general term" questions, write three terms unmultiplied, then the pattern.
- **Check one coefficient** by substituting the truncated series back in, if time allows.

## Summary

- At an ordinary point ($P(x_0) \ne 0$), substitute $y = \sum a_n(x - x_0)^n$, shift, peel, combine, and set every coefficient to zero.
- The result is a recurrence; $a_0$ and $a_1$ are free and give two solutions $y_1$, $y_2$.
- Two-step recurrences split into even and odd chains; gaps give more chains; a vanishing factor gives a polynomial solution.
- For $x_0 \ne 0$, rewrite the coefficients in powers of $t = x - x_0$ first.
- Compare with a known closed form when you can.

## Practice

Problems sorted by difficulty: [practice/4-power-series/21-series-solutions.md](../../practice/4-power-series/21-series-solutions.md)
Full solutions: [solutions/4-power-series/21-series-solutions.md](../../solutions/4-power-series/21-series-solutions.md)

---

[Chapter index](../README.md) · Previous: [20 Power Series Review](20-power-series.md) · Next: [22 General Solutions and the Radius of Convergence](22-radius-of-convergence.md)
