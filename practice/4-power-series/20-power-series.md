# Practice 20 · Power Series Review

> Notes: [Chapter 20](../../notes/4-power-series/20-power-series.md) · Solutions: [solutions/4-power-series/20-power-series.md](../../solutions/4-power-series/20-power-series.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Throughout, $y = \sum_{n=0}^{\infty} a_nx^n$ unless a problem says otherwise.

---

## A · Warm-up

**P20.A1.** Find the radius of convergence of each series.

(a) $\displaystyle\sum_{n=0}^{\infty} \frac{x^n}{n + 1}$ (b) $\displaystyle\sum_{n=0}^{\infty} (-2)^nx^n$ (c) $`\displaystyle\sum_{n=0}^{\infty} \frac{x^n}{2^n\,n!}`$

**P20.A2.** Use the series for $e^x$ to write the series for $e^{-x^2}$. What is its radius?

**P20.A3.** Rewrite $`\displaystyle\sum_{n=1}^{\infty} n\,a_nx^{n-1}`$ so that the general term contains $x^n$.

**P20.A4.** Rewrite $\displaystyle\sum_{n=0}^{\infty} a_nx^{n+2}$ so that the general term contains $x^n$.

## B · Core

**P20.B1.** Find the interval of convergence of $`\displaystyle\sum_{n=1}^{\infty} \frac{(x + 1)^n}{n^2\,2^n}`$.

**P20.B2.** Find the interval of convergence of $\displaystyle\sum_{n=1}^{\infty} \frac{(x - 3)^n}{\sqrt n}$.

**P20.B3.** Write $y'' - y$ as a single series $\sum c_nx^n$, and give $c_n$ in terms of the $a$'s.

**P20.B4.** Write $y'' - xy' + 3y$ as a single series.

**P20.B5.** Write $y' - 2xy$ as a single series. Use the identity principle to find a recurrence for the coefficients of a series solution of $y' = 2xy$, and recognize the solution.

<details>
<summary>Hint for B5</summary>

$2xy = \sum_{n=0}^{\infty} 2a_nx^{n+1} = \sum_{n=1}^{\infty} 2a_{n-1}x^n$ starts at $n = 1$, so peel off the $n = 0$ term of $y'$. You should find $a_1 = 0$ and $a_{n+1} = \frac{2a_{n-1}}{n + 1}$.
</details>

## C · Exam-style

**P20.C1.** Consider $L[y] = (1 + x^2)y'' + 2xy' - 2y$.

(a) Write $L[y]$ as a single series and show that $L[y] = 0$ requires $`a_{n+2} = -\dfrac{n - 1}{n + 1}\,a_n`$.

(b) Starting from $a_0 = 0$, $a_1 = 1$, find the solution. Starting from $a_0 = 1$, $a_1 = 0$, find the first four nonzero terms.

(c) Check that $1 + x\arctan x$ has the series you found in (b).

**P20.C2 (spot the error).** A student writes

```math
\sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-2} = \sum_{n=0}^{\infty} n(n - 1)\,a_nx^{n}.
```

Compare the first terms of both sides to show it's wrong, and write the correct version.

**P20.C3.** Integrate the series for $\frac{1}{1 + x}$ term by term to find the series for $\ln(1 + x)$. Find its interval of convergence, and use it to find $\displaystyle\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n}$.

**P20.C4.** Multiply the series for $e^x$ and $\sin x$ to find the terms of $e^x\sin x$ up to $x^5$.

## D · Challenge

**P20.D1.** Suppose $f(x) = \sum_{n=0}^{\infty} c_nx^n$ has radius $R > 0$. Show that $c_n = \dfrac{f^{(n)}(0)}{n!}$, and conclude the identity principle: if $f = 0$ on $(-R, R)$, every $c_n = 0$.

**P20.D2.** The series $\displaystyle\sum_{n=0}^{\infty} \frac{x^{2n}}{4^n}$ has $a_n = 0$ for every odd $n$, so the formula $R = \lim\lvert a_n/a_{n+1}\rvert$ can't be used. Find the radius another way.

**P20.D3.** Show that $y = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!}$ satisfies $y'' = -y$ by differentiating term by term and shifting the index. What function is $y$?

---

[Back to Chapter 20](../../notes/4-power-series/20-power-series.md) · [Solutions](../../solutions/4-power-series/20-power-series.md)
