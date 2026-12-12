# Solutions 23 · Systems of ODEs and a Matrix Review

> Problems: [practice/5-systems/23-systems.md](../../practice/5-systems/23-systems.md) · Notes: [Chapter 23](../../notes/5-systems/23-systems.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch23_systems.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $`\mathbf{A} = \begin{pmatrix} 2 & -1 \\ 1 & 3 \end{pmatrix}`$, $\mathbf{g} = (t, 0)^T$; nonhomogeneous |
| A2 | (a) $`\begin{pmatrix} 0 & 1 \\ -6 & 5 \end{pmatrix}`$ (b) $`\begin{pmatrix} 0 & 1 \\ 1 & -t \end{pmatrix}`$, $\mathbf{g} = (0, \cos t)^T$ |
| A3 | $`\mathbf{A}\mathbf{B} = \begin{pmatrix} 5 & 7 \\ -1 & -4 \end{pmatrix}`$, $`\mathbf{B}\mathbf{A} = \begin{pmatrix} 3 & 7 \\ 1 & -2 \end{pmatrix}`$, $\det\mathbf{A} = -1$, $\mathbf{A}^{-1} = \mathbf{A}$ |
| A4 | yes; no |
| B1 | $\mathbf{x} = c_1e^{2t}(2, 1)^T + c_2e^{-t}(1, 2)^T$ |
| B2 | (b) $W = -3e^{-5t}$ (c) $\mathbf{x} = e^{-t}(1, 2)^T + 2e^{-4t}(1, -1)^T$ |
| B3 | $\det\mathbf{M} = k - 4$; $k = 4$; $\mathbf{v} = (-2, 1, 1)^T$ |
| B4 | equilibrium $(400, 800)^T$: 4 g/L in both tanks |
| B5 | $`\mathbf{A} = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 2 & 1 & -2 \end{pmatrix}`$, $\mathbf{g} = (0, 0, e^t)^T$, $\mathbf{x}(0) = (1, 0, -1)^T$ |
| C1 | see solution |
| C2 | $x_1 = e^{-t}(\cos t - 3\sin t)$, $x_2 = e^{-t}(\cos t - \sin t)$ |
| C3 | (a) $4\det\mathbf{A}$; see solution for (b)–(d) |
| C4 | $\mathbf{x} = e^{2t}(1, 1)^T - e^{-t}(1, -2)^T$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P23.A1

Read off the coefficients of $x_1$ and $x_2$ row by row, and put everything else in $\mathbf{g}$:

```math
\mathbf{x}' = \begin{pmatrix} 2 & -1 \\ 1 & 3 \end{pmatrix}\mathbf{x} + \begin{pmatrix} t \\ 0 \end{pmatrix}.
```

$\mathbf{g} \ne \mathbf{0}$, so the system is **nonhomogeneous**.

### P23.A2

**(a)** $y'' = 5y' - 6y$. With $x_1 = y$, $x_2 = y'$: $x_1' = x_2$, $x_2' = -6x_1 + 5x_2$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 \\ -6 & 5 \end{pmatrix}\mathbf{x}.
```

**(b)** $y'' = y - ty' + \cos t$, so $x_2' = x_1 - tx_2 + \cos t$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 \\ 1 & -t \end{pmatrix}\mathbf{x} + \begin{pmatrix} 0 \\ \cos t \end{pmatrix}.
```

The coefficient matrix depends on $t$ here; that's allowed.

### P23.A3

```math
\mathbf{A}\mathbf{B} = \begin{pmatrix} 1\cdot 3 + 2\cdot 1 & 1\cdot(-1) + 2\cdot 4 \\ 0\cdot 3 + (-1)\cdot 1 & 0\cdot(-1) + (-1)\cdot 4 \end{pmatrix} = \begin{pmatrix} 5 & 7 \\ -1 & -4 \end{pmatrix},
```

```math
\mathbf{B}\mathbf{A} = \begin{pmatrix} 3\cdot 1 + (-1)\cdot 0 & 3\cdot 2 + (-1)(-1) \\ 1\cdot 1 + 4\cdot 0 & 1\cdot 2 + 4\cdot(-1) \end{pmatrix} = \begin{pmatrix} 3 & 7 \\ 1 & -2 \end{pmatrix}.
```

So $\mathbf{A}\mathbf{B} \ne \mathbf{B}\mathbf{A}$.

$\det\mathbf{A} = 1\cdot(-1) - 2\cdot 0 = -1$, and

```math
\mathbf{A}^{-1} = \frac{1}{-1}\begin{pmatrix} -1 & -2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 2 \\ 0 & -1 \end{pmatrix} = \mathbf{A}.
```

$\mathbf{A}$ is its own inverse: $\mathbf{A}^2 = \mathbf{I}$.

### P23.A4

For $\mathbf{x} = e^{2t}\mathbf{v}$, $\mathbf{x}' = 2e^{2t}\mathbf{v}$ and $\mathbf{A}\mathbf{x} = e^{2t}\mathbf{A}\mathbf{v}$. So it's a solution exactly when $\mathbf{A}\mathbf{v} = 2\mathbf{v}$.

- $\mathbf{v} = (1, -1)^T$: $`\mathbf{A}\mathbf{v} = (3 - 1,\, 1 - 3)^T = (2, -2)^T = 2\mathbf{v}`$. **Yes.**
- $\mathbf{v} = (1, 2)^T$: $`\mathbf{A}\mathbf{v} = (3 + 2,\, 1 + 6)^T = (5, 7)^T \ne (2, 4)^T`$. **No.**

---

## B · Core

### P23.B1

**Step 1.** From $x_1' = 3x_1 - 2x_2$: $x_2 = \frac{1}{2}(3x_1 - x_1')$.

**Step 2.** $x_2' = \frac{1}{2}(3x_1' - x_1'')$. Substitute into $x_2' = 2x_1 - 2x_2 = 2x_1 - (3x_1 - x_1')$:

```math
\frac{1}{2}(3x_1' - x_1'') = -x_1 + x_1' \quad\Longrightarrow\quad x_1'' - x_1' - 2x_1 = 0.
```

**Step 3.** $r^2 - r - 2 = (r - 2)(r + 1)$, so $x_1 = c_1e^{2t} + c_2e^{-t}$. Then

```math
x_2 = \frac{1}{2}\big(3c_1e^{2t} + 3c_2e^{-t} - 2c_1e^{2t} + c_2e^{-t}\big) = \frac{1}{2}c_1e^{2t} + 2c_2e^{-t}.
```

In vector form (renaming $c_1 \to 2c_1$ to clear the fraction):

```math
\mathbf{x} = c_1e^{2t}\begin{pmatrix} 2 \\ 1 \end{pmatrix} + c_2e^{-t}\begin{pmatrix} 1 \\ 2 \end{pmatrix}.
```

### P23.B2

**(a)** As in P23.A4, check $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$:
- $(1, 2)^T$: $`\mathbf{A}\mathbf{v} = (-3 + 2,\, 2 - 4)^T = (-1, -2)^T = -1\cdot(1, 2)^T`$ ✓.
- $(1, -1)^T$: $`\mathbf{A}\mathbf{v} = (-3 - 1,\, 2 + 2)^T = (-4, 4)^T = -4\cdot(1, -1)^T`$ ✓.

**(b)**

```math
W = \det\begin{pmatrix} e^{-t} & e^{-4t} \\ 2e^{-t} & -e^{-4t} \end{pmatrix} = -e^{-5t} - 2e^{-5t} = -3e^{-5t} \ne 0.
```

**(c)** $c_1 + c_2 = 3$ and $2c_1 - c_2 = 0$. Adding gives $3c_1 = 3$, so $c_1 = 1$, $c_2 = 2$:

```math
\mathbf{x} = e^{-t}\begin{pmatrix} 1 \\ 2 \end{pmatrix} + 2e^{-4t}\begin{pmatrix} 1 \\ -1 \end{pmatrix}.
```

### P23.B3

Expand along the first row:

```math
\det\mathbf{M} = 1\cdot\det\begin{pmatrix} 1 & -1 \\ 0 & k \end{pmatrix} - 2\cdot\det\begin{pmatrix} 0 & -1 \\ 2 & k \end{pmatrix} + 0 = 1\cdot k - 2\cdot(0 + 2) = k - 4.
```

Singular when $k = 4$. Then $\mathbf{M}\mathbf{v} = \mathbf{0}$ reads

```math
v_1 + 2v_2 = 0, \qquad v_2 - v_3 = 0, \qquad 2v_1 + 4v_3 = 0.
```

The second gives $v_3 = v_2$, the first $v_1 = -2v_2$. The third is then automatic: $-4v_2 + 4v_2 = 0$. With $v_2 = 1$: $\mathbf{v} = (-2, 1, 1)^T$.

### P23.B4

**(a)** Tank A: in $10 + 20 = 30$, out $30$. Tank B: in $30$, out $20 + 10 = 30$. ✓

```math
\begin{aligned}
x_A' &= 10\cdot 4 + 20\cdot\frac{x_B}{200} - 30\cdot\frac{x_A}{100} = 40 - \frac{3}{10}x_A + \frac{1}{10}x_B, \\
x_B' &= 30\cdot\frac{x_A}{100} - 30\cdot\frac{x_B}{200} = \frac{3}{10}x_A - \frac{3}{20}x_B.
\end{aligned}
```

**(b)** $\det\mathbf{A} = \frac{3}{10}\cdot\frac{3}{20} - \frac{1}{10}\cdot\frac{3}{10} = \frac{9}{200} - \frac{6}{200} = \frac{3}{200}$, so

```math
\mathbf{A}^{-1} = \frac{200}{3}\begin{pmatrix} -\frac{3}{20} & -\frac{1}{10} \\[2pt] -\frac{3}{10} & -\frac{3}{10} \end{pmatrix} = \begin{pmatrix} -10 & -\frac{20}{3} \\[2pt] -20 & -20 \end{pmatrix},
```

```math
\mathbf{x} = -\mathbf{A}^{-1}\begin{pmatrix} 40 \\ 0 \end{pmatrix} = \begin{pmatrix} 400 \\ 800 \end{pmatrix}.
```

That's $\frac{400}{100} = \frac{800}{200} = 4$ g/L in both tanks: in the long run, both tanks match the incoming brine.

### P23.B5

Solve for $y'''$: $y''' = 2y + y' - 2y'' + e^t$. With $x_1 = y$, $x_2 = y'$, $x_3 = y''$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 2 & 1 & -2 \end{pmatrix}\mathbf{x} + \begin{pmatrix} 0 \\ 0 \\ e^t \end{pmatrix}, \qquad \mathbf{x}(0) = \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}.
```

---

## C · Exam-style

### P23.C1

**(a)** Newton's law, $mx'' = \text{(total force)}$, for each cart:
- **Cart 1.** The left spring is stretched by $x_1$ and pulls back with force $-3x_1$. The middle spring is stretched by $x_2 - x_1$ and pulls cart 1 toward cart 2 with force $+2(x_2 - x_1)$.
- **Cart 2.** Only the middle spring acts. It pulls cart 2 back toward cart 1 with force $-2(x_2 - x_1)$.

So $x_1'' = -5x_1 + 2x_2$ and $x_2'' = 2x_1 - 2x_2$.

**(b)** With $u_1 = x_1$, $u_2 = x_1'$, $u_3 = x_2$, $u_4 = x_2'$:

```math
\mathbf{u}' = \begin{pmatrix} 0 & 1 & 0 & 0 \\ -5 & 0 & 2 & 0 \\ 0 & 0 & 0 & 1 \\ 2 & 0 & -2 & 0 \end{pmatrix}\mathbf{u}.
```

**(c)** It's enough to check the two second-order equations.

- **$x_1 = \cos t$, $x_2 = 2\cos t$:**
  - $x_1'' = -\cos t$ and $-5\cos t + 4\cos t = -\cos t$ ✓.
  - $x_2'' = -2\cos t$ and $2\cos t - 4\cos t = -2\cos t$ ✓.
  - The carts move **together** (same direction), cart 2 twice as far, at frequency $1$.
- **$`x_1 = 2\cos\sqrt{6}\,t`$, $`x_2 = -\cos\sqrt{6}\,t`$:**
  - $`x_1'' = -12\cos\sqrt{6}\,t`$ and $`-10\cos\sqrt{6}\,t - 2\cos\sqrt{6}\,t = -12\cos\sqrt{6}\,t`$ ✓.
  - $`x_2'' = 6\cos\sqrt{6}\,t`$ and $`4\cos\sqrt{6}\,t + 2\cos\sqrt{6}\,t = 6\cos\sqrt{6}\,t`$ ✓.
  - The carts move in **opposite** directions, at the faster frequency $\sqrt{6}$.

These are the two **normal modes** of the system.

### P23.C2

**Elimination.** From the first equation, $x_2 = \frac{1}{5}(x_1 - x_1')$, so $x_2' = \frac{1}{5}(x_1' - x_1'')$. The second equation becomes

```math
\frac{1}{5}(x_1' - x_1'') = x_1 - \frac{3}{5}(x_1 - x_1') \quad\Longrightarrow\quad x_1'' + 2x_1' + 2x_1 = 0.
```

**Solve.** $r = -1 \pm i$, so $x_1 = e^{-t}(c_1\cos t + c_2\sin t)$.

**Initial conditions.**
- $x_1(0) = 1$ gives $c_1 = 1$.
- From the first equation, $x_1'(0) = x_1(0) - 5x_2(0) = 1 - 5 = -4$. Also $x_1'(0) = -c_1 + c_2$, so $c_2 = -3$.

So $x_1 = e^{-t}(\cos t - 3\sin t)$.

**Recover $x_2$.**

```math
x_1' = e^{-t}\big[-(\cos t - 3\sin t) + (-\sin t - 3\cos t)\big] = e^{-t}(-4\cos t + 2\sin t),
```

```math
x_2 = \frac{1}{5}(x_1 - x_1') = \frac{1}{5}e^{-t}(5\cos t - 5\sin t) = e^{-t}(\cos t - \sin t).
```

Check: $x_2(0) = 1$ ✓.

### P23.C3

**(a)** Each of the two rows is doubled, and each row contributes one factor of $2$: $\det(2\mathbf{A}) = (2a)(2d) - (2b)(2c) = 4\det\mathbf{A}$.

**(b)** The off-diagonal entries are **negated**, not swapped:

```math
\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.
```

**(c)** Counterexample:

```math
\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.
```

**(d)** Counterexample: $\mathbf{A} = \mathbf{B} = \mathbf{I}$. Then $(\mathbf{A} + \mathbf{B})^{-1} = (2\mathbf{I})^{-1} = \frac{1}{2}\mathbf{I}$, but $\mathbf{A}^{-1} + \mathbf{B}^{-1} = 2\mathbf{I}$.

### P23.C4

**(a)** Column 1, $e^{2t}(1, 1)^T$: $`\mathbf{A}(1, 1)^T = (2, 2)^T = 2\,(1, 1)^T`$ ✓. Column 2, $e^{-t}(1, -2)^T$: $`\mathbf{A}(1, -2)^T = (1 - 2,\, 2)^T = (-1, 2)^T = -1\cdot(1, -2)^T`$ ✓.

**(b)** $\det\boldsymbol{\Psi} = -2e^{t} - e^{t} = -3e^{t} \ne 0$.

**(c)**

```math
\boldsymbol{\Psi}(0) = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}, \qquad \boldsymbol{\Psi}(0)^{-1} = \frac{1}{-3}\begin{pmatrix} -2 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} \frac{2}{3} & \frac{1}{3} \\[2pt] \frac{1}{3} & -\frac{1}{3} \end{pmatrix},
```

```math
\mathbf{c} = \boldsymbol{\Psi}(0)^{-1}\begin{pmatrix} 0 \\ 3 \end{pmatrix} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}, \qquad \mathbf{x} = e^{2t}\begin{pmatrix} 1 \\ 1 \end{pmatrix} - e^{-t}\begin{pmatrix} 1 \\ -2 \end{pmatrix}.
```

---

## D · Challenge

### P23.D1

**(a)** The solutions satisfy $p' = ap + br$, $r' = cp + dr$, $q' = aq + bs$, $s' = cq + ds$. By the product rule:

```math
\begin{aligned}
W' &= p's + ps' - q'r - qr' \\
&= (ap + br)s + p(cq + ds) - (aq + bs)r - q(cp + dr) \\
&= aps + brs + cpq + dps - aqr - brs - cpq - dqr \\
&= (a + d)(ps - qr) = (a + d)\,W.
\end{aligned}
```

**(b)** In Example 23.7, $a + d = 1 + 2 = 3$ and $W = -5e^{3t}$. Indeed $W' = -15e^{3t} = 3W$ ✓.

**(c)** $W' = (a + d)W$ is a first-order linear equation, so $`W(t) = W(0)\,e^{(a + d)t}`$. An exponential is never zero, so $W$ is never zero if $W(0) \ne 0$, and always zero if $W(0) = 0$.

### P23.D2

**Elimination.** From the first equation, $x_2 = \frac{1}{b}(x_1' - ax_1)$, so $x_2' = \frac{1}{b}(x_1'' - ax_1')$. Substitute both into $x_2' = cx_1 + dx_2$ and multiply by $b$:

```math
x_1'' - ax_1' = bc\,x_1 + d(x_1' - ax_1) \quad\Longrightarrow\quad x_1'' - (a + d)\,x_1' + (ad - bc)\,x_1 = 0.
```

**Determinant.**

```math
\det\begin{pmatrix} a - r & b \\ c & d - r \end{pmatrix} = (a - r)(d - r) - bc = r^2 - (a + d)\,r + (ad - bc).
```

The two agree.

### P23.D3

**Second order.** The companion matrix is $`\mathbf{A} = \begin{pmatrix} 0 & 1 \\ -c & -b \end{pmatrix}`$:

```math
\det\begin{pmatrix} -\lambda & 1 \\ -c & -b - \lambda \end{pmatrix} = (-\lambda)(-b - \lambda) - (1)(-c) = \lambda^2 + b\lambda + c.
```

**Third order.** The companion matrix is $`\mathbf{A} = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -d & -c & -b \end{pmatrix}`$. Expand along the first row:

```math
\begin{aligned}
\det(\mathbf{A} - \lambda\mathbf{I}) &= \det\begin{pmatrix} -\lambda & 1 & 0 \\ 0 & -\lambda & 1 \\ -d & -c & -b - \lambda \end{pmatrix} \\
&= -\lambda\big[\lambda(b + \lambda) + c\big] - 1\cdot\big[0 + d\big] + 0 \\
&= -(\lambda^3 + b\lambda^2 + c\lambda + d).
\end{aligned}
```

So the eigenvalues of a companion matrix are the roots of the characteristic equation from Chapter 09.

---

[Back to the problems](../../practice/5-systems/23-systems.md) · [Back to Chapter 23](../../notes/5-systems/23-systems.md)
