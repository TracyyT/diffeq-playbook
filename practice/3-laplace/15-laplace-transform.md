# Practice 15 · The Laplace Transform

> Notes: [Chapter 15](../../notes/3-laplace/15-laplace-transform.md) · Solutions: [solutions/3-laplace/15-laplace-transform.md](../../solutions/3-laplace/15-laplace-transform.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

State the domain of $s$ for every transform. "From the definition" means: write $\int_0^A$, compute it, then take $A \to \infty$.

---

## A · Warm-up

Use the table.

**P15.A1.** $`\mathcal{L}\{5\}`$

**P15.A2.** $`\mathcal{L}\{e^{-4t}\}`$

**P15.A3.** $`\mathcal{L}\{t^3\}`$

**P15.A4.** $`\mathcal{L}\{\cos 6t\}`$

**P15.A5.** $`\mathcal{L}\{\sinh 2t\}`$

**P15.A6.** $`\mathcal{L}\{e^{3t} + 7\}`$. Pay attention to the domain.

## B · Core

**P15.B1.** From the definition, find $`\mathcal{L}\{e^{-2t}\}`$.

**P15.B2.** From the definition, find the transform of

```math
f(t) = \begin{cases} 4, & 0 \le t < 2,\\ 0, & t \ge 2. \end{cases}
```

For which $s$ is it defined? What is its value at $s = 0$?

**P15.B3.** $`\mathcal{L}\{2t^2 - 3\cos 4t + e^{5t}\}`$

**P15.B4.** $`\mathcal{L}\{(t-1)^2\}`$

**P15.B5.** $`\mathcal{L}\{\sin^2 3t\}`$. Write the answer as a single fraction.

**P15.B6.** $`\mathcal{L}\{t^2e^{2t} - e^{-t}\sin 2t\}`$

**P15.B7.** $`\mathcal{L}\{(e^{t} + e^{-t})^2\}`$

<details>
<summary>Hint for B4, B5, B7</summary>

None of these are in the table as written. Expand, or use $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$.
</details>

## C · Exam-style

**P15.C1.** From the definition, find $`\mathcal{L}\{te^{-t}\}`$. Justify every limit.

**P15.C2.** From the definition, find the transform of

```math
f(t) = \begin{cases} e^{t}, & 0 \le t < 2,\\ 0, & t \ge 2. \end{cases}
```

Explain why the transform is defined for every real $s$, even though $`\mathcal{L}\{e^t\}`$ alone needs $s > 1$. What happens at $s = 1$?

**P15.C3.** For each function, decide whether the existence theorem guarantees a Laplace transform. If it does, give an $a$ such that the transform exists for $s > a$. If it doesn't, say which condition fails.

(a) $t^5 e^{3t}$ (b) $e^{t^3}$ (c) $\dfrac{1}{t - 2}$ (d) $\sin(e^{t})$

**P15.C4.** Let $`F(s) = \mathcal{L}\{f(t)\}`$, where $f(0) = 2$ and $f'(0) = -1$. Use the derivative rule to write $`\mathcal{L}\{f'' - 3f' + 2f\}`$ in terms of $F(s)$, collecting terms.

**P15.C5 (spot the error).** A student writes: "$`\mathcal{L}\{e^{2t}\} = \frac{1}{s-2}`$, valid for all $s \ne 2$." What's wrong, and why?

## D · Challenge

**P15.D1.** Use integration by parts to show that $`\mathcal{L}\{t^n\} = \dfrac{n}{s}\,\mathcal{L}\{t^{n-1}\}`$ for $s > 0$ and $n \ge 1$. Then explain why this gives $`\mathcal{L}\{t^n\} = \dfrac{n!}{s^{n+1}}`$.

**P15.D2.** Show directly that $`\int_0^\infty e^{-st}e^{t^2}\,dt`$ diverges for every real $s$. (Hint: compare the integrand with 1 once $t \ge s$.)

**P15.D3.** Starting from $`\mathcal{L}\{\cosh bt\} = \dfrac{s}{s^2 - b^2}`$, use the derivative rule to find $`\mathcal{L}\{\sinh bt\}`$. No integration allowed.

**P15.D4 (spot the error).** A student claims that because the transform is linear, $`\mathcal{L}\{f(t)g(t)\} = \mathcal{L}\{f(t)\}\,\mathcal{L}\{g(t)\}`$. Give the simplest counterexample you can.

---

[Back to Chapter 15](../../notes/3-laplace/15-laplace-transform.md) · [Solutions](../../solutions/3-laplace/15-laplace-transform.md)
