# 18 · Impulse Functions

> **Part 3 · Laplace Transforms** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 17 (step functions)](17-step-functions.md), especially the t-shift rule and inverting $e^{-cs}$. Also [Chapter 16 (solving IVPs with Laplace transforms)](16-inverse-transforms-ivps.md).
>
> **After this chapter you can:**
> - explain what $\delta(t - c)$ models and why it isn't an ordinary function;
> - evaluate integrals involving $\delta(t - c)$ in one line with the sifting property;
> - transform and invert expressions containing impulses;
> - solve IVPs with an impulse in the forcing, and predict how the solution reacts before computing it.

---

## The idea in one paragraph

A step function models a force that switches on and stays on. An **impulse** models a force that acts for an instant: a hammer tap, a kick, a sudden injection of medicine. The force is huge but lasts almost no time, so what matters is its total effect, the **impulse** $`\int F\,dt`$, not its exact shape. The **Dirac delta** $\delta(t - c)$ is the idealized version: an infinitely short, infinitely strong push at time $c$ with total impulse exactly 1. Its Laplace transform is just $e^{-cs}$, which makes impulse problems some of the *easiest* Laplace problems to solve.

## When to use this chapter

- The forcing contains $\delta(t - c)$, or the word problem says a system is "struck", "kicked", "hit with a hammer", or given an "instantaneous" dose.
- A transform you're inverting has an $e^{-cs}$ term **with no $1/s$ or other function of $s$ attached**. A bare $e^{-cs}$ inverts to $\delta(t - c)$.
- A problem asks for the **impulse response** of a system.

---

## 18.1 Building an impulse out of pulses

Start with something ordinary: a rectangular pulse that starts at time $c$, lasts $\varepsilon$ seconds, and has height $1/\varepsilon$.

```math
d_\varepsilon(t) = \frac{1}{\varepsilon}\Big(u_c(t) - u_{c+\varepsilon}(t)\Big).
```

Its area is always $\text{height} \times \text{width} = \frac{1}{\varepsilon}\cdot\varepsilon = 1$, no matter how small $\varepsilon$ gets. Shrinking $\varepsilon$ makes the pulse shorter and taller while keeping the total push the same.

![Three rectangular pulses starting at t = c. The dotted one has width 1 and height 1; the dashed one has width 0.5 and height 2; the solid one has width 0.25 and height 4. A note says every pulse has area 1.](../../assets/figures/ch18-pulses.svg)

### Example 18.1: what happens to the transform as the pulse shrinks

Find $`\mathcal{L}\{d_\varepsilon(t)\}`$, then let $\varepsilon \to 0$.

**Solution.** Each piece is a switched-on constant, so by Chapter 17:

```math
\mathcal{L}\{d_\varepsilon(t)\} = \frac{1}{\varepsilon}\left(\frac{e^{-cs}}{s} - \frac{e^{-(c+\varepsilon)s}}{s}\right)
= e^{-cs}\cdot\frac{1 - e^{-\varepsilon s}}{\varepsilon s}.
```

The middle step factors $e^{-cs}$ out of both terms, using $e^{-(c+\varepsilon)s} = e^{-cs}e^{-\varepsilon s}$.

Now let $\varepsilon \to 0$. The fraction $\dfrac{1 - e^{-\varepsilon s}}{\varepsilon s}$ has the form $\frac{0}{0}$, so use L'Hôpital's rule in $\varepsilon$ (for fixed $s \ne 0$):

```math
\lim_{\varepsilon\to 0}\frac{1 - e^{-\varepsilon s}}{\varepsilon s}
= \lim_{\varepsilon\to 0}\frac{s\,e^{-\varepsilon s}}{s} = 1.
```

So the transforms approach $e^{-cs}$. That limit is the Laplace transform of the impulse.

## 18.2 The Dirac delta

The **Dirac delta** $\delta(t - c)$ is what the pulses become in the limit. It's described by two properties:

```math
\delta(t - c) = 0 \;\text{ for } t \ne c,
\qquad\qquad
\int_{-\infty}^{\infty}\delta(t - c)\,dt = 1.
```

> [!NOTE]
> No ordinary function can do both: something that's zero everywhere except one point has integral 0, not 1. The delta is a **generalized function**. It only makes sense *inside an integral*, which is exactly how the Laplace transform uses it. For this course you can treat it as shorthand for "the limit of those pulses".

Don't think of $\delta(t - c)$ as having a value at $t = c$. Its **strength** is the area. When you see $`k\,\delta(t - c)`$, read it as "an impulse of total size $k$ at time $c$". When you graph one, draw an arrow at $t = c$ labeled with $k$, not a point at some height.

## 18.3 The sifting property

This is the property you'll use most:

> [!IMPORTANT]
> **Sifting property.** If $f$ is continuous at $t = c$ and $c$ lies inside the interval of integration, then
> ```math
> \int_{a}^{b} f(t)\,\delta(t - c)\,dt = f(c), \qquad a < c < b.
> ```
> If $c$ is outside $[a, b]$, the integral is $0$.

**Why.** Replace $\delta$ by a narrow pulse of height $1/\varepsilon$ on $[c, c + \varepsilon)$. The integral becomes $`\frac{1}{\varepsilon}\int_c^{c+\varepsilon} f(t)\,dt`$, which is the *average* of $f$ over a tiny interval starting at $c$. As $\varepsilon \to 0$ that average tends to $f(c)$.

The delta "sifts out" the value of $f$ at the instant of the impulse and ignores everything else.

### Example 18.2: two sifting integrals

**(a)** $`\displaystyle\int_0^\infty e^{-2t}\cos t\;\delta(t - \pi)\,dt`$. Since $\pi$ is inside $[0, \infty)$, evaluate the rest at $t = \pi$:

```math
e^{-2\pi}\cos\pi = -e^{-2\pi}.
```

**(b)** $`\displaystyle\int_0^5 t^2\,\delta(t - 7)\,dt`$. The impulse at $t = 7$ is outside $[0, 5]$, so the integral is $0$. Don't evaluate anything, and in particular don't write $49$.

### A consequence: multiplying a delta by a function

Since only the value at $t = c$ ever matters,

```math
f(t)\,\delta(t - c) = f(c)\,\delta(t - c).
```

For example, $`t^2\delta(t - 3) = 9\,\delta(t - 3)`$ and $`\sin t\;\delta(t - \pi) = 0`$. Simplify like this *before* transforming.

## 18.4 The Laplace transform of an impulse

Apply the sifting property with $f(t) = e^{-st}$, for $c \ge 0$:

> [!IMPORTANT]
> ```math
> \mathcal{L}\{\delta(t - c)\} = \int_0^\infty e^{-st}\,\delta(t - c)\,dt = e^{-cs}, \qquad \text{valid for every real } s.
> ```
> Going backwards: a **bare** $e^{-cs}$ inverts to $\delta(t - c)$.

This matches Example 18.1. It's also consistent with Chapter 17. The impulse is the rate of change of a switch: $u_c(t)$ jumps from 0 to 1 in an instant, so its "derivative" is $\delta(t - c)$. The derivative rule says $`\mathcal{L}\{f'\} = s\,\mathcal{L}\{f\} - f(0)`$, and with $f = u_c$ that gives $s\cdot\frac{e^{-cs}}{s} - 0 = e^{-cs}$.

Compare the two side by side, since students mix them up:

| | Step $u_c(t)$ | Impulse $\delta(t - c)$ |
|---|---|---|
| Models | a force that switches on and stays on | an instantaneous kick |
| Transform | $\dfrac{e^{-cs}}{s}$, valid for $s > 0$ | $e^{-cs}$, valid for all $s$ |
| What it does to $ay'' + by' + cy$ | $y''$ jumps | $y'$ jumps |

### Example 18.3: a mixed forcing term

Find $`\mathcal{L}\{\delta(t-3) + 2u_1(t) - t\,\delta(t-2)\}`$.

**Solution.** First simplify the last term with $f(t)\delta(t-c) = f(c)\delta(t-c)$: $`t\,\delta(t - 2) = 2\,\delta(t-2)`$. Now transform term by term:

```math
\mathcal{L}\{\delta(t-3)\} = e^{-3s}, \qquad
\mathcal{L}\{2u_1(t)\} = \frac{2e^{-s}}{s}, \qquad
\mathcal{L}\{2\delta(t-2)\} = 2e^{-2s}.
```

```math
F(s) = e^{-3s} + \frac{2e^{-s}}{s} - 2e^{-2s}, \qquad s > 0.
```

The delta terms are valid for all $s$, but the step term needs $s > 0$. A sum is valid where *every* term is, so the domain is $s > 0$.

## 18.5 Solving IVPs with impulses

The method is the same as before: transform, solve for $Y$, invert. The impulse terms are the easy part.

### Example 18.4: kicking a system at rest

Solve $`y'' + 9y = 6\,\delta(t - 1)`$ with $y(0) = 0$, $y'(0) = 0$.

**Step 1: transform.** Zero initial conditions, so

```math
(s^2 + 9)\,Y = 6e^{-s}
\quad\Longrightarrow\quad
Y = e^{-s}\cdot\frac{6}{s^2 + 9}.
```

**Step 2: invert the part without the exponential.** We need a 3 on top for $\sin 3t$, and $6 = 2 \cdot 3$:

```math
\frac{6}{s^2 + 9} = 2\cdot\frac{3}{s^2 + 3^2} \;\longrightarrow\; 2\sin 3t.
```

**Step 3: shift.** Replace $t$ by $t - 1$ and switch on at $t = 1$:

```math
y(t) = 2\,u_1(t)\sin\big(3(t - 1)\big).
```

**What it looks like.** Nothing happens until $t = 1$. Then the system is suddenly moving and starts to oscillate.

![Two panels for Example 18.4. Left: y(t) is zero until t = 1, then oscillates between −2 and 2; the graph is continuous but has a corner at t = 1. Right: y'(t) is zero until t = 1, where it jumps straight up to 6 (open circle at 0, filled dot at 6), then oscillates between −6 and 6.](../../assets/figures/ch18-what-jumps.svg)

**Check.** Just after $t = 1$, $y' = 6\cos 0 = 6$. Before $t = 1$ it was $0$. So the velocity jumped by exactly 6, the strength of the kick. Meanwhile $y$ itself didn't jump at all.

### What an impulse does to the solution

That last check is a general rule, and it's worth understanding.

> For $`ay'' + by' + cy = g(t) + k\,\delta(t - t_0)`$:
> - $y$ is **continuous** at $t_0$;
> - $y'$ **jumps by $k/a$** at $t_0$;
> - between impulses, $y$ satisfies the equation as usual.
>
> For a first-order equation $`ay' + by = g(t) + k\,\delta(t - t_0)`$, **$y$ itself jumps by $k/a$**.

**Why.** Integrate both sides of the equation over a tiny interval $[t_0 - \varepsilon, t_0 + \varepsilon]$. The delta contributes exactly $k$. The $ay''$ term contributes $a\big[y'(t_0 + \varepsilon) - y'(t_0 - \varepsilon)\big]$, a change in $y'$. The $by'$ and $cy$ terms contribute about $`b\,[\text{change in } y] + c\cdot(\text{tiny})`$. As $\varepsilon \to 0$ the only term that can balance $k$ is the jump in $ay'$, so $a\cdot(\text{jump in } y') = k$.

**Physics version.** In $my'' + \gamma y' + ky = F(t)$, a delta of strength $I$ is a blow delivering impulse $I$. Newton's law says impulse equals change in momentum $`m\,\Delta v`$, so the velocity jumps by $I/m$. Position can't change in zero time.

Compare with Chapter 17: a *jump* in the forcing makes $y''$ jump. An *impulse* in the forcing is one level stronger, so it makes $y'$ jump.

> [!TIP]
> This gives a second way to solve impulse problems, and a great check. After the kick, the solution is just the unforced solution that starts at $t_0$ with the same $y$ and with $y'$ increased by $k/a$.

### Example 18.5: damping, initial conditions, and a kick

Solve $`y'' + 4y' + 3y = 2\,\delta(t - 2)`$ with $y(0) = 1$, $y'(0) = 0$.

**Step 1: transform.** With $y(0) = 1$ and $y'(0) = 0$:

```math
\mathcal{L}\{y''\} = s^2Y - s, \qquad \mathcal{L}\{y'\} = sY - 1.
```

```math
(s^2Y - s) + 4(sY - 1) + 3Y = 2e^{-2s}
\quad\Longrightarrow\quad
(s^2 + 4s + 3)\,Y = s + 4 + 2e^{-2s}.
```

Since $s^2 + 4s + 3 = (s+1)(s+3)$,

```math
Y = \underbrace{\frac{s+4}{(s+1)(s+3)}}_{\text{from the ICs}} + e^{-2s}\underbrace{\frac{2}{(s+1)(s+3)}}_{\text{from the kick}}.
```

**Step 2: cover-up on each fraction.**

For $\dfrac{s+4}{(s+1)(s+3)}$: at $s = -1$, $\dfrac{-1+4}{-1+3} = \dfrac{3}{2}$; at $s = -3$, $\dfrac{-3+4}{-3+1} = -\dfrac{1}{2}$.

For $\dfrac{2}{(s+1)(s+3)}$: at $s = -1$, $\dfrac{2}{2} = 1$; at $s = -3$, $\dfrac{2}{-2} = -1$.

```math
\frac{s+4}{(s+1)(s+3)} \longrightarrow \tfrac{3}{2}e^{-t} - \tfrac{1}{2}e^{-3t},
\qquad
\frac{2}{(s+1)(s+3)} \longrightarrow e^{-t} - e^{-3t}.
```

**Step 3: assemble, shifting the kick term.**

```math
\boxed{\,y(t) = \tfrac{3}{2}e^{-t} - \tfrac{1}{2}e^{-3t} + u_2(t)\Big(e^{-(t-2)} - e^{-3(t-2)}\Big).\,}
```

**Checks.**
- $y(0) = \frac{3}{2} - \frac{1}{2} = 1$ ✓ and $y'(0) = -\frac{3}{2} + \frac{3}{2} = 0$ ✓.
- At $t = 2$ the kick term is $e^0 - e^0 = 0$, so $y$ is continuous ✓.
- Its derivative at $t = 2$ is $-1 + 3 = 2$, so $y'$ jumps by $2 = k/a$ ✓.

### Example 18.6: a kick that stops the motion

Solve $y'' + y = \delta(t - \pi)$ with $y(0) = 0$, $y'(0) = 1$, and describe the motion.

**Solution.** Transform: $s^2Y - 1 + Y = e^{-\pi s}$, so

```math
Y = \frac{1}{s^2 + 1} + \frac{e^{-\pi s}}{s^2 + 1}
\quad\Longrightarrow\quad
y(t) = \sin t + u_\pi(t)\sin(t - \pi).
```

Since $\sin(t - \pi) = -\sin t$, for $t \ge \pi$ we get $y = \sin t - \sin t = 0$:

```math
y(t) = \begin{cases} \sin t, & 0 \le t < \pi,\\ 0, & t \ge \pi. \end{cases}
```

![Graph of Example 18.6. The solution follows y = sin t from 0 up to 1 and back down to 0 at t = π, where an arrow marks the kick. After that it stays at y = 0. A dotted curve shows that without the kick the sine wave would have continued below the axis.](../../assets/figures/ch18-kick-stops-motion.svg)

**Why it happens.** At $t = \pi$ the mass passes through $y = 0$ moving with velocity $\cos\pi = -1$. The kick adds $+1$ to the velocity, so right after it $y = 0$ and $y' = 0$. That's the equilibrium state, and with no more forcing it stays there forever. Timing matters: the same kick at a different moment would have changed the oscillation instead of cancelling it.

## 18.6 The impulse response

Hit a system that starts at rest with a single unit kick at $t = 0$:

```math
ay'' + by' + cy = \delta(t), \qquad y(0) = 0,\; y'(0) = 0.
```

Transforming gives $(as^2 + bs + c)Y = 1$, so

```math
Y(s) = \frac{1}{as^2 + bs + c}.
```

This $Y$ is called the **transfer function**, and its inverse $h(t)$ is the **impulse response**. It's a fingerprint of the system: it depends only on $a$, $b$, $c$. In [Chapter 19](19-convolution.md) you'll see that once you know $h$, you can write the response to *any* forcing $g$ as an integral involving $h$ and $g$.

### Example 18.7: an impulse response

Find the impulse response of $y'' + 2y' + 5y$.

**Solution.** Complete the square: $s^2 + 2s + 5 = (s+1)^2 + 2^2$. We need a 2 on top for the sine:

```math
\frac{1}{(s+1)^2 + 2^2} = \frac{1}{2}\cdot\frac{2}{(s+1)^2 + 2^2}
\quad\Longrightarrow\quad
h(t) = \tfrac{1}{2}e^{-t}\sin 2t.
```

**Check with the jump rule.** Before the kick the system is at rest. Afterwards it should start at $h(0) = 0$ with $h'(0) = 1/a = 1$. Indeed $h(0) = 0$ and $h'(t) = e^{-t}\left(\cos 2t - \tfrac{1}{2}\sin 2t\right)$, so $h'(0) = 1$ ✓.

---

## Common mistakes

1. **Mixing up the step and impulse transforms.** $`\mathcal{L}\{\delta(t-c)\} = e^{-cs}`$ has no $1/s$. $`\mathcal{L}\{u_c(t)\} = e^{-cs}/s`$ does.
2. **Forgetting the switch when inverting.** $\dfrac{e^{-2s}}{s^2+1}$ inverts to $u_2(t)\sin(t-2)$, not $\sin(t - 2)$ and not $u_2(t)\sin t$.
3. **Not simplifying $f(t)\delta(t-c)$.** Replace it by $f(c)\delta(t - c)$ first. Transforming $`t\,\delta(t-2)`$ as if it were a product of two transforms is a common dead end.
4. **Sifting when the impulse is outside the interval.** $`\int_0^5 f(t)\,\delta(t-7)\,dt = 0`$.
5. **Expecting $y$ to jump in a second-order problem.** It's $y'$ that jumps. If your $y$ is discontinuous at the kick, recheck the shift.
6. **Getting the jump size wrong when $a \ne 1$.** The jump in $y'$ is $k/a$, not $k$. For $2y'' + y = \delta(t-1)$ the velocity jumps by $\frac{1}{2}$.
7. **Treating $\delta(t-c)$ as a function with a value.** Saying "$\delta(t - c) = \infty$ at $c$" doesn't help with any computation. Think "area 1, all at one instant".
8. **Dropping the domain.** $e^{-cs}$ alone is valid for all $s$, but once it's combined with other terms the domain is the intersection.

## Special cases worth knowing

- **An impulse at $t = 0$.** This guide (like most ODE courses) uses $`\mathcal{L}\{\delta(t)\} = 1`$, with the initial conditions describing the state *just before* the kick. So $y'' + y = \delta(t)$ with $y(0) = y'(0) = 0$ gives $y = \sin t$, which starts with velocity 1. The kick has already happened by the time $t > 0$.
- **Several impulses.** Each one contributes its own $e^{-c_i s}$ term and its own jump. They add (Practice P18.D3 shows two equal kicks cancelling or reinforcing depending on timing).
- **Impulses and steps together.** Handle each term with its own rule; the forcing can contain both.
- **A delta times a function that vanishes there.** $`\sin t\;\delta(t - \pi) = 0`$: no kick at all.

## Exam strategy

- **Predict before you compute.** Write down "$y$ continuous, $y'$ jumps by $k/a$ at each kick". It takes five seconds and checks your final answer.
- **Separate the pieces of $Y(s)$**: one part from the initial conditions, one from each impulse. Each is a short partial fraction.
- **Match the numerator to the table** ($b$ on top for $\sin bt$) before inverting. That's where most lost factors come from.
- **Simplify $f(t)\delta(t-c)$ first**, and check whether each impulse is inside the interval of any integral.

## Summary

- $\delta(t - c)$ is an idealized instantaneous push of total size 1 at time $c$: zero away from $c$, area 1.
- **Sifting:** $`\int f(t)\delta(t - c)\,dt = f(c)`$ if $c$ is inside the interval, else 0. Also $f(t)\delta(t-c) = f(c)\delta(t-c)$.
- $`\mathcal{L}\{\delta(t-c)\} = e^{-cs}`$ for all $s$. A bare $e^{-cs}$ inverts to $\delta(t - c)$.
- In $`ay'' + by' + cy = k\,\delta(t - t_0)`$: $y$ is continuous and $y'$ jumps by $k/a$. In first-order problems, $y$ jumps by $k/a$.
- The impulse response $h(t)$ is the inverse of $1/(as^2 + bs + c)$: the system's reaction to one unit kick from rest.

## Practice

Problems sorted by difficulty: [practice/3-laplace/18-impulse-functions.md](../../practice/3-laplace/18-impulse-functions.md)
Full solutions: [solutions/3-laplace/18-impulse-functions.md](../../solutions/3-laplace/18-impulse-functions.md)

---

[Chapter index](../README.md) · Previous: [17 Step Functions](17-step-functions.md) · Next: [19 Convolution](19-convolution.md)
