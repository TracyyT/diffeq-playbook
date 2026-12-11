# 19 · Convolution

> **Part 3 · Laplace Transforms** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 16](16-inverse-transforms-ivps.md) (inverting transforms, solving IVPs) and [Chapter 18](18-impulse-functions.md) (the impulse response). [Chapter 17](17-step-functions.md) is used in two examples.
>
> **After this chapter you can:**
> - compute a convolution integral by hand, including when one function is a step;
> - use the convolution theorem in both directions: to invert products and to transform integrals;
> - invert products that partial fractions can't handle with the usual table;
> - write the solution of an IVP with an *unspecified* forcing $g(t)$ as a single formula.

---

## The idea in one paragraph

The Laplace transform turns sums into sums, but it does **not** turn products into products: $`\mathcal{L}\{fg\} \ne F(s)G(s)`$ (Chapter 15). So what *does* $F(s)G(s)$ come from? The answer is a new way of combining two functions called **convolution**, written $`f * g`$. It's an integral that mixes the two functions together, and the **convolution theorem** says $`\mathcal{L}\{f * g\} = F(s)G(s)`$. This matters for ODEs because the solution of an IVP always contains a product $H(s)G(s)$: the system's transfer function times the forcing's transform. Convolution turns that product back into time, giving one formula that works for *any* forcing.

## When to use this chapter

- You need $`\mathcal{L}^{-1}\{F(s)G(s)\}`$ and you know $f$ and $g$ separately, especially when partial fractions would be painful or need table entries you don't have (like $\frac{1}{(s^2+1)^2}$).
- You need the transform of an integral of the form $`\int_0^t f(t - \tau)g(\tau)\,d\tau`$.
- An IVP's forcing is "an arbitrary function $g(t)$", or you're asked to express the answer as an integral.

---

## 19.1 The definition

> [!IMPORTANT]
> The **convolution** of $f$ and $g$ is the function
> ```math
> (f * g)(t) = \int_0^t f(t - \tau)\,g(\tau)\,d\tau .
> ```

Here $\tau$ is the integration variable and $t$ is fixed while you integrate. The result is a function of $t$.

**One way to picture it.** Think of $g(\tau)$ as an input arriving at time $\tau$, and $f$ as how strongly the system still feels an input $(t - \tau)$ time units later. Then $`(f * g)(t)`$ adds up all past inputs, each weighted by how long ago it happened. It's a **weighted memory** of $g$.

**How to compute one.** Substitute $t - \tau$ into $f$ and $\tau$ into $g$, multiply, and integrate in $\tau$ from 0 to $t$. Treat $t$ as a constant throughout. That's the step students most often get wrong.

### Example 19.1: two exponentials

Compute $`e^t * e^{2t}`$.

**Solution.** Here $f(t) = e^t$ and $g(t) = e^{2t}$, so $f(t - \tau) = e^{t - \tau}$ and $g(\tau) = e^{2\tau}$:

```math
(e^t * e^{2t})(t) = \int_0^t e^{t-\tau}e^{2\tau}\,d\tau = e^t\int_0^t e^{\tau}\,d\tau = e^t\left(e^t - 1\right) = e^{2t} - e^t.
```

The $e^t$ comes out of the integral because it doesn't depend on $\tau$, and $e^{-\tau}e^{2\tau} = e^{\tau}$.

**Check with transforms** (we'll justify this in 19.3): $\frac{1}{s-1}\cdot\frac{1}{s-2} = \frac{1}{s-2} - \frac{1}{s-1}$ by cover-up, which inverts to $e^{2t} - e^t$ ✓.

### Example 19.2: convolving with 1 gives a running integral

Compute $`1 * e^{-3t}`$.

**Solution.** With $f = 1$, $f(t - \tau) = 1$:

```math
(1 * e^{-3t})(t) = \int_0^t 1\cdot e^{-3\tau}\,d\tau = \left[-\frac{e^{-3\tau}}{3}\right]_0^t = \frac{1 - e^{-3t}}{3}.
```

In general $`(1 * g)(t) = \int_0^t g(\tau)\,d\tau`$: convolving with 1 means "accumulate $g$ from 0 to $t$". Combined with the convolution theorem, that gives a useful fact: $`\mathcal{L}\left\{\int_0^t g(\tau)\,d\tau\right\} = \frac{G(s)}{s}`$. Dividing by $s$ integrates, just as multiplying by $s$ differentiates.

> [!WARNING]
> $`1 * f`$ is **not** $f$. Convolution isn't multiplication, and the number 1 is not its identity. ($`1 * t = t^2/2`$, for example.) The identity for convolution is the delta: $`\delta * f = f`$ (Section 19.4).

### Example 19.3: convolving with a step function

Compute $`e^{-t} * u_1(t)`$.

**Solution.** The integrand is $e^{-(t-\tau)}u_1(\tau)$. The step is 0 for $\tau < 1$, so it changes the **limits**, not the formula:

- If $t < 1$: every $\tau$ in $[0, t]$ is less than 1, so the integrand is 0 and $`(e^{-t} * u_1)(t) = 0`$.
- If $t \ge 1$: only $\tau \in [1, t]$ contributes:

```math
\int_1^t e^{-(t-\tau)}\,d\tau = \Big[e^{-(t-\tau)}\Big]_{\tau=1}^{\tau=t} = e^{0} - e^{-(t-1)} = 1 - e^{-(t-1)}.
```

Together: $`(e^{-t} * u_1)(t) = u_1(t)\left(1 - e^{-(t-1)}\right)`$.

![Left panel, titled "the integrand at one time t": with t = 2.5, the dashed step u_1(τ) is 0 before τ = 1 and 1 after. The solid curve e^(−(t−τ)) rises from about 0.08 at τ = 0 to 1 at τ = 2.5. The region under the solid curve between τ = 1 and τ = 2.5 is shaded and labeled "area = (f*g)(2.5)". Right panel: the graph of (f*g)(t) = u_1(t)(1 − e^(−(t−1))), zero until t = 1 and then rising toward 1, with a dot at t = 2.5 marking the shaded area.](../../assets/figures/ch19-flip-and-slide.svg)

**Check with transforms:** $\frac{1}{s+1}\cdot\frac{e^{-s}}{s} = e^{-s}\cdot\frac{1}{s(s+1)}$. Cover-up gives $\frac{1}{s(s+1)} = \frac{1}{s} - \frac{1}{s+1}$, which inverts to $1 - e^{-t}$. Delay it by 1 (Chapter 17): $u_1(t)\left(1 - e^{-(t-1)}\right)$ ✓.

## 19.2 Properties

| Property | Statement |
|---|---|
| Commutative | $`f * g = g * f`$ |
| Distributive | $`f * (g_1 + g_2) = f * g_1 + f * g_2`$ |
| Associative | $`(f * g) * h = f * (g * h)`$ |
| Zero | $`f * 0 = 0`$ |
| **Not** an identity | $`f * 1 \ne f`$ in general |

**Why commutative.** Substitute $w = t - \tau$. Then $d\tau = -dw$, and the limits $\tau = 0, t$ become $w = t, 0$:

```math
\int_0^t f(t-\tau)g(\tau)\,d\tau = \int_t^0 f(w)g(t-w)\,(-dw) = \int_0^t g(t-w)f(w)\,dw = (g * f)(t).
```

**Use it to simplify.** You can put the shift $t - \tau$ on whichever function makes the integral easier. Usually that's the simpler one, or the step function.

## 19.3 The convolution theorem

> [!IMPORTANT]
> **Convolution theorem.** If $`F(s) = \mathcal{L}\{f\}`$ and $`G(s) = \mathcal{L}\{g\}`$ both exist for $s > a$, then
> ```math
> \mathcal{L}\{f * g\} = F(s)\,G(s), \qquad s > a.
> ```
> Equivalently, $`\mathcal{L}^{-1}\{F(s)G(s)\} = (f * g)(t)`$.

**Why it's true (sketch).** Write $F(s)G(s)$ as a double integral:

```math
F(s)G(s) = \int_0^\infty e^{-s\tau}g(\tau)\left(\int_0^\infty e^{-s w}f(w)\,dw\right)d\tau.
```

In the inner integral, substitute $w = t - \tau$ (so $t$ runs from $\tau$ to $\infty$): $`\int_\tau^\infty e^{-s(t - \tau)}f(t - \tau)\,dt`$. Multiply by $e^{-s\tau}$, and the exponentials combine to $e^{-st}$:

```math
F(s)G(s) = \int_0^\infty\!\!\int_\tau^\infty e^{-st}f(t-\tau)g(\tau)\,dt\,d\tau.
```

The region is $0 \le \tau \le t < \infty$. Swap the order to integrate $\tau$ from 0 to $t$ first:

```math
F(s)G(s) = \int_0^\infty e^{-st}\left(\int_0^t f(t-\tau)g(\tau)\,d\tau\right)dt = \mathcal{L}\{f * g\}.
```

### Example 19.4: an inverse that partial fractions can't do with our table

Find $`\mathcal{L}^{-1}\left\{\dfrac{1}{(s^2+1)^2}\right\}`$.

The denominator is a *repeated irreducible quadratic*. Partial fractions would leave terms like $\frac{1}{(s^2+1)^2}$ that aren't in the table. Convolution handles it.

**Step 1: see it as a product.** $\dfrac{1}{(s^2+1)^2} = \dfrac{1}{s^2+1}\cdot\dfrac{1}{s^2+1}$, and each factor is $`\mathcal{L}\{\sin t\}`$. So the answer is $`\sin * \sin`$.

**Step 2: set up the integral.**

```math
(\sin * \sin)(t) = \int_0^t \sin(t - \tau)\sin\tau\,d\tau.
```

**Step 3: product-to-sum.** Use $\sin A\sin B = \frac{1}{2}\big[\cos(A - B) - \cos(A + B)\big]$ with $A = t - \tau$ and $B = \tau$. Then $A - B = t - 2\tau$ and $A + B = t$:

```math
\int_0^t \sin(t-\tau)\sin\tau\,d\tau = \frac{1}{2}\int_0^t \Big[\cos(t - 2\tau) - \cos t\Big]\,d\tau.
```

**Step 4: integrate in $\tau$** (remember $\cos t$ is a constant here):

```math
\int_0^t\cos(t - 2\tau)\,d\tau = \Big[-\tfrac{1}{2}\sin(t - 2\tau)\Big]_0^t = -\tfrac{1}{2}\sin(-t) + \tfrac{1}{2}\sin t = \sin t,
\qquad
\int_0^t \cos t\,d\tau = t\cos t.
```

**Step 5: assemble.**

```math
\mathcal{L}^{-1}\left\{\frac{1}{(s^2+1)^2}\right\} = \frac{1}{2}\big(\sin t - t\cos t\big).
```

The $t\cos t$ term is the "resonance" behavior you'll meet in forced spring–mass systems.

### Example 19.5: transforming an integral

Find the transform of $`f(t) = \displaystyle\int_0^t e^{2(t-\tau)}\tau^2\,d\tau`$.

**Solution.** Recognize the shape $`\int_0^t (\text{something of } t - \tau)(\text{something of } \tau)\,d\tau`$: it's $`e^{2t} * t^2`$. Don't compute the integral. Use the theorem:

```math
\mathcal{L}\{f\} = \mathcal{L}\{e^{2t}\}\cdot\mathcal{L}\{t^2\} = \frac{1}{s-2}\cdot\frac{2}{s^3} = \frac{2}{s^3(s-2)}, \qquad s > 2.
```

The domain is where both transforms exist: $s > 2$ and $s > 0$.

## 19.4 Solving IVPs with any forcing

Here's where convolution really pays off.

### Example 19.6: a formula for every g

Solve $y'' + 3y' + 2y = g(t)$, $y(0) = 1$, $y'(0) = 0$, where $g$ is any function with a Laplace transform $G(s)$.

**Step 1: transform.** With $y(0) = 1$ and $y'(0) = 0$:

```math
(s^2Y - s) + 3(sY - 1) + 2Y = G(s)
\quad\Longrightarrow\quad
(s^2 + 3s + 2)Y = s + 3 + G(s).
```

**Step 2: solve, keeping the two parts separate.** With $s^2 + 3s + 2 = (s+1)(s+2)$:

```math
Y(s) = \underbrace{\frac{s+3}{(s+1)(s+2)}}_{\text{from the ICs}} + \underbrace{\frac{1}{(s+1)(s+2)}}_{H(s)}\,G(s).
```

**Step 3: invert each part.** Cover-up on the first: at $s = -1$, $\frac{2}{1} = 2$; at $s = -2$, $\frac{1}{-1} = -1$. So it inverts to $2e^{-t} - e^{-2t}$. Cover-up on $H$: $\frac{1}{s+1} - \frac{1}{s+2}$, so $h(t) = e^{-t} - e^{-2t}$.

**Step 4: the product $H(s)G(s)$ inverts to $`h * g`$.**

```math
\boxed{\,y(t) = 2e^{-t} - e^{-2t} + \int_0^t \Big(e^{-(t-\tau)} - e^{-2(t-\tau)}\Big)\,g(\tau)\,d\tau.\,}
```

That's a complete answer. You may leave the integral unevaluated when $g$ isn't specified.

**Check with a specific $g$.** Take $g(t) = 2$. The integral becomes

```math
2\int_0^t \Big(e^{-(t-\tau)} - e^{-2(t-\tau)}\Big)d\tau = 2\Big[(1 - e^{-t}) - \tfrac{1}{2}(1 - e^{-2t})\Big] = 1 - 2e^{-t} + e^{-2t},
```

and $y = (2e^{-t} - e^{-2t}) + (1 - 2e^{-t} + e^{-2t}) = 1$. Does that make sense? $y \equiv 1$ satisfies $0 + 0 + 2 = 2$ and both initial conditions ✓. The system starts at its equilibrium and stays there.

### The general picture

For $ay'' + by' + cy = g(t)$, the same steps always give

```math
y(t) = \underbrace{y_{\text{free}}(t)}_{\text{driven by the ICs}} + \underbrace{(h * g)(t)}_{\text{driven by the forcing}},
\qquad
h = \mathcal{L}^{-1}\left\{\frac{1}{as^2 + bs + c}\right\}.
```

Here $h$ is the **impulse response** from Chapter 18: how the system reacts to a single unit kick. The formula says that the response to any forcing is a weighted sum of responses to kicks, one kick of size $`g(\tau)\,d\tau`$ at each past time $\tau$. (Engineers call this Duhamel's principle.)

This also explains $`\delta * f = f`$. The delta's transform is 1, so $`\mathcal{L}\{\delta * f\} = 1\cdot F(s) = F(s)`$. Convolving with a single unit kick at time 0 changes nothing.

---

## Common mistakes

1. **Treating convolution as multiplication.** $`f * g`$ is an integral, and $`1 * f \ne f`$.
2. **Forgetting to substitute $t - \tau$.** In $`t * t`$, the integrand is $(t - \tau)\tau$, not $t\tau$. (Practice P19.C4.)
3. **Integrating with respect to $t$** instead of $\tau$, or treating $t$ as a variable inside the integral. $t$ is a constant until the very end.
4. **Ignoring a step function's effect on the limits.** $u_c(\tau)$ makes the lower limit $c$, and the answer is 0 for $t < c$.
5. **Splitting a product with $\mathcal{L}^{-1}$ term by term.** $`\mathcal{L}^{-1}\{FG\} \ne \mathcal{L}^{-1}\{F\}\cdot\mathcal{L}^{-1}\{G\}`$. It's the convolution.
6. **Evaluating integrals you don't need to.** When the problem says "express as a convolution" or $g$ is arbitrary, stop at the integral.
7. **Dropping the domain** when transforming a convolution: it's where both transforms exist.

## Special cases worth knowing

- **$`1 * g = \int_0^t g`$**, so $`\mathcal{L}\left\{\int_0^t g\right\} = G(s)/s`$.
- **Repeated convolution of 1:** $`1 * 1 = t`$, $`1 * 1 * 1 = t^2/2`$, and $n$ copies give $\frac{t^{n-1}}{(n-1)!}$, matching $\frac{1}{s^n}$ (P19.D2).
- **Convolution isn't positive by default.** If $f$ and $g$ are both $\ge 0$ then so is $`f * g`$. But when the functions change sign, anything goes: $`(\sin * \sin)(2\pi) = -\pi`$.
- **Integral equations** like $`y(t) = 1 + \int_0^t y(\tau)\sin(t-\tau)\,d\tau`$ become algebra after transforming (P19.D1).

## Exam strategy

- **Spot the shape.** Any $`\int_0^t (\ldots t - \tau \ldots)(\ldots \tau \ldots)\,d\tau`$ is a convolution, so transform it with $F \cdot G$ instead of integrating.
- **For an inverse of a product, try partial fractions first.** Use convolution when partial fractions fail, or when one factor is an unspecified $G(s)$.
- **Use commutativity** to put $t - \tau$ on the simpler function.
- **For "arbitrary $g$" IVPs,** keep the initial-condition part and the $H(s)G(s)$ part separate from the start. The answer is (free response) + $`h * g`$.
- **Check with transforms.** A convolution you computed by hand can be checked by inverting $F(s)G(s)$ with partial fractions, when that's possible.

## Summary

- $`(f * g)(t) = \int_0^t f(t-\tau)g(\tau)\,d\tau`$: a weighted memory of $g$. Treat $t$ as a constant while integrating.
- It's commutative, distributive, and associative. Its identity is $\delta$, not 1, and $`1 * g = \int_0^t g`$.
- **Convolution theorem:** $`\mathcal{L}\{f * g\} = F(s)G(s)`$. Use it to invert products and to transform integrals.
- For $ay'' + by' + cy = g$: $`y = y_{\text{free}} + h * g`$, where $h$ is the impulse response, the inverse of $\frac{1}{as^2+bs+c}$.

## Practice

Problems sorted by difficulty: [practice/3-laplace/19-convolution.md](../../practice/3-laplace/19-convolution.md)
Full solutions: [solutions/3-laplace/19-convolution.md](../../solutions/3-laplace/19-convolution.md)

---

[Chapter index](../README.md) · Previous: [18 Impulse Functions](18-impulse-functions.md) · Next: [20 Power Series Review](../4-power-series/20-power-series.md)
