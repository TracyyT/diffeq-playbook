# Solutions 20 · Power Series Review

> Problems: [practice/4-power-series/20-power-series.md](../../practice/4-power-series/20-power-series.md) · Notes: [Chapter 20](../../notes/4-power-series/20-power-series.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch20_power_series.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | (a) $1$ (b) $\frac{1}{2}$ (c) $\infty$ |
| A2 | $e^{-x^2} = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{n!}$, $R = \infty$ |
| A3 | $`\sum_{n=0}^{\infty} (n + 1)\,a_{n+1}x^n`$ |
| A4 | $`\sum_{n=2}^{\infty} a_{n-2}\,x^n`$ |
| B1 | $[-3, 1]$ |
| B2 | $[2, 4)$ |
| B3 | $c_n = (n + 2)(n + 1)a_{n+2} - a_n$, $n \ge 0$ |
| B4 | $\sum_{n=0}^{\infty}\big[(n + 2)(n + 1)a_{n+2} + (3 - n)a_n\big]x^n$ |
| B5 | $a_1 = 0$, $a_{n+1} = \frac{2a_{n-1}}{n + 1}$; $y = a_0e^{x^2}$ |
| C1 | (b) $y = x$; $y = 1 + x^2 - \frac{x^4}{3} + \frac{x^6}{5} - \cdots$ |
| C2 | $`\sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n`$ |
| C3 | $\ln(1 + x) = \sum_{n=1}^{\infty} \frac{(-1)^{n+1}x^n}{n}$ on $(-1, 1]$; the sum is $\ln 2$ |
| C4 | $x + x^2 + \frac{x^3}{3} - \frac{x^5}{30} + \cdots$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P20.A1

**(a)** $\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{n + 2}{n + 1} \to 1$, so $R = 1$.

**(b)** $\left\lvert\frac{(-2)^n}{(-2)^{n+1}}\right\rvert = \frac{1}{2}$, so $R = \frac{1}{2}$.

**(c)** $`\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{2^{n+1}(n + 1)!}{2^n\,n!} = 2(n + 1) \to \infty`$, so $R = \infty$.

### P20.A2

Replace $x$ by $-x^2$ in $e^x = \sum \frac{x^n}{n!}$:

```math
e^{-x^2} = \sum_{n=0}^{\infty} \frac{(-x^2)^n}{n!} = \sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{n!} = 1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \cdots.
```

The series for $e^x$ converges for every $x$, so this one does too: $R = \infty$.

### P20.A3

The power is $x^{n-1}$; to get $x^n$, replace $n$ by $n + 1$ and lower the start from $1$ to $0$:

```math
\sum_{n=1}^{\infty} n\,a_nx^{n-1} = \sum_{n=0}^{\infty} (n + 1)\,a_{n+1}\,x^n.
```

Check: both start with $a_1x^0$ ✓.

### P20.A4

The power is $x^{n+2}$; to get $x^n$, replace $n$ by $n - 2$ and raise the start from $0$ to $2$:

```math
\sum_{n=0}^{\infty} a_nx^{n+2} = \sum_{n=2}^{\infty} a_{n-2}\,x^n.
```

Check: both start with $a_0x^2$ ✓.

---

## B · Core

### P20.B1

**Radius.** $`\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \frac{(n + 1)^2\,2^{n+1}}{n^2\,2^n} = 2\left(\frac{n + 1}{n}\right)^2 \to 2`$. The center is $-1$, so it converges on $(-3, 1)$.

**Endpoints.**
- $x = 1$: $x + 1 = 2$, terms $\frac{2^n}{n^2 2^n} = \frac{1}{n^2}$. A $p$-series with $p = 2 > 1$: **converges**.
- $x = -3$: $x + 1 = -2$, terms $\frac{(-1)^n}{n^2}$. Converges absolutely: **converges**.

**Interval:** $[-3, 1]$.

### P20.B2

**Radius.** $\left\lvert\frac{a_n}{a_{n+1}}\right\rvert = \sqrt{\frac{n + 1}{n}} \to 1$. Center $3$: converges on $(2, 4)$.

**Endpoints.**
- $x = 4$: terms $\frac{1}{\sqrt n}$, a $p$-series with $p = \frac{1}{2} \le 1$: **diverges**.
- $x = 2$: terms $\frac{(-1)^n}{\sqrt n}$, alternating with $\frac{1}{\sqrt n}$ decreasing to $0$: **converges**.

**Interval:** $[2, 4)$.

### P20.B3

Both pieces already start at $n = 0$ once $y''$ is shifted (Example 20.6):

```math
y'' - y = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} - a_n\Big]x^n.
```

### P20.B4

$`-xy' = -\sum_{n=1}^{\infty} n\,a_nx^n = -\sum_{n=0}^{\infty} n\,a_nx^n`$ (the $n = 0$ term is zero). Then

```math
y'' - xy' + 3y = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} - n\,a_n + 3a_n\Big]x^n = \sum_{n=0}^{\infty}\Big[(n + 2)(n + 1)\,a_{n+2} + (3 - n)\,a_n\Big]x^n.
```

### P20.B5

**Shift.**

```math
y' = \sum_{n=0}^{\infty} (n + 1)\,a_{n+1}\,x^n, \qquad 2xy = \sum_{n=0}^{\infty} 2a_nx^{n+1} = \sum_{n=1}^{\infty} 2a_{n-1}\,x^n.
```

**Combine.** Peel off the $n = 0$ term of $y'$:

```math
y' - 2xy = a_1 + \sum_{n=1}^{\infty}\Big[(n + 1)\,a_{n+1} - 2a_{n-1}\Big]x^n.
```

**Identity principle.** If $y' = 2xy$, every coefficient is zero:

```math
a_1 = 0, \qquad a_{n+1} = \frac{2a_{n-1}}{n + 1}\quad (n \ge 1).
```

The recurrence steps by **two**, so odd and even coefficients separate.
- **Odd:** $a_1 = 0$, so $a_3 = \frac{2a_1}{3} = 0$, and every odd coefficient is $0$.
- **Even:** $a_2 = \frac{2a_0}{2} = a_0$, $a_4 = \frac{2a_2}{4} = \frac{a_0}{2}$, $a_6 = \frac{2a_4}{6} = \frac{a_0}{6}$, and in general $a_{2k} = \frac{a_0}{k!}$.

```math
y = a_0\sum_{k=0}^{\infty} \frac{x^{2k}}{k!} = a_0\,e^{x^2}.
```

(Check by separation of variables: $`\frac{dy}{y} = 2x\,dx`$ gives $y = Ce^{x^2}$ ✓.)

---

## C · Exam-style

### P20.C1

**(a)** Expand $(1 + x^2)y'' = y'' + x^2y''$ and write each piece with $x^n$:

```math
\begin{aligned}
y'' &= \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n, \\
x^2y'' &= \sum_{n=2}^{\infty} n(n - 1)\,a_nx^n = \sum_{n=0}^{\infty} n(n - 1)\,a_nx^n, \\
2xy' &= \sum_{n=0}^{\infty} 2n\,a_nx^n, \\
-2y &= \sum_{n=0}^{\infty} -2a_nx^n.
\end{aligned}
```

(In the second and third lines, the added terms are zero.) The coefficient of $x^n$ is

```math
(n + 2)(n + 1)\,a_{n+2} + \big(n^2 - n + 2n - 2\big)\,a_n = (n + 2)(n + 1)\,a_{n+2} + (n + 2)(n - 1)\,a_n.
```

Setting it to zero and dividing by $(n + 2)(n + 1)$:

```math
a_{n+2} = -\frac{n - 1}{n + 1}\,a_n.
```

**(b)** **With $a_0 = 0$, $a_1 = 1$:** the even coefficients are all $0$. For the odd ones, $n = 1$ gives $a_3 = -\frac{0}{2}a_1 = 0$, so every later odd coefficient is $0$ too. The series stops: $y = x$. (Check: $0 + 2x - 2x = 0$ ✓.)

**With $a_0 = 1$, $a_1 = 0$:** the odd coefficients are $0$, and

```math
a_2 = -\frac{-1}{1}a_0 = 1, \quad a_4 = -\frac{1}{3}a_2 = -\frac{1}{3}, \quad a_6 = -\frac{3}{5}a_4 = \frac{1}{5}, \quad a_8 = -\frac{5}{7}a_6 = -\frac{1}{7}.
```

```math
y = 1 + x^2 - \frac{x^4}{3} + \frac{x^6}{5} - \frac{x^8}{7} + \cdots.
```

**(c)** Integrating $\frac{1}{1 + x^2} = \sum (-1)^nx^{2n}$ term by term gives $\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots$. So

```math
1 + x\arctan x = 1 + x^2 - \frac{x^4}{3} + \frac{x^6}{5} - \cdots,
```

matching (b). The radius is $1$, which fits the zeros $\pm i$ of $1 + x^2$ ([Chapter 22](../../notes/4-power-series/22-radius-of-convergence.md)).

### P20.C2

**First terms.** On the left, $n = 2$ gives $2\cdot 1\cdot a_2x^0 = 2a_2$. On the right, the $n = 0$ and $n = 1$ terms are zero, and $n = 2$ gives $2a_2x^2$. The constant $2a_2$ became $2a_2x^2$, so the two sides differ.

**The error.** The student changed the power and the starting index but not the rest of the term. Replace $n$ by $n + 2$ **everywhere**:

```math
\sum_{n=2}^{\infty} n(n - 1)\,a_nx^{n-2} = \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n.
```

### P20.C3

$\frac{1}{1 + x} = \sum_{n=0}^{\infty} (-1)^nx^n$ for $\lvert x\rvert < 1$. Integrate from $0$ to $x$:

```math
\ln(1 + x) = \sum_{n=0}^{\infty} \frac{(-1)^n x^{n+1}}{n + 1} = \sum_{n=1}^{\infty} \frac{(-1)^{n+1}x^n}{n} = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots.
```

**Radius** $1$ (integration doesn't change it).

**Endpoints.**
- $x = 1$: $\sum \frac{(-1)^{n+1}}{n}$, the alternating harmonic series, **converges**.
- $x = -1$: $\sum \frac{(-1)^{n+1}(-1)^n}{n} = -\sum \frac{1}{n}$, **diverges**.

**Interval** $(-1, 1]$. At $x = 1$ the series converges, and its value is $\ln(1 + 1)$. (A theorem of Abel says a power series that converges at an endpoint equals the limit of the function there.) So

```math
1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots = \ln 2.
```

### P20.C4

Multiply $\left(1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24}\right)\left(x - \frac{x^3}{6} + \frac{x^5}{120}\right)$ and collect by power:

| Power | Products | Coefficient |
|---|---|---|
| $x$ | $1\cdot x$ | $1$ |
| $x^2$ | $x\cdot x$ | $1$ |
| $x^3$ | $\frac{x^2}{2}\cdot x + 1\cdot\left(-\frac{x^3}{6}\right)$ | $\frac12 - \frac16 = \frac13$ |
| $x^4$ | $\frac{x^3}{6}\cdot x + x\cdot\left(-\frac{x^3}{6}\right)$ | $\frac16 - \frac16 = 0$ |
| $x^5$ | $\frac{x^4}{24}\cdot x + \frac{x^2}{2}\cdot\left(-\frac{x^3}{6}\right) + 1\cdot\frac{x^5}{120}$ | $\frac{1}{24} - \frac{1}{12} + \frac{1}{120} = -\frac{1}{30}$ |

```math
e^x\sin x = x + x^2 + \frac{x^3}{3} - \frac{x^5}{30} + \cdots.
```

---

## D · Challenge

### P20.D1

Differentiate term by term $k$ times (allowed inside the radius):

```math
f^{(k)}(x) = \sum_{n=k}^{\infty} n(n - 1)\cdots(n - k + 1)\,c_nx^{n-k}.
```

At $x = 0$ only the $n = k$ term survives: $`f^{(k)}(0) = k!\,c_k`$. So $c_k = \frac{f^{(k)}(0)}{k!}$.

If $f = 0$ on $(-R, R)$, all its derivatives are zero there too, so $f^{(k)}(0) = 0$ and $c_k = 0$ for every $k$.

### P20.D2

The terms are $\frac{x^{2n}}{4^n} = \left(\frac{x^2}{4}\right)^n$, a geometric series in $\frac{x^2}{4}$. It converges exactly when

```math
\frac{x^2}{4} < 1 \iff \lvert x\rvert < 2.
```

So $R = 2$. (Equivalently, apply the ratio test to consecutive **nonzero** terms: $\left\lvert\frac{x^{2n+2}/4^{n+1}}{x^{2n}/4^n}\right\rvert = \frac{x^2}{4}$.)

### P20.D3

The $n = 0$ term is the constant $1$, which differentiates to $0$, so

```math
y'' = \sum_{n=1}^{\infty} \frac{(-1)^n (2n)(2n - 1)\,x^{2n-2}}{(2n)!} = \sum_{n=1}^{\infty} \frac{(-1)^n x^{2n-2}}{(2n - 2)!}.
```

Shift with $n \to n + 1$ (start back at $0$):

```math
y'' = \sum_{n=0}^{\infty} \frac{(-1)^{n+1}x^{2n}}{(2n)!} = -\sum_{n=0}^{\infty} \frac{(-1)^n x^{2n}}{(2n)!} = -y.
```

So $y'' = -y$ with $y(0) = 1$ and $y'(0) = 0$ (no $x^1$ term), which makes $y = \cos x$.

---

[Back to the problems](../../practice/4-power-series/20-power-series.md) · [Back to Chapter 20](../../notes/4-power-series/20-power-series.md)
