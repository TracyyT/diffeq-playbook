# Solutions 14 · Spring–Mass Systems

> Problems: [practice/2-second-order/14-spring-mass.md](../../practice/2-second-order/14-spring-mass.md) · Notes: [Chapter 14](../../notes/2-second-order/14-spring-mass.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch14_spring_mass.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $m = \frac{3}{16}$ slug, $k = 18$ lb/ft |
| A2 | $k = 120$ N/m, $\omega_0 = 2\sqrt{10} \approx 6.32$ rad/s |
| A3 | (a) $5\cos(2t - 0.927)$ (b) $5\cos(2t - 4.069)$ |
| A4 | (a) critical (b) underdamped (c) overdamped |
| B1 | $u = -(1 + 4t)e^{-4t}$; critical; never passes equilibrium |
| B2 | $u = 0.5\cos(4t - 5.356)$; period $\frac{\pi}{2}$ s |
| B3 | $u = 2e^{-t}\sin 3t$; quasi-period $\frac{2\pi}{3}$; $t > \ln 20 \approx 3.0$ |
| B4 | $c = 6$ N·s/m |
| B5 | $U = \cos t + 2\sin t = \sqrt5\cos(t - 1.107)$ |
| C1 | $u = e^{-t}(4\cos t + 2\sin t) - 4\cos t + 2\sin t$; steady state $2\sqrt5\cos(t - 2.678)$ |
| C2 | $u = \cos 3t - \cos 4t = 2\sin\frac{t}{2}\sin\frac{7t}{2}$; $\lvert u\rvert = 2$ at $t = \pi, 3\pi, 5\pi, \ldots$ |
| C3 | $\delta = \frac{4\pi}{3}$: $u = 2\cos\left(t - \frac{4\pi}{3}\right)$ |
| C4 | $`A = \begin{pmatrix} 0 & 1 \\ -2 & -\frac32 \end{pmatrix}`$, $`\mathbf{f} = \begin{pmatrix} 0 \\ \frac12\cos t \end{pmatrix}`$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P14.A1

"Weighing 6 lb" is the weight $w$. With $g = 32$ and $L = 4$ in $= \frac{1}{3}$ ft:

```math
m = \frac{6}{32} = \frac{3}{16}\ \text{slug}, \qquad k = \frac{6}{1/3} = 18\ \text{lb/ft}.
```

### P14.A2

$L = 0.245$ m, and the weight is $mg = 3 \times 9.8 = 29.4$ N:

```math
k = \frac{29.4}{0.245} = 120\ \text{N/m}, \qquad \omega_0 = \sqrt{\frac{120}{3}} = \sqrt{40} = 2\sqrt{10} \approx 6.32\ \text{rad/s}.
```

### P14.A3

**(a)** $R = \sqrt{9 + 16} = 5$. $(A, B) = (3, 4)$ is in quadrant I, so $\delta = \arctan\frac{4}{3} \approx 0.927$:

```math
3\cos 2t + 4\sin 2t = 5\cos(2t - 0.927).
```

**(b)** $R = 5$ again, but $(A, B) = (-3, -4)$ is in quadrant III, so $\delta = \pi + \arctan\frac{4}{3} \approx 4.069$:

```math
-3\cos 2t - 4\sin 2t = 5\cos(2t - 4.069).
```

(The two answers differ by $\pi$ in $\delta$, as they should: (b) is the negative of (a).)

### P14.A4

Compare $c^2$ with $4mk$:

- **(a)** $c^2 = 64$, $4mk = 64$: **critically damped**.
- **(b)** $c^2 = 9$, $4mk = 20$: $9 < 20$, **underdamped**.
- **(c)** $c^2 = 25$, $4mk = 16$: $25 > 16$, **overdamped**.

---

## B · Core

### P14.B1

**Constants.** $m = \frac{8}{32} = \frac{1}{4}$ slug, $k = \frac{8}{2} = 4$ lb/ft, $c = \frac{2}{1} = 2$ lb·s/ft.

**Initial conditions.** Pushed **up** 1 ft: $u(0) = -1$. Released: $u'(0) = 0$.

**Equation.** $\frac14u'' + 2u' + 4u = 0$, or $u'' + 8u' + 16u = 0$. Here $c^2 = 4 = 4mk = 4\cdot\frac14\cdot 4$: **critically damped**, with the double root $r = -4$.

**Solve.** $u = (c_1 + c_2t)e^{-4t}$, with $c_1 = -1$ and $c_2 - 4c_1 = 0$, so $c_2 = -4$:

```math
u = -(1 + 4t)\,e^{-4t}.
```

**Does it pass equilibrium?** For $t > 0$, $1 + 4t > 0$ and $e^{-4t} > 0$, so $u < 0$ always. The object rises back toward equilibrium from above and never crosses it.

### P14.B2

**Constants.** $\omega_0 = \sqrt{8/0.5} = 4$ rad/s.

**Initial conditions.** Below equilibrium: $u(0) = 0.3$ m. Moving **up**: $u'(0) = -1.6$ m/s.

**Solve.** $u = A\cos 4t + B\sin 4t$ with $A = 0.3$ and $4B = -1.6$, so $B = -0.4$.

**Amplitude–phase.** $R = \sqrt{0.09 + 0.16} = 0.5$ m. $(A, B) = (0.3, -0.4)$ is in quadrant IV; $\arctan\frac{-0.4}{0.3} = -\arctan\frac43 \approx -0.927$. For $0 \le \delta < 2\pi$, add $2\pi$:

```math
\delta \approx 2\pi - 0.927 = 5.356, \qquad u = 0.5\cos(4t - 5.356).
```

(Equivalently $0.5\cos(4t + 0.927)$.) **Check:** $0.5\cos(-5.356) = 0.5\cos(0.927) = 0.5 \times 0.6 = 0.3$ ✓.

**Period** $\frac{2\pi}{4} = \frac{\pi}{2} \approx 1.57$ s.

### P14.B3

$r^2 + 2r + 10 = 0$ gives $r = -1 \pm 3i$, so $u = e^{-t}(c_1\cos 3t + c_2\sin 3t)$. Then $u(0) = c_1 = 0$, and $u'(0) = -c_1 + 3c_2 = 6$ gives $c_2 = 2$:

```math
u = 2e^{-t}\sin 3t.
```

**Quasi-period** $\frac{2\pi}{3} \approx 2.09$.

**Small after.** $\lvert u\rvert \le 2e^{-t}$, and $2e^{-t} < 0.1$ when $e^{t} > 20$, that is, $t > \ln 20 \approx 3.0$.

### P14.B4

```math
c_{\text{crit}} = 2\sqrt{mk} = 2\sqrt{0.5 \times 18} = 2\sqrt9 = 6\ \text{N·s/m}.
```

### P14.B5

The roots of $r^2 + 4r + 3$ are $-1$ and $-3$, so $i$ is not a root. Try $U = A\cos t + B\sin t$:

```math
\begin{aligned}
\cos t:&\quad -A + 4B + 3A = 2A + 4B, \\
\sin t:&\quad -B - 4A + 3B = 2B - 4A.
\end{aligned}
```

Match with $10\cos t$: $2A + 4B = 10$ and $2B - 4A = 0$. The second gives $B = 2A$; then $10A = 10$, so $A = 1$, $B = 2$.

```math
U = \cos t + 2\sin t = \sqrt5\cos(t - \delta), \qquad \delta = \arctan 2 \approx 1.107.
```

The transient $c_1e^{-t} + c_2e^{-3t}$ dies out, leaving $U$.

---

## C · Exam-style

### P14.C1

**Homogeneous.** $r^2 + 2r + 2 = 0$ gives $r = -1 \pm i$: $u_c = e^{-t}(c_1\cos t + c_2\sin t)$.

**Particular.** $i$ is not a root. With $U = A\cos t + B\sin t$:

```math
U'' + 2U' + 2U = (A + 2B)\cos t + (B - 2A)\sin t = 10\sin t.
```

So $A + 2B = 0$ and $B - 2A = 10$. Then $A = -2B$, $5B = 10$: $B = 2$, $A = -4$.

**IVP.** $u = e^{-t}(c_1\cos t + c_2\sin t) - 4\cos t + 2\sin t$.
- $u(0) = c_1 - 4 = 0$, so $c_1 = 4$.
- $u'(0) = (-c_1 + c_2) + 2 = 0$, so $c_2 = 2$.

```math
u = \underbrace{e^{-t}(4\cos t + 2\sin t)}_{\text{transient}} + \underbrace{(-4\cos t + 2\sin t)}_{\text{steady state}}.
```

**Steady state.** $R = \sqrt{16 + 4} = 2\sqrt5$. $(A, B) = (-4, 2)$ is in quadrant II:

```math
\delta = \pi + \arctan\left(-\tfrac{1}{2}\right) = \pi - \arctan\tfrac12 \approx 2.678, \qquad U = 2\sqrt5\cos(t - 2.678).
```

### P14.C2

**Particular.** The natural frequency is $4$ and the forcing frequency is $3$, so no resonance. $U = A\cos 3t$ gives $(16 - 9)A = 7$, so $A = 1$.

**IVP.** $u = c_1\cos 4t + c_2\sin 4t + \cos 3t$; $u(0) = c_1 + 1 = 0$ and $u'(0) = 4c_2 = 0$:

```math
u = \cos 3t - \cos 4t = 2\sin\frac{t}{2}\,\sin\frac{7t}{2}.
```

**Largest distance.** $\lvert u\rvert \le 2$ always. At $t = \pi$: $u = \cos 3\pi - \cos 4\pi = -1 - 1 = -2$. Similarly $u = -2$ at $t = 3\pi, 5\pi, \ldots$: every $2\pi$ seconds, the mass reaches 2 units **above** equilibrium.

It never reaches $+2$: that would need $\cos 3t = 1$ and $\cos 4t = -1$ at the same time, so $3t = 2\pi n$ and $4t = \pi(2m + 1)$, which gives $8n = 3(2m + 1)$, an even number equal to an odd one.

### P14.C3

**Check at $t = 0$.** $u(0) = -1$, but $2\cos\left(-\frac{\pi}{3}\right) = 1$. Wrong sign.

**The mistake.** $(A, B) = (-1, -\sqrt3)$ is in **quadrant III**, but $\arctan$ returned the quadrant I angle $\frac{\pi}{3}$. Since $A < 0$, add $\pi$:

```math
\delta = \pi + \frac{\pi}{3} = \frac{4\pi}{3}, \qquad u = 2\cos\left(t - \frac{4\pi}{3}\right).
```

**Check:** $2\cos\left(-\frac{4\pi}{3}\right) = 2\cdot\left(-\frac12\right) = -1$ ✓. The student's answer is exactly $-u$.

### P14.C4

With $x_1 = u$ and $x_2 = u'$: $x_1' = x_2$, and dividing the equation by 2, $x_2' = u'' = -2x_1 - \frac{3}{2}x_2 + \frac{1}{2}\cos t$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 \\ -2 & -\frac{3}{2} \end{pmatrix}\mathbf{x} + \begin{pmatrix} 0 \\ \frac{1}{2}\cos t \end{pmatrix}.
```

**Eigenvalues.**

```math
\det\begin{pmatrix} -\lambda & 1 \\ -2 & -\frac32 - \lambda \end{pmatrix} = \lambda\left(\lambda + \tfrac32\right) + 2 = \lambda^2 + \tfrac{3}{2}\lambda + 2 = \tfrac{1}{2}\left(2\lambda^2 + 3\lambda + 4\right).
```

This is zero exactly when $2\lambda^2 + 3\lambda + 4 = 0$, so the eigenvalues are the characteristic roots.

---

## D · Challenge

### P14.D1

$\mu = \frac{\sqrt{4mk - c^2}}{2m}$, so $\mu^2 = \frac{4mk - c^2}{4m^2} = \frac{k}{m} - \frac{c^2}{4m^2}$. Then

```math
\omega_0^2 - \mu^2 = \frac{k}{m} - \left(\frac{k}{m} - \frac{c^2}{4m^2}\right) = \frac{c^2}{4m^2} > 0.
```

So $\mu < \omega_0$, and the quasi-period $\frac{2\pi}{\mu}$ is longer than the undamped period $\frac{2\pi}{\omega_0}$.

### P14.D2

**(a)** Try $U = A\cos\omega t + B\sin\omega t$ and write $K = k - m\omega^2$. Substituting and matching:

```math
KA + c\omega B = F_0, \qquad KB - c\omega A = 0.
```

The second gives $B = \frac{c\omega}{K}A$ (if $K \ne 0$); substituting, $A = \frac{F_0K}{D}$ and $B = \frac{F_0c\omega}{D}$ with $D = K^2 + c^2\omega^2$. (If $K = 0$, directly $A = 0$, $B = \frac{F_0}{c\omega}$, which agrees.) The amplitude is

```math
\sqrt{A^2 + B^2} = \frac{F_0\sqrt{K^2 + c^2\omega^2}}{D} = \frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}.
```

**(b)** The amplitude is largest where $D$ is smallest. With $x = \omega^2$, $D = (k - mx)^2 + c^2x$ and

```math
\frac{dD}{dx} = -2m(k - mx) + c^2 = 0 \;\Rightarrow\; x = \frac{k}{m} - \frac{c^2}{2m^2}.
```

This is positive exactly when $c^2 < 2mk$ (otherwise the amplitude just decreases as $\omega$ grows). As $c \to 0$, the best frequency tends to $\omega_0 = \sqrt{k/m}$ and the peak amplitude $\frac{F_0}{\sqrt{D}}$ grows without bound: in the limit, resonance.

### P14.D3

Differentiate, using the chain rule:

```math
E' = mu'u'' + kuu' = u'\,(mu'' + ku) = u'\,(-cu') = -cu'^2.
```

- **$c = 0$:** $E' = 0$, so energy is conserved; the mass oscillates forever with constant amplitude.
- **$c > 0$:** $E' \le 0$, and $E' < 0$ whenever the mass is moving. Energy is lost to friction, which is why the motion dies out.

---

[Back to the problems](../../practice/2-second-order/14-spring-mass.md) · [Back to Chapter 14](../../notes/2-second-order/14-spring-mass.md)
