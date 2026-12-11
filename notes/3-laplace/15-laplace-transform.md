# 15 · The Laplace Transform

> **Part 3 · Laplace Transforms** · [Chapter index](../README.md)
>
> **Before this chapter:** integration by parts, improper integrals, and limits like $\lim_{A\to\infty} e^{-kA}$. [Chapter 09](../2-second-order/09-constant-coefficients.md) (constant-coefficient equations) helps for motivation but isn't required.
>
> **After this chapter you can:**
> - compute a Laplace transform straight from the definition, including its domain;
> - use linearity and the transform table, doing algebra first (expanding, trig identities) when needed;
> - decide whether a function has a Laplace transform at all;
> - state and use the derivative rule that turns ODEs into algebra.

---

## The idea in one paragraph

The Laplace transform takes a function of time, $f(t)$, and turns it into a function of a new variable, $F(s)$. The point is what it does to derivatives: **differentiating in $t$ becomes multiplying by $s$ in the new world.** So a differential equation in $t$ becomes an *algebra* equation in $s$, which you can solve by rearranging. Then you translate the answer back. This chapter is about the transform itself: what it is, how to compute it, and when it exists. Chapter 16 uses it to solve IVPs.

```mermaid
flowchart LR
    A["ODE for y(t)<br/>(hard: calculus)"] -->|"take the transform"| B["algebra equation for Y(s)<br/>(easy: rearrange)"]
    B -->|"solve for Y(s)"| C["Y(s)"]
    C -->|"transform back"| D["y(t)"]
```

## When to use this chapter

- You're asked for $`\mathcal{L}\{f(t)\}`$, either "from the definition" or using the table.
- You need to know **where** a transform is valid (the domain of $s$), or whether it exists.
- You're about to solve an IVP with Laplace transforms and want the derivative rule.

---

## 15.1 The definition

> [!IMPORTANT]
> For a function $f(t)$ defined for $t \ge 0$, its **Laplace transform** is
> ```math
> \mathcal{L}\{f(t)\} = F(s) = \int_0^\infty e^{-st} f(t)\,dt,
> ```
> for those real $s$ where the integral converges.

Read it as: multiply $f$ by the decaying weight $e^{-st}$, then find the total area under the result. Each value of $s$ gives one number, so $F$ is a function of $s$.

**The "where it converges" part matters.** The integral goes to $\infty$, so it's an improper integral:

```math
\int_0^\infty g(t)\,dt = \lim_{A\to\infty}\int_0^A g(t)\,dt,
```

and it only counts if that limit exists (is a finite number). For most functions it works for some $s$ and fails for others. **Always state the values of $s$ where your answer is valid.**

The limit you'll use over and over:

```math
\lim_{A\to\infty} e^{-kA} =
\begin{cases}
0, & k > 0,\\
1, & k = 0,\\
\infty, & k < 0.
\end{cases}
```

## 15.2 Computing transforms from the definition

### Example 15.1: the constant function 1

**Solution.** For $s \ne 0$:

```math
\int_0^A e^{-st}\,dt = \left[-\frac{e^{-st}}{s}\right]_{t=0}^{t=A} = -\frac{e^{-sA}}{s} - \left(-\frac{1}{s}\right) = \frac{1 - e^{-sA}}{s}.
```

Now let $A \to \infty$. If $s > 0$, then $e^{-sA} \to 0$ and the limit is $1/s$. If $s < 0$, $e^{-sA} \to \infty$ and the integral diverges. If $s = 0$ the integral is $`\int_0^A 1\,dt = A \to \infty`$, which also diverges.

```math
\mathcal{L}\{1\} = \frac{1}{s}, \qquad s > 0.
```

### Example 15.2: the exponential e^(at)

**Solution.** Combine the exponentials first: $e^{-st}e^{at} = e^{-(s-a)t}$. This is Example 15.1 with $s$ replaced by $s - a$:

```math
\int_0^A e^{-(s-a)t}\,dt = \frac{1 - e^{-(s-a)A}}{s - a}, \qquad s \ne a.
```

As $A \to \infty$ this tends to $\frac{1}{s-a}$ exactly when $s - a > 0$. For $s \le a$ it diverges (check $s = a$ separately: the integrand is 1).

```math
\mathcal{L}\{e^{at}\} = \frac{1}{s - a}, \qquad s > a.
```

**Why the domain is $s > a$.** The weight $e^{-st}$ has to beat the growth of $e^{at}$. If it doesn't, the area is infinite:

![The integrand e^(−st)·e^t for three values of s. For s = 0.5 (dotted) it grows without bound, so the area is infinite. For s = 1 (dashed) it is flat at height 1, so the area is still infinite. For s = 2 (solid) it decays like e^(−t), and the shaded area under it is 1.](../../assets/figures/ch15-domain-of-s.svg)

### Example 15.3: f(t) = t, using integration by parts

**Solution.** Take $u = t$ and $dv = e^{-st}dt$, so $du = dt$ and $v = -\frac{1}{s}e^{-st}$ (for $s \ne 0$):

```math
\int_0^A t\,e^{-st}\,dt = \Big[-\frac{t}{s}e^{-st}\Big]_0^A + \frac{1}{s}\int_0^A e^{-st}\,dt
= -\frac{A\,e^{-sA}}{s} + \frac{1}{s}\cdot\frac{1 - e^{-sA}}{s}.
```

As $A \to \infty$ with $s > 0$: the second term tends to $\frac{1}{s^2}$. The first term is $`\frac{A}{s\,e^{sA}}`$, and an exponential beats any power of $A$, so it tends to 0. (L'Hôpital: $\lim A/e^{sA} = \lim 1/(s e^{sA}) = 0$.)

```math
\mathcal{L}\{t\} = \frac{1}{s^2}, \qquad s > 0.
```

Repeating the same idea gives the general pattern $`\mathcal{L}\{t^n\} = n!/s^{n+1}`$ for $s > 0$ (Practice P15.D1 asks you to show why).

### Example 15.4: cos(bt), integrating by parts twice

Let $`I = \displaystyle\int_0^\infty e^{-st}\cos(bt)\,dt`$ with $s > 0$ and $b > 0$.

**First integration by parts.** $u = e^{-st}$, $`dv = \cos(bt)\,dt`$, so $`du = -s\,e^{-st}dt`$ and $v = \frac{1}{b}\sin(bt)$:

```math
I = \Big[\frac{1}{b}e^{-st}\sin(bt)\Big]_0^\infty + \frac{s}{b}\int_0^\infty e^{-st}\sin(bt)\,dt = 0 + \frac{s}{b}\int_0^\infty e^{-st}\sin(bt)\,dt.
```

The boundary term is 0 at both ends: $\sin 0 = 0$, and $e^{-st} \to 0$ while $\sin$ stays bounded.

**Second integration by parts.** $u = e^{-st}$, $`dv = \sin(bt)\,dt`$, so $v = -\frac{1}{b}\cos(bt)$:

```math
\int_0^\infty e^{-st}\sin(bt)\,dt = \Big[-\frac{1}{b}e^{-st}\cos(bt)\Big]_0^\infty - \frac{s}{b}\int_0^\infty e^{-st}\cos(bt)\,dt = \frac{1}{b} - \frac{s}{b}\,I.
```

At $t = 0$ the bracket is $-\frac{1}{b}$, and we subtract it, which gives $+\frac{1}{b}$.

**The trick: the original integral came back. Solve for it.**

```math
I = \frac{s}{b}\left(\frac{1}{b} - \frac{s}{b}I\right) = \frac{s}{b^2} - \frac{s^2}{b^2}I
\quad\Longrightarrow\quad
I\left(1 + \frac{s^2}{b^2}\right) = \frac{s}{b^2}
\quad\Longrightarrow\quad
I = \frac{s}{s^2 + b^2}.
```

```math
\mathcal{L}\{\cos bt\} = \frac{s}{s^2 + b^2}, \qquad s > 0.
```

The same steps give $`\mathcal{L}\{\sin bt\} = \dfrac{b}{s^2 + b^2}`$. Section 15.6 shows a much faster way to get one from the other.

### Example 15.5: a function that turns off

Find the transform of $f(t) = 2$ for $0 \le t < 3$ and $f(t) = 0$ for $t \ge 3$.

**Solution.** Split the integral where $f$ changes. The second piece is 0:

```math
F(s) = \int_0^3 2e^{-st}\,dt + \int_3^\infty 0\,dt = \left[-\frac{2}{s}e^{-st}\right]_0^3 = \frac{2\left(1 - e^{-3s}\right)}{s}, \qquad s \ne 0.
```

At $s = 0$ the integral is just $`\int_0^3 2\,dt = 6`$, which is also the limit of the formula as $s \to 0$.

**The domain is every real $s$.** The integral only runs over $[0, 3]$, so nothing can blow up. That's the general lesson: **the domain of $s$ is decided by how $f$ behaves as $t \to \infty$.** A function that eventually stops, or stays bounded, causes no trouble; a growing one does.

(Chapter 17 gets the same answer faster using step functions: $f = 2 - 2u_3(t)$.)

## 15.3 Linearity and domains

Integrals split over sums and pull out constants, so transforms do too:

> [!IMPORTANT]
> **Linearity.** $`\mathcal{L}\{a f + b g\} = a\,\mathcal{L}\{f\} + b\,\mathcal{L}\{g\}`$.
> If $`\mathcal{L}\{f\}`$ is valid for $s > a_1$ and $`\mathcal{L}\{g\}`$ for $s > a_2$, the combination is valid for $s > \max(a_1, a_2)$: where **both** pieces work.

### Example 15.6: three pieces

Find $`\mathcal{L}\{3 - 4e^{2t} + 5\sin 3t\}`$.

**Solution.**

```math
\mathcal{L}\{3\} = \frac{3}{s}\ (s>0), \qquad
\mathcal{L}\{4e^{2t}\} = \frac{4}{s-2}\ (s>2), \qquad
\mathcal{L}\{5\sin 3t\} = 5\cdot\frac{3}{s^2+9} = \frac{15}{s^2+9}\ (s>0).
```

```math
F(s) = \frac{3}{s} - \frac{4}{s-2} + \frac{15}{s^2+9}, \qquad s > 2.
```

The domain is the most restrictive one, $s > \max(0, 2, 0) = 2$.

> [!WARNING]
> Linearity covers sums and constant multiples **only**. The transform of a product is *not* the product of transforms: $`\mathcal{L}\{fg\} \ne \mathcal{L}\{f\}\,\mathcal{L}\{g\}`$. Quick counterexample: $`\mathcal{L}\{1\cdot 1\} = 1/s`$, but $`\mathcal{L}\{1\}\mathcal{L}\{1\} = 1/s^2`$. (The product rule for transforms involves *convolution*, [Chapter 19](19-convolution.md).)

## 15.4 The table, and doing algebra first

In practice you rarely integrate from scratch. You use a table like this one. Every entry can be derived the way Section 15.2 did.

| $f(t)$ | $`F(s) = \mathcal{L}\{f(t)\}`$ | valid for |
|---|---|---|
| $1$ | $\dfrac{1}{s}$ | $s > 0$ |
| $t^n$ ($n = 1, 2, \ldots$) | $\dfrac{n!}{s^{n+1}}$ | $s > 0$ |
| $e^{at}$ | $\dfrac{1}{s-a}$ | $s > a$ |
| $\sin bt$ | $\dfrac{b}{s^2 + b^2}$ | $s > 0$ |
| $\cos bt$ | $\dfrac{s}{s^2 + b^2}$ | $s > 0$ |
| $\sinh bt$ | $\dfrac{b}{s^2 - b^2}$ | $s > \lvert b\rvert$ |
| $\cosh bt$ | $\dfrac{s}{s^2 - b^2}$ | $s > \lvert b\rvert$ |
| $t^n e^{at}$ | $\dfrac{n!}{(s-a)^{n+1}}$ | $s > a$ |
| $e^{at}\sin bt$ | $\dfrac{b}{(s-a)^2 + b^2}$ | $s > a$ |
| $e^{at}\cos bt$ | $\dfrac{s-a}{(s-a)^2 + b^2}$ | $s > a$ |
| $u_c(t)$ | $\dfrac{e^{-cs}}{s}$ | $s > 0$ |
| $\delta(t - c)$ | $e^{-cs}$ | all $s$ |

The last three rows of the main block come from the s-shift rule, and the step and delta rows from Chapters 17 and 18.

> [!TIP]
> Notice the pattern: **sine has the constant $b$ on top, cosine has $s$ on top.** And $\sinh$/$\cosh$ look the same with $+b^2$ changed to $-b^2$. Remembering those two facts covers half the table.

**The table only matches functions in exactly these forms.** When a function isn't in the table, rewrite it until it's a sum of table entries.

### Example 15.7: algebra before the table

**(a)** $`\mathcal{L}\{(2t - 1)^2\}`$. There's no row for a squared binomial, so expand: $(2t-1)^2 = 4t^2 - 4t + 1$.

```math
\mathcal{L}\{4t^2 - 4t + 1\} = 4\cdot\frac{2}{s^3} - 4\cdot\frac{1}{s^2} + \frac{1}{s} = \frac{8}{s^3} - \frac{4}{s^2} + \frac{1}{s}, \qquad s > 0.
```

**(b)** $`\mathcal{L}\{\cos^2 t\}`$. There's no row for a squared cosine, so use the double-angle identity $\cos^2 t = \frac{1}{2}(1 + \cos 2t)$:

```math
\mathcal{L}\{\cos^2 t\} = \frac{1}{2}\cdot\frac{1}{s} + \frac{1}{2}\cdot\frac{s}{s^2+4} = \frac{s^2 + 2}{s\,(s^2+4)}, \qquad s > 0.
```

(Combining over the common denominator: $\frac{(s^2+4) + s^2}{2s(s^2+4)} = \frac{2s^2+4}{2s(s^2+4)}$.)

**(c)** Where $\cosh$ comes from. Write $\cosh bt = \frac{1}{2}\left(e^{bt} + e^{-bt}\right)$ and use the exponential row twice:

```math
\mathcal{L}\{\cosh bt\} = \frac{1}{2}\left(\frac{1}{s-b} + \frac{1}{s+b}\right) = \frac{1}{2}\cdot\frac{(s+b) + (s-b)}{s^2 - b^2} = \frac{s}{s^2 - b^2}.
```

The first piece needs $s > b$ and the second $s > -b$. For $b > 0$ together that's $s > b$.

Useful identities to keep handy:

```math
\sin^2\theta = \tfrac{1}{2}(1 - \cos 2\theta), \qquad
\cos^2\theta = \tfrac{1}{2}(1 + \cos 2\theta), \qquad
\sin\theta\cos\theta = \tfrac{1}{2}\sin 2\theta.
```

## 15.5 When does a transform exist?

Not every function has one. Two things can go wrong: $f$ can grow too fast as $t \to \infty$, or $f$ can blow up at some finite time.

> [!IMPORTANT]
> **Existence.** Suppose
> 1. $f$ is **piecewise continuous** on every interval $[0, A]$: finitely many jumps, and no vertical asymptotes; and
> 2. $f$ is of **exponential order**: there are constants $K$, $a$, $M$ with $|f(t)| \le K e^{at}$ for all $t \ge M$.
>
> Then $`\mathcal{L}\{f\}`$ exists for all $s > a$.

In words: if $f$ eventually grows no faster than some exponential, the weight $e^{-st}$ can beat it once $s$ is big enough.

### Example 15.8: which of these have transforms?

- **$t^3$: yes.** Any power is eventually smaller than $e^{t}$. For instance, $t^3 \le e^t$ for all $t \ge 5$ ($125 \le e^5 \approx 148$, and $e^t$ grows faster from there). So $a$ can be any positive number, and the transform exists for $s > 0$.
- **$\sin(t^2)$: yes.** It's bounded by $1 = e^{0\cdot t}$, so $a = 0$ works.
- **$e^{t^2}$: no.** For any fixed $s$, the exponent of $e^{-st}e^{t^2} = e^{t^2 - st}$ goes to $+\infty$, so the integrand itself goes to infinity and the area can't be finite. No exponential $e^{at}$ keeps up with $e^{t^2}$.
- **$\tan t$: no.** It has vertical asymptotes at $t = \pi/2, 3\pi/2, \ldots$, so it isn't piecewise continuous, and the integral diverges near each one.

> [!NOTE]
> The conditions are *sufficient*, not necessary. A function can fail them and still have a transform. For this course, the theorem is how you justify that a transform exists, and the two failure modes above are the standard examples of when it doesn't.

## 15.6 The derivative rule: why this transform is useful

Here's the property that makes the Laplace transform worth learning.

> [!IMPORTANT]
> **Derivative rule.** If $f$ is continuous, $f'$ is piecewise continuous, and $f$ is of exponential order, then
> ```math
> \mathcal{L}\{f'\} = s\,F(s) - f(0),
> \qquad
> \mathcal{L}\{f''\} = s^2F(s) - s\,f(0) - f'(0).
> ```

**Why.** Integrate by parts with $u = e^{-st}$ and $`dv = f'(t)\,dt`$:

```math
\int_0^A e^{-st}f'(t)\,dt = \Big[e^{-st}f(t)\Big]_0^A + s\int_0^A e^{-st}f(t)\,dt = e^{-sA}f(A) - f(0) + s\int_0^A e^{-st}f(t)\,dt.
```

Exponential order guarantees $e^{-sA}f(A) \to 0$ for large enough $s$, so as $A \to \infty$ we get $sF(s) - f(0)$. For $f''$, apply the rule twice: $`\mathcal{L}\{f''\} = s\,\mathcal{L}\{f'\} - f'(0) = s\big(sF - f(0)\big) - f'(0)`$.

**What it means.** Differentiation in $t$ becomes multiplication by $s$, plus the initial value. The initial conditions of an IVP get built in automatically. That's exactly what Chapter 16 uses.

### Example 15.9: getting cos from sin for free

Use the derivative rule to find $`\mathcal{L}\{\cos bt\}`$ from $`\mathcal{L}\{\sin bt\} = \dfrac{b}{s^2+b^2}`$.

**Solution.** Let $f(t) = \sin bt$. Then $f'(t) = b\cos bt$ and $f(0) = 0$. The rule says

```math
\mathcal{L}\{b\cos bt\} = s\cdot\frac{b}{s^2 + b^2} - 0
\quad\Longrightarrow\quad
\mathcal{L}\{\cos bt\} = \frac{s}{s^2 + b^2}.
```

Compare that one line with the two integrations by parts in Example 15.4.

---

## Common mistakes

1. **No domain.** "$1/(s-2)$" is incomplete; write "$1/(s-2)$, $s > 2$". For sums, use the most restrictive domain.
2. **Wrong domain direction.** $`\mathcal{L}\{e^{2t}\}`$ is valid for $s > 2$, not "$s \ne 2$". For $s < 2$ the integral diverges even though the formula $1/(s-2)$ still gives a number.
3. **Transforming a product as a product of transforms.** $`\mathcal{L}\{t\sin t\} \ne \mathcal{L}\{t\}\,\mathcal{L}\{\sin t\}`$. Expand or use an identity first, or use a table entry that matches the product exactly (like $t^n e^{at}$).
4. **Swapping sine and cosine.** Sine has $b$ on top; cosine has $s$ on top.
5. **Forgetting the constant inside.** $`\mathcal{L}\{\sin 3t\} = 3/(s^2+9)`$, not $1/(s^2+9)$. And $`\mathcal{L}\{5\sin 3t\} = 15/(s^2+9)`$.
6. **Mishandling the boundary term** in "from the definition" problems. Evaluate it at both ends, and show the $t \to \infty$ end really goes to 0 (an exponential beats any power).
7. **Sign slips in the derivative rule.** It's $sF - f(0)$, minus, and for $f''$ both initial values are subtracted: $s^2F - sf(0) - f'(0)$.

## Special cases worth knowing

- **Functions that switch off.** If $f(t) = 0$ for all large $t$, the transform exists for **every** real $s$ (Example 15.5).
- **$s = a$ in $`\mathcal{L}\{e^{at}\}`$.** The integrand is exactly 1 and the area is infinite, so $s = a$ is excluded, not just "where the formula breaks".
- **Bounded functions** like $\sin(t^2)$ or $\cos(e^t)$ always have transforms for $s > 0$, even if you can't compute them in closed form.
- **Constants:** $`\mathcal{L}\{k\} = k/s`$, $s > 0$.

## Exam strategy

- **"From the definition" means show the limit.** Write $\int_0^A$, compute, then take $A \to \infty$ and say which $s$ make it converge. Using the table there loses most of the credit.
- **Otherwise, don't integrate.** Rewrite the function as a sum of table entries (expand, use identities), then read off each piece.
- **Keep a running domain** as you transform term by term, and state the final one at the end.
- **Check one value when you can.** If $f \ge 0$, then $F(s)$ must be positive for $s$ in the domain. A negative value means a sign error.

## Summary

- $`\mathcal{L}\{f\} = \int_0^\infty e^{-st}f(t)\,dt`$, valid only where the improper integral converges. Always state the domain.
- Compute from the definition with $\int_0^A$ and a limit; integration by parts handles powers, and "integrate twice and solve" handles sines and cosines.
- Linearity works for sums and constant multiples, never products. The domain of a sum is the most restrictive domain.
- Use the table after rewriting: expand powers, use trig identities, write $\cosh$/$\sinh$ as exponentials.
- A transform exists if $f$ is piecewise continuous and of exponential order. $e^{t^2}$ and $\tan t$ are the standard failures.
- **Derivative rule:** $`\mathcal{L}\{f'\} = sF - f(0)`$ and $`\mathcal{L}\{f''\} = s^2F - sf(0) - f'(0)`$. This is what turns ODEs into algebra.

## Practice

Problems sorted by difficulty: [practice/3-laplace/15-laplace-transform.md](../../practice/3-laplace/15-laplace-transform.md)
Full solutions: [solutions/3-laplace/15-laplace-transform.md](../../solutions/3-laplace/15-laplace-transform.md)

---

[Chapter index](../README.md) · Previous: [14 Spring–Mass Systems](../2-second-order/14-spring-mass.md) · Next: [16 Inverse Transforms and IVPs](16-inverse-transforms-ivps.md)
