# Practice 13 · Variation of Parameters

> Notes: [Chapter 13](../../notes/2-second-order/13-variation-of-parameters.md) · Solutions: [solutions/2-second-order/13-variation-of-parameters.md](../../solutions/2-second-order/13-variation-of-parameters.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every problem: write the equation in standard form, name $y_1$, $y_2$ and $W$, then compute $u_1' = -\frac{y_2g}{W}$ and $u_2' = \frac{y_1g}{W}$.

---

## A · Warm-up

**P13.A1.** For each equation, say whether undetermined coefficients can be used, or whether variation of parameters is needed. Give a one-line reason.

(a) $y'' + 4y = t^2e^{t}$ (b) $y'' + 4y = \ln t$ (c) $y'' - y = \sec t$ (d) $y'' + 2y' + 2y = e^{-t}\sin t$ (e) $t^2y'' + ty' - y = t$ (f) $y'' + y = \frac{1}{1 + t^2}$

**P13.A2.** For $y'' - 3y' + 2y = g(t)$, find a fundamental set and its Wronskian, and write $u_1'$ and $u_2'$ in terms of $g$.

**P13.A3.** Use variation of parameters with $y_1 = 1$, $y_2 = t$ to find a particular solution of $y'' = 6t$. Check your answer by integrating twice.

## B · Core

**P13.B1.** Find a particular solution of $y'' + 4y = 4\csc 2t$ on $0 < t < \frac{\pi}{2}$.

**P13.B2.** Find a particular solution of $y'' - 3y' + 2y = \frac{e^{3t}}{1 + e^{t}}$. (The substitution $w = e^{t}$ helps with the integrals.)

**P13.B3.** Find a particular solution of $y'' + 2y' + y = e^{-t}\ln t$ for $t > 0$.

**P13.B4.** The functions $y_1 = t^2$ and $y_2 = t^{-1}$ solve $t^2y'' - 2y = 0$ for $t > 0$. Find a particular solution of $t^2y'' - 2y = 3t$.

**P13.B5.** Solve $y'' - 2y' + y = \frac{e^{t}}{t}$, $y(1) = 0$, $y'(1) = 0$.

<details>
<summary>Hint for B2</summary>

$u_1' = -\frac{e^{2t}}{1 + e^{t}}$ and $u_2' = \frac{e^{t}}{1 + e^{t}}$. With $w = e^{t}$, $`dw = e^{t}\,dt`$, the first becomes $`-\int \frac{w}{1 + w}\,dw`$, and $\frac{w}{1 + w} = 1 - \frac{1}{1 + w}$.
</details>

## C · Exam-style

**P13.C1.** In P11.B2 you found that $y_1 = e^{-t}$ and $y_2 = t - 1$ solve $ty'' + (t - 1)y' - y = 0$ for $t > 0$. Find a particular solution of

```math
ty'' + (t - 1)\,y' - y = t^2.
```

**P13.C2.** Find a particular solution of $y'' - y' - 2y = 3e^{-t}$ in two ways: by undetermined coefficients and by variation of parameters. Explain why the answers look different but are both correct.

**P13.C3 (spot the error).** For $t^2y'' - 2y = 2t^4$ ($t > 0$), with $y_1 = t^2$, $y_2 = t^{-1}$ and $W = -3$, a student uses $g = 2t^4$ in the formulas and gets $Y = \frac{t^6}{14}$. Show that this $Y$ doesn't solve the equation, find the mistake, and find the correct $Y$.

**P13.C4.** Consider $y'' - y = g(t)$.

(a) Using $y_1 = e^{t}$, $y_2 = e^{-t}$ and definite integrals from $0$ to $t$, show that

```math
Y(t) = \int_0^t \sinh(t - s)\,g(s)\,ds.
```

(b) Evaluate this integral for $g(t) = e^{2t}$, and compare with the answer from undetermined coefficients.

## D · Challenge

**P13.D1.** Solve the system $u_1'y_1 + u_2'y_2 = 0$, $u_1'y_1' + u_2'y_2' = g$ for $u_1'$ and $u_2'$ by elimination (without Cramer's rule), and confirm the formulas of Section 13.1.

**P13.D2.** Show that

```math
Y(t) = \int_{t_0}^{t} \frac{y_1(s)\,y_2(t) - y_1(t)\,y_2(s)}{W(s)}\,g(s)\,ds
```

satisfies $Y(t_0) = 0$ and $Y'(t_0) = 0$. (Differentiate under the integral sign, using $`\frac{d}{dt}\int_{t_0}^{t} F(t, s)\,ds = F(t, t) + \int_{t_0}^{t} \frac{\partial F}{\partial t}(t, s)\,ds`$.)

**P13.D3.** For $y'' + \omega^2y = g(t)$ with $\omega > 0$, show that the solution with $y(0) = y'(0) = 0$ is

```math
y(t) = \frac{1}{\omega}\int_0^t \sin\omega(t - s)\,g(s)\,ds,
```

and evaluate it for $g = 1$. Compare with the convolution formula from [Chapter 19](../../notes/3-laplace/19-convolution.md).

---

[Back to Chapter 13](../../notes/2-second-order/13-variation-of-parameters.md) · [Solutions](../../solutions/2-second-order/13-variation-of-parameters.md)
