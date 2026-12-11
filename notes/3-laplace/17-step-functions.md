# 17 · Step Functions

> **Part 3 · Laplace Transforms** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 15 (the Laplace transform)](15-laplace-transform.md) and [Chapter 16 (inverse transforms and solving IVPs)](16-inverse-transforms-ivps.md). You should be comfortable with partial fractions and the basic transform table.
>
> **After this chapter you can:**
> - write any piecewise function as a single formula using step functions;
> - take Laplace transforms of switched-on and delayed functions without mixing up the two shift rules;
> - invert transforms that contain $e^{-cs}$;
> - solve IVPs where the forcing term turns on, turns off, or changes formula partway through.

---

## The idea in one paragraph

Real inputs don't always stay the same forever. A motor runs for 10 seconds and then shuts off. A tank gets salt water for a while, then fresh water. On paper these inputs are written in cases ("$g(t)=3$ if $t<2$, otherwise ..."), and cases are awkward to put into a Laplace transform. A **step function** is a switch: it is 0 before some time $c$ and 1 from then on. Multiplying by a switch lets you write any piecewise input as one formula, and the Laplace transform turns each switch into a simple factor $e^{-cs}$. Most of this chapter is about using that factor correctly.

## When to use this chapter

Reach for step functions when:

- the forcing function is given **in cases**, or as a graph with corners or jumps;
- a transform you're inverting contains **$e^{-cs}$** (that factor always means "something starts at time $c$");
- the problem says a force is applied "starting at", "until", "between", or "for the first ... seconds".

If the forcing function is one formula for all $t \ge 0$, like $e^{2t}\cos t$, you don't need step functions. The ordinary table from Chapter 16 is enough.

---

## 17.1 The unit step function

```math
u_c(t) =
\begin{cases}
0, & t < c,\\
1, & t \ge c.
\end{cases}
```

Here $c \ge 0$ is the switch time. Other books call it the **Heaviside function** and write $H(t-c)$ or $u(t-c)$. It's the same function.

![Graph of u_c(t): a horizontal line at height 0 from t = 0 up to t = c, ending in an open circle; a filled dot at height 1 at t = c; then a horizontal line at height 1 for all later t.](../../assets/figures/ch17-unit-step.svg)

Think of $u_c(t)$ as a light switch: **off** before $c$, **on** from $c$ onward. Multiplying a function by $u_c(t)$ silences it until time $c$.

> [!NOTE]
> The value exactly at $t = c$ doesn't matter for anything in this chapter. Changing a function at a single point doesn't change its integral, so it doesn't change its Laplace transform either.

## 17.2 Building piecewise functions out of switches

Three patterns cover almost everything.

| You want | Write | Why |
|---|---|---|
| $f(t)$, but only from time $c$ on | $u_c(t)f(t)$ | switch is off until $c$ |
| $f(t)$, but only for $a \le t < b$ | $\big(u_a(t) - u_b(t)\big)f(t)$ | on at $a$, then cancelled at $b$ |
| $f(t)$ shut off at time $c$ | $f(t) - u_c(t)f(t)$, i.e. $\big(1 - u_c(t)\big)f(t)$ | subtract it away from $c$ on |

The window in the second row is $u_a - u_b$, not $u_b - u_a$. Check by plugging in a time between $a$ and $b$: $u_a = 1$ and $u_b = 0$, so $u_a - u_b = 1$. Good.

### The "add the change" method

For a function with several pieces, don't try to build each window separately. Walk left to right and, at each switch time, **add the difference between the new formula and the old one**:

```math
f(t) = \text{(first formula)} + u_{c_1}(t)\,\big[\text{(second)} - \text{(first)}\big] + u_{c_2}(t)\,\big[\text{(third)} - \text{(second)}\big] + \cdots
```

Why this works: after time $c_1$ the first switch is on, so you get $\text{first} + (\text{second} - \text{first}) = \text{second}$. After $c_2$ the second switch adds $\text{third} - \text{second}$, and so on. Each switch only has to say *what changes*.

### Example 17.1: three pieces

Write as a single formula:

```math
f(t) =
\begin{cases}
3, & 0 \le t < 2,\\
t, & 2 \le t < 4,\\
0, & t \ge 4.
\end{cases}
```

![Graph of f(t) from Example 17.1: flat at height 3 from t = 0 to 2; at t = 2 it drops to 2 and then rises along the line y = t up to 4 at t = 4; at t = 4 it drops to 0 and stays there.](../../assets/figures/ch17-example-piecewise.svg)

**Solution.** Start with the first formula, $3$.

- At $t = 2$ the formula changes from $3$ to $t$. The change is $t - 3$, so add $u_2(t)(t-3)$.
- At $t = 4$ the formula changes from $t$ to $0$. The change is $0 - t = -t$, so add $-u_4(t)t$.

```math
f(t) = 3 + u_2(t)\,(t - 3) - u_4(t)\,t.
```

**Check every interval.** This takes ten seconds and catches most sign errors.

| Interval | $u_2$ | $u_4$ | Formula gives | Should be |
|---|---|---|---|---|
| $0 \le t < 2$ | 0 | 0 | $3$ | $3$ ✓ |
| $2 \le t < 4$ | 1 | 0 | $3 + t - 3 = t$ | $t$ ✓ |
| $t \ge 4$ | 1 | 1 | $3 + t - 3 - t = 0$ | $0$ ✓ |

## 17.3 Transforming a step function

Straight from the definition, for $s > 0$:

```math
\mathcal{L}\{u_c(t)\} = \int_0^\infty e^{-st}\,u_c(t)\,dt = \int_c^\infty e^{-st}\,dt
= \left[-\frac{e^{-st}}{s}\right]_{t=c}^{t\to\infty} = 0 - \left(-\frac{e^{-cs}}{s}\right) = \frac{e^{-cs}}{s}.
```

The switch kills the integrand before $t = c$, so the integral starts at $c$. For $s \le 0$ the integral diverges, so the domain is $s > 0$. With $c = 0$ this is just $`\mathcal{L}\{1\} = 1/s`$, as it should be.

## 17.4 The t-shift rule: delays become e^(−cs)

This is the main tool of the chapter.

> [!IMPORTANT]
> **t-shift rule.** If $`\mathcal{L}\{f(t)\} = F(s)`$ for $s > a$ and $c \ge 0$, then
> ```math
> \mathcal{L}\{u_c(t)\,f(t-c)\} = e^{-cs}\,F(s), \qquad s > a.
> ```
> Going backwards: $`\mathcal{L}^{-1}\{e^{-cs}F(s)\} = u_c(t)\,f(t-c)`$.

Other names you may see: "second shifting theorem", "time-shift theorem", "translation in $t$".

**What $u_c(t)f(t-c)$ looks like.** It's the graph of $f$ picked up and slid $c$ units to the right, with zeros filling the gap. That is *not* the same as $u_c(t)f(t)$, which keeps $f$ where it is and erases everything before $c$:

![Three panels. Left: a wavy curve f(t) starting at t = 0. Middle, labeled u_c(t) f(t−c), delayed copy: zero until t = c, then the whole curve starting from its beginning, shifted right by c. Right, labeled u_c(t) f(t), chopped: zero until t = c, then the original curve from t = c onward, so its start is missing.](../../assets/figures/ch17-shift-vs-chop.svg)

**Why the rule is true.** Substitute $\tau = t - c$:

```math
\mathcal{L}\{u_c(t)\,f(t-c)\} = \int_c^\infty e^{-st} f(t-c)\,dt
= \int_0^\infty e^{-s(\tau + c)} f(\tau)\,d\tau
= e^{-cs}\int_0^\infty e^{-s\tau} f(\tau)\,d\tau = e^{-cs}F(s).
```

The delay comes out as the factor $e^{-cs}$, and what's left is the transform of the *unshifted* $f$.

### The catch: the shift inside f has to match the switch

The rule needs $f(t - c)$ with **the same $c$** as the switch $u_c$. Problems usually give you something like $u_2(t)t^2$, which isn't written that way. There are two fixes.

**Fix 1 (rewrite).** Rewrite the function in powers of $(t - c)$. For example, $t = (t - 2) + 2$.

**Fix 2 (shortcut).** Use this equivalent form of the rule, which does the rewriting for you:

```math
\boxed{\;\mathcal{L}\{u_c(t)\,g(t)\} = e^{-cs}\,\mathcal{L}\{g(t + c)\}\;}
```

In words: *replace $t$ by $t + c$ inside $g$, take the ordinary transform, then multiply by $e^{-cs}$.* It's the same rule with $f(t) = g(t + c)$, so that $f(t - c) = g(t)$.

### Example 17.2: transform of the three-piece function

Find $`\mathcal{L}\{f(t)\}`$ for $f(t) = 3 + u_2(t)(t-3) - u_4(t)t$ from Example 17.1.

**Solution.** Take the three terms one at a time.

**Term 1.** $`\mathcal{L}\{3\} = \dfrac{3}{s}`$.

**Term 2.** $u_2(t)(t-3)$, so $g(t) = t - 3$ and $c = 2$. Shift: $g(t+2) = (t+2) - 3 = t - 1$.

```math
\mathcal{L}\{u_2(t)(t-3)\} = e^{-2s}\,\mathcal{L}\{t - 1\} = e^{-2s}\left(\frac{1}{s^2} - \frac{1}{s}\right).
```

**Term 3.** $u_4(t)t$, so $g(t) = t$ and $c = 4$. Shift: $g(t + 4) = t + 4$.

```math
\mathcal{L}\{u_4(t)\,t\} = e^{-4s}\,\mathcal{L}\{t + 4\} = e^{-4s}\left(\frac{1}{s^2} + \frac{4}{s}\right).
```

**Put it together:**

```math
F(s) = \frac{3}{s} + e^{-2s}\left(\frac{1}{s^2} - \frac{1}{s}\right) - e^{-4s}\left(\frac{1}{s^2} + \frac{4}{s}\right), \qquad s > 0.
```

Every piece is valid for $s > 0$, so the sum is too. **Always state the domain.**

> [!WARNING]
> A very common wrong answer for Term 3 is $`e^{-4s}\cdot\mathcal{L}\{t\} = e^{-4s}/s^2`$. That's the transform of $u_4(t)(t - 4)$, the delayed copy, not of $u_4(t)t$. The missing $4/s$ is exactly the "+4" you lose by skipping the shift.

### Example 17.3: a trig function that switches on

Find $`\mathcal{L}\{u_{\pi/2}(t)\,\sin t\}`$.

**Solution (shortcut).** Here $g(t) = \sin t$ and $c = \pi/2$. Shift with the angle-addition formula:

```math
g\!\left(t + \tfrac{\pi}{2}\right) = \sin\!\left(t + \tfrac{\pi}{2}\right) = \sin t\cos\tfrac{\pi}{2} + \cos t\sin\tfrac{\pi}{2} = \cos t.
```

```math
\mathcal{L}\{u_{\pi/2}(t)\sin t\} = e^{-\pi s/2}\,\mathcal{L}\{\cos t\} = \frac{s\,e^{-\pi s/2}}{s^2 + 1}, \qquad s > 0.
```

**Same answer by rewriting.** Write $\sin t = \sin\big((t - \tfrac{\pi}{2}) + \tfrac{\pi}{2}\big) = \cos(t - \tfrac{\pi}{2})$. Then $u_{\pi/2}(t)\cos(t - \tfrac{\pi}{2})$ is a delayed copy of $\cos t$, which gives the same transform. Both routes need the same trig identity. The shortcut just organizes the work.

## 17.5 The s-shift rule: e^(ct) becomes a shift in s

The second rule looks similar and gets mixed up with the first all the time.

> [!IMPORTANT]
> **s-shift rule.** If $`\mathcal{L}\{f(t)\} = F(s)`$ for $s > a$, then for any real $c$
> ```math
> \mathcal{L}\{e^{ct} f(t)\} = F(s - c), \qquad s > a + c.
> ```
> Going backwards: $`\mathcal{L}^{-1}\{F(s - c)\} = e^{ct} f(t)`$.

**Why.** The exponentials merge: $e^{-st}e^{ct} = e^{-(s-c)t}$. So $`\mathcal{L}\{e^{ct}f\}`$ is the same integral as $F$, just evaluated at $s - c$.

### Example 17.4: both directions

**(a)** $`\mathcal{L}\{t^2 e^{-3t}\}`$. Start from $`\mathcal{L}\{t^2\} = 2/s^3`$ for $s > 0$. Here $c = -3$, so replace $s$ by $s - (-3) = s + 3$:

```math
\mathcal{L}\{t^2 e^{-3t}\} = \frac{2}{(s+3)^3}, \qquad s > -3.
```

Watch the sign: $e^{-3t}$ gives $s + 3$. The domain moves too, from $s > 0$ to $s > -3$.

**(b)** $`\mathcal{L}^{-1}\left\{\dfrac{s+1}{s^2 + 2s + 5}\right\}`$. The denominator has no real roots (discriminant $4 - 20 < 0$), so complete the square:

```math
s^2 + 2s + 5 = (s^2 + 2s + 1) + 4 = (s+1)^2 + 2^2.
```

```math
\frac{s+1}{(s+1)^2 + 2^2} = F(s+1) \quad\text{with}\quad F(s) = \frac{s}{s^2 + 2^2} = \mathcal{L}\{\cos 2t\}.
```

Here $F$ is shifted by $c = -1$, so multiply by $e^{-t}$: the answer is $e^{-t}\cos 2t$.

**(c)** $`\mathcal{L}^{-1}\left\{\dfrac{3s+1}{s^2 + 2s + 5}\right\}`$. Same denominator, but now the numerator isn't a multiple of $s + 1$. **Make it one** by writing $3s + 1 = 3(s+1) - 2$:

```math
\frac{3s+1}{(s+1)^2 + 4} = 3\cdot\frac{s+1}{(s+1)^2 + 2^2} - \frac{2}{(s+1)^2 + 2^2}.
```

The second piece already has a 2 on top, which is what $\sin 2t$ needs ($`\mathcal{L}\{\sin 2t\} = 2/(s^2+4)`$). So

```math
\mathcal{L}^{-1}\left\{\frac{3s+1}{s^2+2s+5}\right\} = 3e^{-t}\cos 2t - e^{-t}\sin 2t.
```

> [!TIP]
> After completing the square to get $(s - a)^2 + b^2$, the numerator must be split as $A(s - a) + Bb$: the cosine part needs exactly $s - a$ and the sine part needs exactly $b$. Write that split out explicitly. Doing it in your head is where the lost factors of $b$ come from.

## 17.6 Keeping the two rules apart

| | **t-shift** | **s-shift** |
|---|---|---|
| In the $t$-world | a **delay**: $u_c(t)f(t - c)$ | an **exponential factor**: $e^{ct}f(t)$ |
| In the $s$-world | an **exponential factor**: $e^{-cs}F(s)$ | a **shift**: $F(s - c)$ |
| Sign to remember | delay by $c$ → $e^{-cs}$ (minus) | $e^{ct}$ → $s - c$ (minus) |
| Domain | unchanged | moves from $s > a$ to $s > a + c$ |

One way to remember it: **an exponential in one world is a shift in the other.** A shift in $t$ shows up as an exponential in $s$, and an exponential in $t$ shows up as a shift in $s$.

## 17.7 Inverting transforms that contain e^(−cs)

When $e^{-cs}$ appears in $F(s)$, use this procedure:

1. **Group** the terms by their exponential factor. Terms without one have $c = 0$.
2. For each group, **set $e^{-cs}$ aside** and invert what's left, call it $f(t)$. Use partial fractions here if needed. **Never** include $e^{-cs}$ in a partial fraction decomposition; it isn't a polynomial.
3. **Shift and switch:** replace *every* $t$ in $f$ by $t - c$, then multiply by $u_c(t)$.

### Example 17.5: a delay on top of a partial fraction

Find $`\mathcal{L}^{-1}\left\{\dfrac{2 - e^{-3s}}{s(s+2)}\right\}`$.

**Step 1: group.**

```math
\frac{2 - e^{-3s}}{s(s+2)} = \frac{2}{s(s+2)} - e^{-3s}\cdot\frac{1}{s(s+2)}.
```

**Step 2: partial fractions on $\dfrac{1}{s(s+2)}$ only.** Write $\dfrac{1}{s(s+2)} = \dfrac{A}{s} + \dfrac{B}{s+2}$.

*Cover-up shortcut:* to find $A$, cover the factor $s$ and set $s = 0$ in what remains: $A = \dfrac{1}{0 + 2} = \dfrac{1}{2}$. To find $B$, cover $s + 2$ and set $s = -2$: $B = \dfrac{1}{-2} = -\dfrac{1}{2}$. So

```math
\frac{1}{s(s+2)} = \frac{1}{2}\left(\frac{1}{s} - \frac{1}{s+2}\right)
\quad\Longrightarrow\quad
\mathcal{L}^{-1}\left\{\frac{1}{s(s+2)}\right\} = \frac{1}{2}\left(1 - e^{-2t}\right).
```

**Step 3: shift the delayed group.** For the $e^{-3s}$ term, replace $t$ by $t - 3$ and multiply by $u_3(t)$:

```math
\mathcal{L}^{-1}\left\{e^{-3s}\frac{1}{s(s+2)}\right\} = \frac{1}{2}\,u_3(t)\left(1 - e^{-2(t-3)}\right).
```

**Answer.**

```math
f(t) = \left(1 - e^{-2t}\right) - \frac{1}{2}\,u_3(t)\left(1 - e^{-2(t-3)}\right).
```

Notice the exponent is $-2(t - 3)$, not $-2t$. Every $t$ gets shifted.

### Example 17.6: both shifts at once

Find $`\mathcal{L}^{-1}\left\{\dfrac{e^{-2s}(s+1)}{s^2+2s+5}\right\}`$.

**Solution.** Set $e^{-2s}$ aside. From Example 17.4(b), what's left inverts to $e^{-t}\cos 2t$ (that step used the s-shift). Now apply the t-shift with $c = 2$, replacing every $t$ by $t - 2$:

```math
\mathcal{L}^{-1}\left\{\frac{e^{-2s}(s+1)}{s^2+2s+5}\right\} = u_2(t)\,e^{-(t-2)}\cos\big(2(t-2)\big).
```

## 17.8 Solving IVPs with switched forcing

The method is the one from Chapter 16, with one extra habit: **factor out the common transform** so you only do partial fractions once.

### Example 17.7: forcing that switches off

Solve

```math
y'' + 3y' + 2y = g(t), \qquad g(t) = \begin{cases} 2, & 0 \le t < 1,\\ 0, & t \ge 1,\end{cases} \qquad y(0) = 0,\; y'(0) = 0.
```

**Step 1: one formula for $g$.** It's $2$, shut off at $t = 1$: $g(t) = 2 - 2u_1(t)$.

**Step 2: transform both sides.** With $`Y = \mathcal{L}\{y\}`$ and zero initial conditions, $`\mathcal{L}\{y''\} = s^2Y`$ and $`\mathcal{L}\{y'\} = sY`$:

```math
s^2 Y + 3sY + 2Y = \frac{2}{s} - \frac{2e^{-s}}{s}
\quad\Longrightarrow\quad
(s^2 + 3s + 2)\,Y = \frac{2\left(1 - e^{-s}\right)}{s}.
```

**Step 3: solve for $Y$ and factor out the common piece.** Since $s^2 + 3s + 2 = (s+1)(s+2)$,

```math
Y(s) = \left(1 - e^{-s}\right) H(s), \qquad H(s) = \frac{2}{s(s+1)(s+2)}.
```

**Step 4: partial fractions on $H$ (cover-up).**

```math
H(s) = \frac{A}{s} + \frac{B}{s+1} + \frac{C}{s+2},
\qquad
A = \frac{2}{(1)(2)} = 1,\quad
B = \frac{2}{(-1)(1)} = -2,\quad
C = \frac{2}{(-2)(-1)} = 1.
```

Each value comes from covering one factor and plugging its root ($s = 0$, $s = -1$, $s = -2$) into the rest. So

```math
h(t) = \mathcal{L}^{-1}\{H(s)\} = 1 - 2e^{-t} + e^{-2t}.
```

**Step 5: undo $Y = H - e^{-s}H$.**

```math
\boxed{\,y(t) = h(t) - u_1(t)\,h(t-1), \qquad h(t) = 1 - 2e^{-t} + e^{-2t}.\,}
```

This compact form is a complete answer. If you're asked for it piecewise:

- For $0 \le t < 1$: $y = 1 - 2e^{-t} + e^{-2t}$.
- For $t \ge 1$:

```math
\begin{aligned}
y &= \left(1 - 2e^{-t} + e^{-2t}\right) - \left(1 - 2e^{-(t-1)} + e^{-2(t-1)}\right)\\
  &= -2e^{-t} + 2e\,e^{-t} + e^{-2t} - e^{2}e^{-2t}\\
  &= 2(e - 1)\,e^{-t} - \left(e^{2} - 1\right)e^{-2t}.
\end{aligned}
```

The middle line uses $e^{-(t-1)} = e^{1}e^{-t}$ and $e^{-2(t-1)} = e^{2}e^{-2t}$.

![Graph of y(t) for Example 17.7 on 0 ≤ t ≤ 6. The interval from 0 to 1 is shaded and labeled "forcing on". The curve starts flat at 0, rises to about 0.40 at t = 1, peaks near 0.46 a little after t = 1, then decays smoothly toward 0.](../../assets/figures/ch17-example-ivp.svg)

**Does it make sense?**

- *Initial conditions:* $h(0) = 1 - 2 + 1 = 0$ and $h'(0) = 2 - 2 = 0$. ✓
- *At the switch:* the left formula at $t = 1$ is $1 - 2e^{-1} + e^{-2} \approx 0.400$. The right formula gives $2(e-1)e^{-1} - (e^2-1)e^{-2} = 2 - 2e^{-1} - 1 + e^{-2}$, the same number. ✓
- *Long run:* both exponentials decay, so $y \to 0$ once the forcing is gone. ✓

### What happens at a switch

The graph has no corner at $t = 1$, even though $g$ jumps there. That's general:

> For $ay'' + by' + cy = g(t)$ with a jump in $g$ at $t = c$: $y$ and $y'$ are still **continuous** at $c$, but $y''$ **jumps** by (jump in $g$)$/a$.

The equation forces $ay''$ to absorb the jump in $g$, because $y$ and $y'$ can't change instantly. In Example 17.7, $g$ drops by 2, so $y''$ drops by 2. This gives a quick check on any answer: if your $y$ or $y'$ jumps at a switch time, something is wrong.

### Example 17.8: forcing that switches on, nonzero initial conditions

Solve

```math
y'' + 2y' + 5y = 10\,u_2(t), \qquad y(0) = 1,\; y'(0) = 0.
```

**Step 1: transform.** This time the initial conditions contribute:

```math
\mathcal{L}\{y''\} = s^2Y - s\,y(0) - y'(0) = s^2Y - s,
\qquad
\mathcal{L}\{y'\} = sY - y(0) = sY - 1.
```

```math
(s^2Y - s) + 2(sY - 1) + 5Y = \frac{10e^{-2s}}{s}
\quad\Longrightarrow\quad
(s^2 + 2s + 5)\,Y = s + 2 + \frac{10e^{-2s}}{s}.
```

```math
Y(s) = \underbrace{\frac{s+2}{s^2 + 2s + 5}}_{\text{from the ICs}} \;+\; e^{-2s}\,\underbrace{\frac{10}{s\,(s^2 + 2s + 5)}}_{K(s)}.
```

**Step 2: the initial-condition part.** Complete the square, $(s+1)^2 + 4$, and split the numerator as $s + 2 = (s+1) + \tfrac{1}{2}\cdot 2$:

```math
\frac{s+2}{(s+1)^2+2^2} = \frac{s+1}{(s+1)^2+2^2} + \frac{1}{2}\cdot\frac{2}{(s+1)^2+2^2}
\;\longrightarrow\; e^{-t}\cos 2t + \tfrac{1}{2}e^{-t}\sin 2t.
```

**Step 3: partial fractions on $K$.** The quadratic is irreducible, so

```math
\frac{10}{s(s^2+2s+5)} = \frac{A}{s} + \frac{Bs + C}{s^2+2s+5}
\quad\Longrightarrow\quad
10 = A(s^2 + 2s + 5) + (Bs + C)s.
```

- $s = 0$: $10 = 5A$, so $A = 2$.
- Coefficient of $s^2$: $0 = A + B$, so $B = -2$.
- Coefficient of $s$: $0 = 2A + C$, so $C = -4$.

```math
K(s) = \frac{2}{s} - \frac{2s + 4}{(s+1)^2 + 4} = \frac{2}{s} - \frac{2(s+1)}{(s+1)^2+2^2} - \frac{2}{(s+1)^2+2^2},
```

using $2s + 4 = 2(s+1) + 2$. So

```math
k(t) = \mathcal{L}^{-1}\{K\} = 2 - 2e^{-t}\cos 2t - e^{-t}\sin 2t.
```

**Step 4: assemble.**

```math
\boxed{\,y(t) = e^{-t}\left(\cos 2t + \tfrac{1}{2}\sin 2t\right) + u_2(t)\Big[\,2 - 2e^{-(t-2)}\cos\big(2(t-2)\big) - e^{-(t-2)}\sin\big(2(t-2)\big)\Big].\,}
```

**Does it make sense?** For large $t$ every exponential dies off and $y \to 2$. That matches the physics: with a constant force of 10 the system settles where $5y = 10$, at $y = 2$. ✓

---

## Common mistakes

1. **Using the t-shift rule without shifting.** $`\mathcal{L}\{u_c(t)\,g(t)\} \ne e^{-cs}\,\mathcal{L}\{g(t)\}`$. You need $g(t + c)$ inside the transform. *Check:* $`\mathcal{L}\{u_2(t)\,t\} = e^{-2s}\left(\tfrac{1}{s^2} + \tfrac{2}{s}\right)`$, not $e^{-2s}/s^2$.
2. **Mixing up the two shifts.** $e^{-cs}F(s)$ and $F(s - c)$ are different things. Use the table in 17.6.
3. **Sign errors in the s-shift.** $e^{3t}f(t) \to F(s - 3)$ and $e^{-3t}f(t) \to F(s + 3)$.
4. **Putting $e^{-cs}$ into partial fractions.** Factor it out first, as in Example 17.7.
5. **Shifting only some of the $t$'s** when inverting. $u_3(t)(1 - e^{-2t})$ is wrong; it must be $u_3(t)(1 - e^{-2(t-3)})$.
6. **Forgetting the switch** on an inverse. $e^{-cs}F(s)$ gives $u_c(t)f(t - c)$, not just $f(t - c)$. Without $u_c$ the formula is "on" before time $c$.
7. **Windows written backwards.** On for $a \le t < b$ is $u_a - u_b$.
8. **Adding the new value instead of the change** when building piecewise functions. At each switch, add (new $-$ old).
9. **Dropping the domain.** Every forward transform needs "$s > \ldots$".

## Special cases worth knowing

- **$c = 0$:** $u_0(t) = 1$ for all $t \ge 0$, so the rules collapse to ordinary transforms.
- **Switching on a constant:** $`\mathcal{L}\{k\,u_c(t)\} = k\,e^{-cs}/s`$. This is the t-shift rule with $f = k$.
- **Functions already written as $f(t - c)$:** $u_c(t)(t-c)^n$, $u_c(t)\sin(b(t-c))$, $u_c(t)e^{a(t-c)}$ need no rewriting. Use the table directly and multiply by $e^{-cs}$.
- **A simplification after inverting:** $\sin(3(t - \pi)) = \sin(3t - 3\pi) = -\sin 3t$. Subtracting an odd multiple of $\pi$ from the angle flips the sign of sine and cosine; subtracting an even multiple changes nothing. Look for these; they make answers much cleaner.

## Exam strategy

- **Sketch $g(t)$ first.** Thirty seconds of sketching tells you the switch times and catches misread cases.
- **Check your single formula on each interval** with a quick table, as in Example 17.1.
- **Factor out the common piece** $H(s)$ when the forcing is "the same thing, switched". You do one partial fraction instead of two.
- **Use cover-up** for distinct linear factors. It's faster and less error-prone than solving a system.
- **Leave the answer in $u_c$ form** unless the problem asks for cases. It's shorter and it's complete.
- **Three checks before moving on:** initial conditions; continuity of $y$ and $y'$ at each switch; long-run behavior (does it match the final constant forcing?).

## Summary

- $u_c(t)$ is a switch: 0 before $c$, 1 from $c$ on, and $`\mathcal{L}\{u_c\} = e^{-cs}/s`$ for $s > 0$.
- Build piecewise functions by starting with the first formula and adding $u_{c}(t)(\text{new} - \text{old})$ at each switch.
- **t-shift:** $`\mathcal{L}\{u_c(t)f(t-c)\} = e^{-cs}F(s)`$. Shortcut: $`\mathcal{L}\{u_c(t)g(t)\} = e^{-cs}\mathcal{L}\{g(t+c)\}`$.
- **s-shift:** $`\mathcal{L}\{e^{ct}f(t)\} = F(s - c)`$, with the domain moving to $s > a + c$.
- To invert $e^{-cs}F(s)$: invert $F$, replace every $t$ by $t - c$, multiply by $u_c(t)$.
- Solutions stay smooth across switches: $y$ and $y'$ are continuous, and only $y''$ jumps.

## Practice

Problems sorted by difficulty: [practice/3-laplace/17-step-functions.md](../../practice/3-laplace/17-step-functions.md)
Full solutions: [solutions/3-laplace/17-step-functions.md](../../solutions/3-laplace/17-step-functions.md)

---

[Chapter index](../README.md) · Previous: [16 Inverse Transforms and IVPs](16-inverse-transforms-ivps.md) · Next: [18 Impulse Functions](18-impulse-functions.md)
