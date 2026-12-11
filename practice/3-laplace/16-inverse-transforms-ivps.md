# Practice 16 · Inverse Transforms and Solving IVPs

> Notes: [Chapter 16](../../notes/3-laplace/16-inverse-transforms-ivps.md) · Solutions: [solutions/3-laplace/16-inverse-transforms-ivps.md](../../solutions/3-laplace/16-inverse-transforms-ivps.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For partial-fraction problems, write the *form* of the decomposition before finding any constants. For IVPs, check $y(0)$ and $y'(0)$ at the end.

---

## A · Warm-up

Find each inverse transform. These need the table only, after fixing constants.

**P16.A1.** $`\mathcal{L}^{-1}\left\{\dfrac{4}{s^3}\right\}`$

**P16.A2.** $`\mathcal{L}^{-1}\left\{\dfrac{3}{s+5}\right\}`$

**P16.A3.** $`\mathcal{L}^{-1}\left\{\dfrac{2s}{s^2+16}\right\}`$

**P16.A4.** $`\mathcal{L}^{-1}\left\{\dfrac{5}{s^2+25}\right\}`$

**P16.A5.** $`\mathcal{L}^{-1}\left\{\dfrac{1}{(s-3)^4}\right\}`$

**P16.A6.** $`\mathcal{L}^{-1}\left\{\dfrac{s+1}{(s+1)^2+9}\right\}`$

## B · Core

**P16.B1.** $`\mathcal{L}^{-1}\left\{\dfrac{s+11}{s^2+s-6}\right\}`$

**P16.B2.** $`\mathcal{L}^{-1}\left\{\dfrac{3s-2}{(s-2)^2}\right\}`$

**P16.B3.** $`\mathcal{L}^{-1}\left\{\dfrac{4s+5}{s^2+6s+13}\right\}`$

**P16.B4.** $`\mathcal{L}^{-1}\left\{\dfrac{6}{s(s+1)(s+3)}\right\}`$

**P16.B5.** $`\mathcal{L}^{-1}\left\{\dfrac{5s+3}{(s-1)(s^2+2s+5)}\right\}`$

**P16.B6.** Solve $y'' - 5y' + 6y = 0$, $y(0) = 2$, $y'(0) = 5$.

**P16.B7.** Solve $y' - y = e^{t}$, $y(0) = 0$.

<details>
<summary>Hint for B2</summary>

Rewrite the numerator in powers of $(s - 2)$.
</details>

<details>
<summary>Hint for B5</summary>

Check the discriminant of $s^2 + 2s + 5$ first. Use cover-up for the linear factor, then compare coefficients.
</details>

## C · Exam-style

**P16.C1.** Find $`\mathcal{L}^{-1}\left\{\dfrac{2s+1}{s^2+2s+k}\right\}`$ for $k = -3$, $k = 1$, and $k = 5$. For each, say which case of the discriminant you're in.

**P16.C2.** Solve $y'' + 2y' + y = 4e^{-t}$, $y(0) = 1$, $y'(0) = 0$.

**P16.C3.** Solve $y'' + 9y = 18t$, $y(0) = 1$, $y'(0) = 0$.

**P16.C4.** Solve $y'' - 2y' + 2y = 2$, $y(0) = 0$, $y'(0) = 1$.

**P16.C5 (spot the error).** A student writes

```math
\frac{1}{(s+1)^2(s-2)} = \frac{A}{(s+1)^2} + \frac{B}{s-2}
```

and can't find $A$ and $B$. Explain why no $A$ and $B$ work, give the correct form, and find $`\mathcal{L}^{-1}\left\{\dfrac{1}{(s+1)^2(s-2)}\right\}`$.

## D · Challenge

**P16.D1.** Solve the third-order IVP $y''' - y' = 0$, $y(0) = 1$, $y'(0) = 0$, $y''(0) = 2$, using $`\mathcal{L}\{y'''\} = s^3Y - s^2y(0) - sy'(0) - y''(0)`$.

**P16.D2.** For $y'' + 4y' + 4y = 0$ with *general* initial conditions $y(0) = y_0$, $y'(0) = y_1$, find $Y(s)$ and invert it. Use your answer to explain why every solution is a combination of $e^{-2t}$ and $te^{-2t}$.

**P16.D3.** The fraction $\dfrac{s^2}{s^2+1}$ is improper. Use division to write it as a constant plus a proper fraction, then find its inverse transform. (You'll need Chapter 18.)

**P16.D4.** Two students invert $\dfrac{2}{s(s^2+4)}$. One gets $\frac{1}{2}(1 - \cos 2t)$; the other gets $\sin^2 t$. Who is right?

---

[Back to Chapter 16](../../notes/3-laplace/16-inverse-transforms-ivps.md) · [Solutions](../../solutions/3-laplace/16-inverse-transforms-ivps.md)
