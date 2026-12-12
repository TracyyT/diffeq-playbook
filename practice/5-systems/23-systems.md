# Practice 23 · Systems of ODEs and a Matrix Review

> Notes: [Chapter 23](../../notes/5-systems/23-systems.md) · Solutions: [solutions/5-systems/23-systems.md](../../solutions/5-systems/23-systems.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

---

## A · Warm-up

**P23.A1.** Write the system in the form $\mathbf{x}' = \mathbf{A}\mathbf{x} + \mathbf{g}(t)$. Is it homogeneous?

```math
x_1' = 2x_1 - x_2 + t, \qquad x_2' = x_1 + 3x_2.
```

**P23.A2.** Write each equation as a first-order system.

(a) $y'' - 5y' + 6y = 0$ (b) $y'' + ty' - y = \cos t$

**P23.A3.** Let

```math
\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 0 & -1 \end{pmatrix}, \qquad \mathbf{B} = \begin{pmatrix} 3 & -1 \\ 1 & 4 \end{pmatrix}.
```

Compute $\mathbf{A}\mathbf{B}$, $\mathbf{B}\mathbf{A}$, $\det\mathbf{A}$ and $\mathbf{A}^{-1}$. What do you notice about $\mathbf{A}^{-1}$?

**P23.A4.** Is $\mathbf{x} = e^{2t}(1, -1)^T$ a solution of the system below? Is $e^{2t}(1, 2)^T$?

```math
\mathbf{x}' = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}\mathbf{x}
```

## B · Core

**P23.B1.** Use elimination to find the general solution of

```math
x_1' = 3x_1 - 2x_2, \qquad x_2' = 2x_1 - 2x_2.
```

**P23.B2.** For

```math
\mathbf{x}' = \begin{pmatrix} -3 & 1 \\ 2 & -2 \end{pmatrix}\mathbf{x}, \qquad \mathbf{x}^{(1)} = e^{-t}\begin{pmatrix} 1 \\ 2 \end{pmatrix}, \qquad \mathbf{x}^{(2)} = e^{-4t}\begin{pmatrix} 1 \\ -1 \end{pmatrix}:
```

(a) check that both are solutions; (b) compute their Wronskian; (c) solve the IVP with $\mathbf{x}(0) = (3, 0)^T$.

**P23.B3.** Compute the determinant of the matrix below as a function of $k$. For which $k$ is it singular? For that $k$, find a nonzero $\mathbf{v}$ with $\mathbf{M}\mathbf{v} = \mathbf{0}$.

```math
\mathbf{M} = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & -1 \\ 2 & 0 & k \end{pmatrix}
```

**P23.B4.** Tank A holds 100 L and tank B holds 200 L. Brine with 4 g/L of salt flows into tank A at 10 L/min. Water is pumped from A to B at 30 L/min and from B back to A at 20 L/min, and leaves B at 10 L/min.

(a) Check that both volumes stay constant, and set up the system for the salt amounts $x_A$, $x_B$.

(b) Find the equilibrium using $\mathbf{A}^{-1}$, and interpret it.

**P23.B5.** Write the IVP as a first-order system with an initial vector:

```math
y''' + 2y'' - y' - 2y = e^t, \qquad y(0) = 1, \quad y'(0) = 0, \quad y''(0) = -1.
```

## C · Exam-style

**P23.C1.** Two carts of mass $1$ are connected in a line: a wall, a spring with $k_1 = 3$, cart 1, a spring with $k_2 = 2$, cart 2. Let $x_1$, $x_2$ be the displacements from equilibrium (no friction).

(a) Explain why $x_1'' = -3x_1 + 2(x_2 - x_1)$ and $x_2'' = -2(x_2 - x_1)$.

(b) Write the motion as a first-order system $\mathbf{u}' = \mathbf{A}\mathbf{u}$ with $\mathbf{u} = (x_1, x_1', x_2, x_2')^T$.

(c) Check that $x_1 = \cos t$, $x_2 = 2\cos t$ is a solution, and that $`x_1 = 2\cos\sqrt{6}\,t`$, $`x_2 = -\cos\sqrt{6}\,t`$ is another. Describe each motion in words.

**P23.C2.** Solve the IVP by elimination:

```math
x_1' = x_1 - 5x_2, \qquad x_2' = x_1 - 3x_2, \qquad x_1(0) = 1, \quad x_2(0) = 1.
```

**P23.C3.** Each statement about $2\times 2$ matrices is false. Give the correct version or a counterexample.

(a) $\det(2\mathbf{A}) = 2\det\mathbf{A}$.

(b) The inverse of $`\begin{pmatrix} a & b \\ c & d \end{pmatrix}`$ is $`\frac{1}{ad - bc}\begin{pmatrix} d & c \\ b & a \end{pmatrix}`$.

(c) If $\mathbf{A}\mathbf{B} = \mathbf{0}$, then $\mathbf{A} = \mathbf{0}$ or $\mathbf{B} = \mathbf{0}$.

(d) $(\mathbf{A} + \mathbf{B})^{-1} = \mathbf{A}^{-1} + \mathbf{B}^{-1}$.

**P23.C4.** The columns of

```math
\boldsymbol{\Psi}(t) = \begin{pmatrix} e^{2t} & e^{-t} \\ e^{2t} & -2e^{-t} \end{pmatrix}
```

are solutions of $\mathbf{x}' = \mathbf{A}\mathbf{x}$ with $`\mathbf{A} = \begin{pmatrix} 1 & 1 \\ 2 & 0 \end{pmatrix}`$.

(a) Check this for both columns.

(b) Show that $\boldsymbol{\Psi}$ is a fundamental matrix.

(c) Solve the IVP with $\mathbf{x}(0) = (0, 3)^T$ by computing $\boldsymbol{\Psi}(0)^{-1}$.

## D · Challenge

**P23.D1.** Let $\mathbf{x}^{(1)} = (p, r)^T$ and $\mathbf{x}^{(2)} = (q, s)^T$ be two solutions of $\mathbf{x}' = \mathbf{A}\mathbf{x}$, with $`\mathbf{A} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}`$ constant, and $W = ps - qr$.

(a) Show that $`W' = (a + d)\,W`$. (This is Abel's theorem for systems; $a + d$ is the **trace** of $\mathbf{A}$.)

(b) Check it on Example 23.7.

(c) Conclude that $W$ is either never zero or always zero.

**P23.D2.** For the general system $x_1' = ax_1 + bx_2$, $x_2' = cx_1 + dx_2$ with $b \ne 0$, show that elimination gives

```math
x_1'' - (a + d)\,x_1' + (ad - bc)\,x_1 = 0,
```

and that $`r^2 - (a + d)\,r + (ad - bc) = \det(\mathbf{A} - r\mathbf{I})`$.

**P23.D3.** Show that the companion matrix of $y'' + by' + cy = 0$ satisfies $\det(\mathbf{A} - \lambda\mathbf{I}) = \lambda^2 + b\lambda + c$, and that the companion matrix of $y''' + by'' + cy' + dy = 0$ satisfies $\det(\mathbf{A} - \lambda\mathbf{I}) = -(\lambda^3 + b\lambda^2 + c\lambda + d)$.

---

[Back to Chapter 23](../../notes/5-systems/23-systems.md) · [Solutions](../../solutions/5-systems/23-systems.md)
