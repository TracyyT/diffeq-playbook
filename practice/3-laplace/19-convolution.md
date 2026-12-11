# Practice 19 · Convolution

> Notes: [Chapter 19](../../notes/3-laplace/19-convolution.md) · Solutions: [solutions/3-laplace/19-convolution.md](../../solutions/3-laplace/19-convolution.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Recall $`(f * g)(t) = \int_0^t f(t-\tau)g(\tau)\,d\tau`$ and $`\mathcal{L}\{f * g\} = F(s)G(s)`$.

---

## A · Warm-up

**P19.A1.** Compute $`1 * t^2`$ from the definition.

**P19.A2.** Compute $`e^{t} * 1`$ from the definition. (Which order is easier to integrate?)

**P19.A3.** Find $`\mathcal{L}\{t^2 * e^{4t}\}`$ without computing the convolution.

**P19.A4.** Find $`\mathcal{L}\left\{\int_0^t \sin 3\tau\,d\tau\right\}`$ without computing the integral.

**P19.A5.** Write $`\mathcal{L}^{-1}\left\{\dfrac{1}{s+2}\cdot\dfrac{s}{s^2+1}\right\}`$ as a convolution integral. Don't evaluate it.

**P19.A6.** True or false: $`f * 1 = f`$ for every $f$. Justify with an example.

## B · Core

**P19.B1.** Compute $`e^{-t} * e^{-t}`$, then check your answer with the convolution theorem.

**P19.B2.** Compute $`t * e^{t}`$ from the definition, then check it with partial fractions.

**P19.B3.** Compute $`e^{2t} * u_3(t)`$. Give the answer for $t < 3$ and for $t \ge 3$, then write it with a step function.

**P19.B4.** Use convolution to find $`\mathcal{L}^{-1}\left\{\dfrac{1}{s(s^2+4)}\right\}`$. Check with partial fractions.

**P19.B5.** Find the Laplace transform of $`f(t) = \displaystyle\int_0^t (t-\tau)^3e^{-\tau}\,d\tau`$.

**P19.B6.** Find $`\mathcal{L}^{-1}\left\{\dfrac{1}{(s-1)(s+3)}\right\}`$ by evaluating a convolution, and confirm it with cover-up.

<details>
<summary>Hint for B3</summary>

Put the shift on the exponential: integrate $e^{2(t-\tau)}u_3(\tau)$. The step changes the lower limit.
</details>

## C · Exam-style

**P19.C1.** Let $g(t)$ be any function with a Laplace transform. Solve

```math
y'' + 2y' + 5y = g(t), \qquad y(0) = 0,\; y'(0) = 1,
```

writing your answer using a convolution integral.

**P19.C2.** Use your formula from C1 with $g(t) = 5$ to find $y(t)$ explicitly. Check that it satisfies the ODE and both initial conditions.

**P19.C3.** Compute $`\sin t * \cos t`$ from the definition, using a product-to-sum identity. Use your answer to find $`\mathcal{L}^{-1}\left\{\dfrac{s}{(s^2+1)^2}\right\}`$.

**P19.C4 (spot the error).** A student computes

```math
t * t = \int_0^t t\cdot\tau\,d\tau = t\cdot\frac{t^2}{2} = \frac{t^3}{2}.
```

Find the mistake, give the correct value, and check it with the convolution theorem.

**P19.C5.** Solve $y'' + y = u_2(t)$, $y(0) = y'(0) = 0$, by writing $`y = h * g`$ with the impulse response $h$ and computing the integral. Compare with the method of Chapter 17.

## D · Challenge

**P19.D1.** Solve the integral equation

```math
y(t) = 1 + \int_0^t y(\tau)\sin(t - \tau)\,d\tau .
```

(Hint: the integral is a convolution. Transform both sides.)

**P19.D2.** Show that $`(1 * 1) * 1 = 1 * (1 * 1) = \frac{t^2}{2}`$. What is the convolution of $n$ copies of 1? Explain using transforms.

**P19.D3.** Solve $`y(t) + \displaystyle\int_0^t y(\tau)\,d\tau = 1`$.

**P19.D4.** Show that $`(\sin * \sin)(2\pi) = -\pi`$. Why doesn't this contradict "$`f * g \ge 0`$ whenever $f, g \ge 0$"?

---

[Back to Chapter 19](../../notes/3-laplace/19-convolution.md) · [Solutions](../../solutions/3-laplace/19-convolution.md)
