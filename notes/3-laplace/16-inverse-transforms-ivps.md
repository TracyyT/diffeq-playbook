# 16 · Inverse Transforms and Solving IVPs

> **Part 3 · Laplace Transforms** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 15 (the Laplace transform)](15-laplace-transform.md), especially the table and the derivative rule. Partial fractions from Calculus II help; this chapter reviews them.
>
> **After this chapter you can:**
> - break a rational function into partial fractions of the right form, for every kind of denominator;
> - complete the square and split the numerator so each piece matches a table row;
> - invert transforms, including whole families where a parameter changes the type of root;
> - solve linear IVPs with constant coefficients from start to finish with Laplace transforms.

---

## The idea in one paragraph

Chapter 15 went from $f(t)$ to $F(s)$. To solve an ODE you also need to come **back**: after transforming, you solve an algebra problem for $Y(s)$, and the answer you want is the function $y(t)$ whose transform is $Y(s)$. Going back is mostly pattern-matching against the table. The catch is that $Y(s)$ rarely looks like a table entry. It's usually a fraction with a messy denominator. **Partial fractions** break it into simple pieces that *do* match the table. This chapter is about doing that reliably, and then putting the whole IVP method together.

## When to use this chapter

- You have $F(s)$ and need $f(t)$.
- $F(s)$ is a ratio of polynomials whose denominator factors (or doesn't) in any of the usual ways.
- You're solving a linear constant-coefficient IVP and want a method that uses the initial conditions automatically, with no guessing of solution forms.

---

## 16.1 The inverse transform

> [!IMPORTANT]
> If $`\mathcal{L}\{f(t)\} = F(s)`$, we write $`f(t) = \mathcal{L}^{-1}\{F(s)\}`$, the **inverse Laplace transform** of $F$.
>
> **Uniqueness:** two continuous functions with the same Laplace transform are the same function. So if you find *any* continuous $f$ whose transform is $F$, it's *the* answer.

Like $\mathcal{L}$, the inverse is linear: $`\mathcal{L}^{-1}\{aF + bG\} = a\,\mathcal{L}^{-1}\{F\} + b\,\mathcal{L}^{-1}\{G\}`$. So the job is always the same: **split $F$ into a sum of table entries (times constants), then read off each one.**

The table is the one in [Chapter 15](15-laplace-transform.md#154-the-table-and-doing-algebra-first). Read backwards, the rows you'll use most are:

| If you see | it came from |
|---|---|
| $\dfrac{1}{s - a}$ | $e^{at}$ |
| $\dfrac{1}{(s - a)^{n+1}}$ | $\dfrac{t^n e^{at}}{n!}$ |
| $\dfrac{s - a}{(s - a)^2 + b^2}$ | $e^{at}\cos bt$ |
| $\dfrac{b}{(s - a)^2 + b^2}$ | $e^{at}\sin bt$ |

With $a = 0$ these give $1$, $t^n/n!$, $\cos bt$, and $\sin bt$.

> [!TIP]
> Notice the $n!$ in the second row. $\dfrac{1}{(s-3)^4}$ is $\dfrac{1}{3!}\cdot\dfrac{3!}{(s-3)^4}$, so it inverts to $\dfrac{t^3e^{3t}}{6}$. Fix the constant first, then read the table.

## 16.2 Partial fractions: choosing the right form

Partial fractions only work on **proper** fractions, where the numerator's degree is less than the denominator's. In Laplace problems that's almost always the case. Then factor the denominator as far as possible over the real numbers. Each factor contributes terms like this:

| Factor in the denominator | Terms it contributes | Inverts to |
|---|---|---|
| $(s - r)$, appearing once | $\dfrac{A}{s - r}$ | $Ae^{rt}$ |
| $(s - r)^2$, a repeated root | $\dfrac{A}{s - r} + \dfrac{B}{(s - r)^2}$ | $Ae^{rt} + Bte^{rt}$ |
| $(s - r)^3$ | $\dfrac{A}{s - r} + \dfrac{B}{(s - r)^2} + \dfrac{C}{(s-r)^3}$ | $Ae^{rt} + Bte^{rt} + \tfrac{C}{2}t^2e^{rt}$ |
| $s^2 + ps + q$ with no real roots | $\dfrac{As + B}{s^2 + ps + q}$ | complete the square, then cos and sin |

> [!WARNING]
> A repeated factor needs **every** power, from 1 up to its multiplicity. Writing only $\dfrac{B}{(s-r)^2}$ and forgetting $\dfrac{A}{s - r}$ is the most common partial-fraction error, and the resulting system of equations has no solution.

**How to tell a quadratic is irreducible:** compute its discriminant $p^2 - 4q$. Positive means two real roots (factor it). Zero means a repeated root, a perfect square. Negative means it's irreducible, so complete the square.

### Finding the constants

Three techniques, from fastest to most general:

1. **Cover-up (distinct linear factors).** To find the coefficient of $\frac{1}{s - r}$, cover the factor $(s - r)$ in the original fraction and plug $s = r$ into what's left. For a repeated factor $(s - r)^m$, cover-up gives only the **top** coefficient, the one over $(s - r)^m$.
2. **Plug in convenient values of $s$** after clearing denominators.
3. **Compare coefficients** of each power of $s$ after clearing denominators. This always works, and it's how you finish off whatever the first two methods didn't get.

## 16.3 Worked inversions, one for each case

### Example 16.1: distinct real roots

Find $`\mathcal{L}^{-1}\left\{\dfrac{3s+1}{(s-1)(s+2)}\right\}`$.

**Solution.** The form is $\dfrac{A}{s-1} + \dfrac{B}{s+2}$. Use cover-up:

```math
A = \left.\frac{3s+1}{s+2}\right|_{s=1} = \frac{4}{3},
\qquad
B = \left.\frac{3s+1}{s-1}\right|_{s=-2} = \frac{-5}{-3} = \frac{5}{3}.
```

```math
\mathcal{L}^{-1}\left\{\frac{3s+1}{(s-1)(s+2)}\right\} = \frac{4}{3}e^{t} + \frac{5}{3}e^{-2t}.
```

**Why cover-up works.** Multiply $\dfrac{3s+1}{(s-1)(s+2)} = \dfrac{A}{s-1} + \dfrac{B}{s+2}$ by $(s - 1)$ to get $\dfrac{3s+1}{s+2} = A + \dfrac{B(s-1)}{s+2}$. At $s = 1$ the $B$ term vanishes, leaving $A$.

### Example 16.2: a repeated root, the fast way

Find $`\mathcal{L}^{-1}\left\{\dfrac{2s+3}{(s+1)^2}\right\}`$.

**Solution.** The form is $\dfrac{A}{s+1} + \dfrac{B}{(s+1)^2}$. When the *only* factor is a power of $(s - r)$, there's a shortcut: **rewrite the numerator in powers of $(s - r)$**. Here $2s + 3 = 2(s + 1) + 1$:

```math
\frac{2s+3}{(s+1)^2} = \frac{2(s+1) + 1}{(s+1)^2} = \frac{2}{s+1} + \frac{1}{(s+1)^2}.
```

```math
\mathcal{L}^{-1}\left\{\frac{2s+3}{(s+1)^2}\right\} = 2e^{-t} + te^{-t}.
```

### Example 16.3: a repeated root together with another factor

Find $`\mathcal{L}^{-1}\left\{\dfrac{8}{s(s-2)^2}\right\}`$.

**Solution.** The form needs all powers of $(s - 2)$:

```math
\frac{8}{s(s-2)^2} = \frac{A}{s} + \frac{B}{s-2} + \frac{C}{(s-2)^2}.
```

**Cover-up for $A$ and $C$.** $A$: cover $s$, set $s = 0$: $\dfrac{8}{(0-2)^2} = 2$. $C$ (the top power of $(s-2)$): cover $(s-2)^2$, set $s = 2$: $\dfrac{8}{2} = 4$.

**Compare coefficients for $B$.** Clear denominators:

```math
8 = A(s-2)^2 + Bs(s-2) + Cs.
```

The left side has no $s^2$ term. On the right, the $s^2$ terms are $As^2 + Bs^2$. So $A + B = 0$, giving $B = -2$.

```math
\mathcal{L}^{-1}\left\{\frac{8}{s(s-2)^2}\right\} = 2 - 2e^{2t} + 4te^{2t}.
```

**Check one value.** Put $s = 1$ in both forms. The original gives $\frac{8}{1\cdot 1} = 8$. The decomposition gives $\frac{2}{1} + \frac{-2}{-1} + \frac{4}{1} = 2 + 2 + 4 = 8$ ✓.

### Example 16.4: an irreducible quadratic

Find $`\mathcal{L}^{-1}\left\{\dfrac{2s-1}{s^2 - 4s + 13}\right\}`$.

**Step 1: confirm it's irreducible.** The discriminant is $16 - 52 = -36 < 0$, so there's nothing to factor.

**Step 2: complete the square.** Half of $-4$ is $-2$, and $(-2)^2 = 4$:

```math
s^2 - 4s + 13 = (s^2 - 4s + 4) + 9 = (s-2)^2 + 3^2.
```

So $a = 2$ and $b = 3$.

**Step 3: split the numerator** into (a multiple of $s - 2$) plus (a multiple of $b = 3$). Write $2s - 1 = 2(s - 2) + 3$, and check it: $2s - 4 + 3 = 2s - 1$ ✓.

```math
\frac{2s-1}{(s-2)^2+3^2} = 2\cdot\frac{s-2}{(s-2)^2+3^2} + 1\cdot\frac{3}{(s-2)^2+3^2}.
```

**Step 4: read the table.**

```math
\mathcal{L}^{-1}\left\{\frac{2s-1}{s^2-4s+13}\right\} = 2e^{2t}\cos 3t + e^{2t}\sin 3t.
```

### Example 16.5: a linear factor times an irreducible quadratic

Find $`\mathcal{L}^{-1}\left\{\dfrac{3s^2+2s+2}{(s+1)(s^2+1)}\right\}`$.

**Solution.** The form is $\dfrac{A}{s+1} + \dfrac{Bs + C}{s^2 + 1}$.

**Cover-up for $A$** (it works for the linear factor even with a quadratic present):

```math
A = \left.\frac{3s^2+2s+2}{s^2+1}\right|_{s=-1} = \frac{3 - 2 + 2}{2} = \frac{3}{2}.
```

**Compare coefficients for $B$ and $C$.** Clear denominators:

```math
3s^2 + 2s + 2 = A(s^2 + 1) + (Bs + C)(s + 1) = (A + B)s^2 + (B + C)s + (A + C).
```

- $s^2$: $A + B = 3$, so $B = \frac{3}{2}$.
- constant: $A + C = 2$, so $C = \frac{1}{2}$.
- $s$ (as a check): $B + C = 2$ ✓.

```math
\frac{3s^2+2s+2}{(s+1)(s^2+1)} = \frac{3/2}{s+1} + \frac{3}{2}\cdot\frac{s}{s^2+1} + \frac{1}{2}\cdot\frac{1}{s^2+1},
```

```math
\mathcal{L}^{-1}\{\cdots\} = \frac{3}{2}e^{-t} + \frac{3}{2}\cos t + \frac{1}{2}\sin t.
```

### Example 16.6: one formula, three cases

Find $`\mathcal{L}^{-1}\left\{\dfrac{s+5}{s^2+4s+k}\right\}`$ for $k = 3$, $k = 4$, and $k = 8$.

**The key observation.** The discriminant $16 - 4k$ decides everything. It's positive for $k = 3$ (two real roots), zero for $k = 4$ (repeated root), and negative for $k = 8$ (complex roots). Same numerator, three different methods.

**$k = 3$:** $s^2 + 4s + 3 = (s+1)(s+3)$. Cover-up: at $s = -1$, $\frac{4}{2} = 2$; at $s = -3$, $\frac{2}{-2} = -1$.

```math
\mathcal{L}^{-1} = 2e^{-t} - e^{-3t}.
```

**$k = 4$:** $s^2 + 4s + 4 = (s+2)^2$. Rewrite the numerator around $-2$: $s + 5 = (s + 2) + 3$.

```math
\frac{(s+2) + 3}{(s+2)^2} = \frac{1}{s+2} + \frac{3}{(s+2)^2}
\quad\Longrightarrow\quad
\mathcal{L}^{-1} = e^{-2t} + 3te^{-2t}.
```

**$k = 8$:** $s^2 + 4s + 8 = (s+2)^2 + 2^2$. Split the numerator: $s + 5 = (s+2) + \frac{3}{2}\cdot 2$.

```math
\mathcal{L}^{-1} = e^{-2t}\cos 2t + \tfrac{3}{2}e^{-2t}\sin 2t.
```

![The three inverse transforms from Example 16.6 plotted for 0 ≤ t ≤ 4. All three start at 1. The dotted curve (k = 3, two real roots) decays most slowly. The dashed curve (k = 4, repeated root) decays a bit faster. The solid curve (k = 8, complex roots) drops fastest, dips slightly below zero around t = 1.7, then settles to 0.](../../assets/figures/ch16-parameter-sweep.svg)

Complex roots show up as oscillation: the $k = 8$ curve crosses zero. Real roots give pure exponential decay.

## 16.4 Solving IVPs

> [!IMPORTANT]
> **The method.**
> 1. Take $\mathcal{L}$ of both sides. Use the derivative rule, $`\mathcal{L}\{y'\} = sY - y(0)`$ and $`\mathcal{L}\{y''\} = s^2Y - sy(0) - y'(0)`$, and plug in the initial conditions right away.
> 2. Collect the $Y$ terms and solve for $Y(s)$.
> 3. Split $Y(s)$ into partial fractions.
> 4. Invert term by term.
> 5. Check: initial conditions, and (if time allows) substitute back.

### Example 16.7: two real roots

Solve $y'' + y' - 6y = 0$, $y(0) = 1$, $y'(0) = 8$.

**Step 1: transform.**

```math
\big(s^2Y - s\cdot 1 - 8\big) + \big(sY - 1\big) - 6Y = 0.
```

**Step 2: solve for $Y$.** Collect: $(s^2 + s - 6)Y - s - 9 = 0$, so

```math
Y(s) = \frac{s + 9}{s^2 + s - 6} = \frac{s+9}{(s+3)(s-2)}.
```

**Step 3: cover-up.** At $s = 2$: $\frac{11}{5}$. At $s = -3$: $\frac{6}{-5} = -\frac{6}{5}$.

**Step 4: invert.**

```math
y(t) = \frac{11}{5}e^{2t} - \frac{6}{5}e^{-3t}.
```

**Step 5: check.** $y(0) = \frac{11}{5} - \frac{6}{5} = 1$ ✓. $y'(0) = \frac{22}{5} + \frac{18}{5} = 8$ ✓.

### Example 16.8: when the forcing matches a root

Solve $y'' + 4y' + 4y = 6e^{-2t}$, $y(0) = 0$, $y'(0) = 1$.

This is the case where undetermined coefficients makes you multiply your guess by $t^2$. Laplace transforms handle it without any special rule.

**Transform.** With $y(0) = 0$, $y'(0) = 1$:

```math
(s^2Y - 1) + 4sY + 4Y = \frac{6}{s+2}
\quad\Longrightarrow\quad
(s+2)^2\,Y = 1 + \frac{6}{s+2}.
```

**Solve.**

```math
Y(s) = \frac{1}{(s+2)^2} + \frac{6}{(s+2)^3}.
```

It's already in partial fractions. Fix the constants for the table: $\frac{6}{(s+2)^3} = 3\cdot\frac{2!}{(s+2)^3}$.

```math
y(t) = te^{-2t} + 3t^2e^{-2t}.
```

**Check.** $y(0) = 0$ ✓. $y'(t) = e^{-2t}\big(1 - 2t + 6t - 6t^2\big)$, so $y'(0) = 1$ ✓.

### Example 16.9: complex roots

Solve $y'' - 2y' + 5y = 0$, $y(0) = 2$, $y'(0) = 4$.

**Transform.**

```math
(s^2Y - 2s - 4) - 2(sY - 2) + 5Y = 0
\quad\Longrightarrow\quad
(s^2 - 2s + 5)Y = 2s + 4 - 4 = 2s.
```

The $-2(sY - 2)$ term contributes $+4$, which cancels the $-4$.

**Complete the square and split.** $s^2 - 2s + 5 = (s-1)^2 + 2^2$, and $2s = 2(s - 1) + 2$:

```math
Y(s) = \frac{2(s-1) + 2}{(s-1)^2+2^2} = 2\cdot\frac{s-1}{(s-1)^2+2^2} + \frac{2}{(s-1)^2+2^2}.
```

```math
y(t) = 2e^{t}\cos 2t + e^{t}\sin 2t.
```

**Check.** $y(0) = 2$ ✓. $y'(0) = 2\cdot 1 + 1\cdot 2 = 4$ ✓, using $\frac{d}{dt}(e^t\cos 2t)\big|_0 = 1$ and $\frac{d}{dt}(e^t\sin 2t)\big|_0 = 2$.

### Example 16.10: a first-order IVP

Solve $y' + 2y = 4t$, $y(0) = 1$.

**Transform.** $sY - 1 + 2Y = \dfrac{4}{s^2}$, so

```math
Y(s) = \frac{1}{s+2} + \frac{4}{s^2(s+2)}.
```

**Partial fractions** for $\dfrac{4}{s^2(s+2)} = \dfrac{A}{s} + \dfrac{B}{s^2} + \dfrac{C}{s+2}$:
- $B$ (top power of $s$): cover $s^2$, set $s = 0$: $\frac{4}{2} = 2$.
- $C$: cover $s + 2$, set $s = -2$: $\frac{4}{4} = 1$.
- $A$: clear denominators, $4 = As(s+2) + B(s+2) + Cs^2$. The $s^2$ coefficients give $A + C = 0$, so $A = -1$.

**Invert and combine** (the $e^{-2t}$ appears twice):

```math
y(t) = e^{-2t} + \big(-1 + 2t + e^{-2t}\big) = 2e^{-2t} + 2t - 1.
```

**Check.** $y(0) = 2 - 1 = 1$ ✓. $y' + 2y = (-4e^{-2t} + 2) + (4e^{-2t} + 4t - 2) = 4t$ ✓.

## 16.5 The characteristic polynomial is hiding in Y(s)

Do Step 1 once with letters. For $ay'' + by' + cy = g(t)$:

```math
a\big(s^2Y - sy(0) - y'(0)\big) + b\big(sY - y(0)\big) + cY = G(s),
```

```math
Y(s) = \frac{G(s) + (as + b)\,y(0) + a\,y'(0)}{as^2 + bs + c}.
```

The denominator $as^2 + bs + c$ is the **characteristic polynomial** from [Chapter 09](../2-second-order/09-constant-coefficients.md). That explains everything above:

- Its roots become the denominator factors, which become the exponentials and sines/cosines in $y$.
- A repeated root $(s - r)^2$ produces $te^{rt}$ automatically. You don't need to remember the "multiply by $t$" rule.
- The initial conditions only change the **numerator**, so they affect the constants, never the *form* of the solution.

---

## Common mistakes

1. **Missing powers for a repeated factor.** $(s+1)^2$ needs both $\frac{A}{s+1}$ and $\frac{B}{(s+1)^2}$.
2. **Using a constant over an irreducible quadratic.** It needs $\frac{As + B}{s^2 + ps + q}$, with an $s$ in the numerator.
3. **Using cover-up for every coefficient of a repeated factor.** It only gives the top one. Get the rest by comparing coefficients or plugging in values.
4. **Splitting the numerator wrong after completing the square.** The cosine piece needs exactly $s - a$; the sine piece needs exactly $b$. Write the split out and check it by expanding.
5. **Sign of the shift.** $(s + 2)$ means $a = -2$, so $e^{-2t}$.
6. **Forgetting $n!$.** $\frac{1}{(s-a)^3}$ inverts to $\frac{t^2e^{at}}{2}$, not $t^2e^{at}$.
7. **Initial-condition slips in Step 1.** Both $-sy(0)$ and $-y'(0)$ appear in $`\mathcal{L}\{y''\}`$, and $`\mathcal{L}\{by'\}`$ contributes $-by(0)$. Write each transform out in full before simplifying.
8. **Not combining like terms at the end** (as in Example 16.10, where $e^{-2t}$ appeared twice).

## Special cases worth knowing

- **The numerator might cancel a factor.** $\frac{2s + 8}{(s+1)(s+4)} = \frac{2}{s+1}$. Check before decomposing.
- **Improper fractions** (numerator degree $\ge$ denominator degree) need long division first, and the polynomial part inverts to impulses. This rarely comes up in IVPs. Practice P16.D3 shows one.
- **Equal-looking answers can differ in form.** $\frac{1}{2}(1 - \cos 2t)$ and $\sin^2 t$ are the same function. By uniqueness, both are correct (P16.D4).
- **Higher-order equations** work the same way, using $`\mathcal{L}\{y'''\} = s^3Y - s^2y(0) - sy'(0) - y''(0)`$ (P16.D1).

## Exam strategy

- **Write the form of the decomposition before computing anything.** Most lost points come from a wrong form, not wrong arithmetic.
- **Use cover-up for every distinct linear factor**, then compare coefficients only for what's left. That's the fastest combination.
- **Check the decomposition at one convenient $s$** (not a root). It takes ten seconds and catches most arithmetic errors.
- **Check $y(0)$ and $y'(0)$** at the end. If they don't match, the error is usually in Step 1.
- **Let the discriminant pick the method** when the denominator is quadratic: positive, factor; zero, rewrite the numerator around the double root; negative, complete the square.

## Summary

- $\mathcal{L}^{-1}$ is linear, and continuous answers are unique. Inverting means splitting into table entries.
- Partial-fraction forms: $\frac{A}{s-r}$ per simple root; all powers up to the multiplicity for a repeated root; $\frac{As+B}{\text{quadratic}}$ for an irreducible quadratic.
- Constants: cover-up for linear factors (top power only, for repeated ones), then compare coefficients.
- Irreducible quadratics: complete the square to $(s-a)^2 + b^2$, split the numerator into $A(s-a) + Bb$, and read off $e^{at}\cos bt$ and $e^{at}\sin bt$.
- IVPs: transform with initial conditions, solve for $Y$, decompose, invert, check. The denominator of $Y$ is the characteristic polynomial (times the denominator of $G$).

## Practice

Problems sorted by difficulty: [practice/3-laplace/16-inverse-transforms-ivps.md](../../practice/3-laplace/16-inverse-transforms-ivps.md)
Full solutions: [solutions/3-laplace/16-inverse-transforms-ivps.md](../../solutions/3-laplace/16-inverse-transforms-ivps.md)

---

[Chapter index](../README.md) · Previous: [15 The Laplace Transform](15-laplace-transform.md) · Next: [17 Step Functions](17-step-functions.md)
