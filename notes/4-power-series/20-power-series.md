# 20 · Power Series Review

> **Part 4 · Power Series Solutions** · [Chapter index](../README.md)
>
> **Before this chapter:** Taylor series and the ratio test from calculus. Sigma notation $\sum$.
>
> **After this chapter you can:**
> - find the radius and interval of convergence of a power series;
> - build new series from known ones ($e^x$, $\sin x$, $\cos x$, $\frac{1}{1 - x}$) by substitution, multiplication, differentiation and integration;
> - shift the index of a sum so that every term has the same power $x^n$;
> - combine an expression like $y'' + xy' + y$ into a single series, and read off the equations its coefficients must satisfy.

---

## The idea in one paragraph

So far we've solved equations whose solutions are built from exponentials, sines, cosines and powers. Most equations with **variable coefficients** have solutions that aren't any of these. Part 4 looks for solutions in the form of a **power series**, $y = \sum a_nx^n$, an "infinite polynomial" with unknown coefficients. Substituting into the equation turns it into one big series that must equal zero, and a series is zero only if **every coefficient** is zero. That gives equations for the $a_n$. Before doing that (Chapter 21), this chapter reviews the tools: where a series converges, how to differentiate it, and the bookkeeping trick, **index shifting**, that lets us add series together.

## When to use this chapter

- Before Chapters 21–22, or whenever the index-shifting step of a series solution goes wrong.
- To find where a series converges, or to write a function as a series.

---

## 20.1 Power series and convergence

A **power series centered at $x_0$** is

```math
\sum_{n=0}^{\infty} a_n\,(x - x_0)^n = a_0 + a_1(x - x_0) + a_2(x - x_0)^2 + \cdots.
```

At $x = x_0$ it always converges (to $a_0$). Away from $x_0$ it may or may not.

> [!IMPORTANT]
> **Radius of convergence.** Every power series has a radius $R$ with $0 \le R \le \infty$ such that the series
> - converges (absolutely) for $\lvert x - x_0\rvert < R$,
> - diverges for $\lvert x - x_0\rvert > R$.
>
> At the two endpoints $x = x_0 \pm R$ anything can happen; check them separately.
>
> **Ratio test formula.** If the limit exists,
> ```math
> R = \lim_{n\to\infty}\left\lvert\frac{a_n}{a_{n+1}}\right\rvert.
> ```

**Where the formula comes from.** The ratio test applied to the terms $a_n(x - x_0)^n$ asks for

```math
\lim_{n\to\infty}\left\lvert\frac{a_{n+1}(x - x_0)^{n+1}}{a_n(x - x_0)^n}\right\rvert = \lvert x - x_0\rvert\lim_{n\to\infty}\left\lvert\frac{a_{n+1}}{a_n}\right\rvert < 1.
```

### Example 20.1: a radius from the ratio test

Find the interval of convergence of $`\displaystyle\sum_{n=0}^{\infty} \frac{n}{3^n}\,x^n`$.

**Radius.** With $a_n = \frac{n}{3^n}$:

```math
\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{n}{3^n}\cdot\frac{3^{n+1}}{n + 1} = \frac{3n}{n + 1} \to 3.
```

So $R = 3$ and the series converges for $-3 < x < 3$.

**Endpoints.** At $x = \pm 3$ the terms are $n(\pm 1)^n$, which don't go to zero, so both endpoints diverge.

**Interval:** $(-3, 3)$.

### Example 20.2: a series centered at 2

Find the interval of convergence of $`\displaystyle\sum_{n=1}^{\infty} \frac{(x - 2)^n}{n\,4^n}`$.

**Radius.** $`\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{(n + 1)\,4^{n+1}}{n\,4^n} = \frac{4(n + 1)}{n} \to 4`$. Center $2$, radius $4$: converges for $-2 < x < 6$.

**Endpoints.**
- $x = 6$: $x - 2 = 4$, terms $`\frac{4^n}{n\,4^n} = \frac{1}{n}`$. The harmonic series **diverges**.
- $x = -2$: $x - 2 = -4$, terms $\frac{(-1)^n}{n}$. The alternating harmonic series **converges**.

**Interval:** $[-2, 6)$.

### Example 20.3: the two extremes

- $\displaystyle\sum \frac{x^n}{n!}$: $\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{(n + 1)!}{n!} = n + 1 \to \infty$, so $R = \infty$ (converges for every $x$).
- $`\displaystyle\sum n!\,x^n`$: $\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{1}{n + 1} \to 0$, so $R = 0$ (converges only at $x = 0$, which makes it useless as a solution).

## 20.2 Series you should know

> [!IMPORTANT]
> ```math
> \begin{aligned}
> e^x &= \sum_{n=0}^{\infty} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots && (R = \infty) \\
> \cos x &= \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!} = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots && (R = \infty) \\
> \sin x &= \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n+1}}{(2n + 1)!} = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots && (R = \infty) \\
> \frac{1}{1 - x} &= \sum_{n=0}^{\infty} x^n = 1 + x + x^2 + x^3 + \cdots && (R = 1)
> \end{aligned}
> ```

New series come from old ones by **substituting**, **multiplying by a power of $x$**, **differentiating** or **integrating**. Inside the radius, all of these are allowed term by term.

### Example 20.4: substitution into the geometric series

Find the series for $\frac{1}{1 + x^2}$ and its radius.

Write $\frac{1}{1 + x^2} = \frac{1}{1 - (-x^2)}$ and replace $x$ by $-x^2$ in the geometric series:

```math
\frac{1}{1 + x^2} = \sum_{n=0}^{\infty} (-x^2)^n = \sum_{n=0}^{\infty} (-1)^n x^{2n} = 1 - x^2 + x^4 - x^6 + \cdots.
```

It converges when $\lvert -x^2\rvert < 1$, that is, $\lvert x\rvert < 1$. So $R = 1$.

![The function 1/(1 + x^2) (thick solid) for −1.6 ≤ x ≤ 1.6, with two partial sums of its series. The shaded band −1 < x < 1 marks where the series converges. Inside it, the dashed partial sum 1 − x^2 + x^4 and the dotted partial sum with terms up to x^10 both hug the curve near 0. Outside it, both partial sums shoot off, one up and one down, while the function stays small and smooth.](../../assets/figures/ch20-partial-sums.svg)

**A puzzle.** The function $\frac{1}{1 + x^2}$ is smooth for **every** real $x$. So why does the series stop converging at $\lvert x\rvert = 1$? Because $1 + z^2 = 0$ at the **complex** points $z = \pm i$, at distance 1 from the center. A power series converges on a disk in the complex plane, and the disk can't reach past a point where the function blows up. [Chapter 22](22-radius-of-convergence.md) uses exactly this to predict the radius of series solutions.

## 20.3 Differentiating term by term

Inside the radius of convergence, a power series can be differentiated term by term, and the result has the **same radius**:

> [!IMPORTANT]
> ```math
> \begin{aligned}
> y &= \sum_{n=0}^{\infty} a_nx^n = a_0 + a_1x + a_2x^2 + a_3x^3 + \cdots \\
> y' &= \sum_{n=1}^{\infty} n\,a_nx^{n-1} = a_1 + 2a_2x + 3a_3x^2 + \cdots \\
> y'' &= \sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-2} = 2a_2 + 6a_3x + 12a_4x^2 + \cdots
> \end{aligned}
> ```

The starting index goes up by one with each derivative because the constant term differentiates to zero. (Starting $y'$ at $n = 0$ isn't wrong, since the $n = 0$ term is $0$, but starting at $n = 1$ avoids the meaningless $x^{-1}$.)

### Example 20.5: the derivative of e^x

With $a_n = \frac{1}{n!}$:

```math
\frac{d}{dx}e^x = \sum_{n=1}^{\infty} \frac{n}{n!}\,x^{n-1} = \sum_{n=1}^{\infty} \frac{x^{n-1}}{(n - 1)!} = 1 + x + \frac{x^2}{2!} + \cdots = e^x. \checkmark
```

## 20.4 Shifting the index

The sums for $y$, $y'$ and $y''$ have different powers ($x^n$, $x^{n-1}$, $x^{n-2}$) and different starting points. To add them, rewrite each so the general term has **the same power $x^n$**.

> [!IMPORTANT]
> **Shifting rule.** To raise the power inside by $k$, replace $n$ by $n + k$ **everywhere** in the term and lower the starting index by $k$:
> ```math
> \sum_{n=n_0}^{\infty} c_n\,x^{n-k} = \sum_{n=n_0-k}^{\infty} c_{n+k}\,x^{n}.
> ```
> **Check:** write out the first term of each version. They must match.

### Example 20.6: shifting y''

Rewrite $`\displaystyle\sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-2}`$ with the power $x^n$.

The power is $x^{n-2}$; we want $x^n$, so replace $n$ by $n + 2$ and lower the start from $2$ to $0$:

```math
\sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-2} = \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^{n}.
```

**Check the first term.** Left, $n = 2$: $2\cdot 1\cdot a_2x^0$. Right, $n = 0$: $2\cdot 1\cdot a_2x^0$ ✓.

The same idea works in the other direction. For example $`x\,y' = \sum_{n=1}^{\infty} n\,a_nx^{n}`$ already has the power $x^n$, while $`x^2y = \sum_{n=0}^{\infty} a_nx^{n+2} = \sum_{n=2}^{\infty} a_{n-2}\,x^n`$.

## 20.5 Combining series

### Example 20.7: no leftover terms

Write $y'' + xy' + y$ as a single series, for $y = \sum_{n=0}^{\infty} a_nx^n$.

**Each piece with power $x^n$.**

```math
\begin{aligned}
y'' &= \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n \\
xy' &= x\sum_{n=1}^{\infty} n\,a_nx^{n-1} = \sum_{n=1}^{\infty} n\,a_nx^n = \sum_{n=0}^{\infty} n\,a_nx^n \\
y &= \sum_{n=0}^{\infty} a_nx^n
\end{aligned}
```

In the middle line we may start at $n = 0$ because that term is $0\cdot a_0 = 0$.

**Add.** All three now start at $n = 0$ with $x^n$:

```math
y'' + xy' + y = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + n\,a_n + a_n\Big]x^n = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + (n + 1)\,a_n\Big]x^n.
```

### Example 20.8: leftover terms

Write $y'' + x^2y$ as a single series.

```math
y'' = \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n, \qquad x^2y = \sum_{n=0}^{\infty} a_nx^{n+2} = \sum_{n=2}^{\infty} a_{n-2}\,x^n.
```

The second sum starts at $n = 2$. **Pull out** the $n = 0$ and $n = 1$ terms of the first sum, so both start at $n = 2$:

```math
y'' + x^2y = \underbrace{2a_2}_{n = 0} + \underbrace{6a_3\,x}_{n = 1} + \sum_{n=2}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + a_{n-2}\Big]x^n.
```

> [!WARNING]
> Only combine sums that start at the **same** index. Peel off the extra early terms first, as above. Forgetting them is the most common error in Chapter 21.

## 20.6 The identity principle

> [!IMPORTANT]
> If $\sum_{n=0}^{\infty} c_nx^n = 0$ for every $x$ in an interval around $0$, then **every** coefficient is zero: $c_n = 0$ for all $n$.

(Set $x = 0$ to get $c_0 = 0$; differentiate and set $x = 0$ to get $c_1 = 0$; and so on. See P20.D1.) This is how a series equation becomes infinitely many ordinary equations.

### Example 20.9: a preview of Chapter 21

Find all power series solutions of $y' = y$.

**Combine.** $`y' - y = \sum_{n=0}^{\infty}\big[(n + 1)\,a_{n+1} - a_n\big]x^n`$, using the shift $y' = \sum_{n=0}^{\infty} (n + 1)a_{n+1}x^n$.

**Identity principle.** Every coefficient is zero:

```math
(n + 1)\,a_{n+1} - a_n = 0 \quad\Rightarrow\quad a_{n+1} = \frac{a_n}{n + 1}.
```

This **recurrence** gives $a_1 = a_0$, $a_2 = \frac{a_1}{2} = \frac{a_0}{2}$, $a_3 = \frac{a_2}{3} = \frac{a_0}{3!}$, and in general $a_n = \frac{a_0}{n!}$. So

```math
y = a_0\sum_{n=0}^{\infty} \frac{x^n}{n!} = a_0\,e^x,
```

the answer we already knew. [Chapter 21](21-series-solutions.md) does the same for equations whose solutions we **don't** know.

---

## Common mistakes

1. **Forgetting the endpoints** when asked for the interval (not just the radius) of convergence.
2. **Shifting the power but not the coefficient**, as in $\sum n(n - 1)a_nx^{n-2} \to \sum n(n - 1)a_nx^n$ (P20.C2). Replace $n$ **everywhere**.
3. **Shifting the index in the wrong direction.** Check by writing out the first term of both versions.
4. **Adding sums with different starting indices** without peeling off the extra terms.
5. **Using the ratio formula when every other coefficient is zero,** as for $\sum x^{2n}$. Then $\frac{a_n}{a_{n+1}}$ is undefined; apply the ratio test to the actual terms instead (P20.D2).
6. **Writing $\frac{1}{1 + x}$ as $\sum x^n$.** Substitute $-x$: it's $\sum (-1)^nx^n$.

## Special cases worth knowing

- **$x\cdot$ (a sum)** only changes the power, not the starting index: $x\sum na_nx^{n-1} = \sum na_nx^n$.
- **Terms that vanish** at the start (like $n a_n$ at $n = 0$) let you lower a starting index for free.
- **Centered at $x_0 \ne 0$:** everything works the same with $x - x_0$ in place of $x$. Chapter 21 shows how to rewrite the coefficients of an equation in powers of $x - x_0$.
- **Radius from complex zeros:** for a rational function like $\frac{1}{1 + x^2}$, the radius about $x_0$ is the distance to the nearest zero of the denominator, complex ones included.

## Exam strategy

- **Ratio test, then endpoints.** Write $R$, then test each endpoint with a named test (harmonic, $p$-series, alternating series, terms not going to $0$).
- **For combining:** (1) write $y$, $y'$, $y''$ with their starting indices, (2) multiply by the coefficients, (3) shift each to $x^n$, (4) peel off terms until all start at the same index, (5) combine.
- **Always check one term** after each shift.

## Summary

- $\sum a_n(x - x_0)^n$ converges for $\lvert x - x_0\rvert < R$, with $R = \lim\lvert a_n/a_{n+1}\rvert$; endpoints need separate checks.
- Known series ($e^x$, $\cos x$, $\sin x$, $\frac{1}{1 - x}$) generate others by substitution, multiplication, differentiation and integration.
- $y' = \sum na_nx^{n-1}$ and $y'' = \sum n(n - 1)a_nx^{n-2}$, same radius.
- To shift: replace $n$ by $n + k$ everywhere and move the start by $k$. Combine only sums with the same power and the same start.
- A series that is identically zero has all coefficients zero.

## Practice

Problems sorted by difficulty: [practice/4-power-series/20-power-series.md](../../practice/4-power-series/20-power-series.md)
Full solutions: [solutions/4-power-series/20-power-series.md](../../solutions/4-power-series/20-power-series.md)

---

[Chapter index](../README.md) · Previous: [19 Convolution](../3-laplace/19-convolution.md) · Next: [21 Series Solutions Near Ordinary Points](21-series-solutions.md)
