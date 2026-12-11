# 14 · Spring–Mass Systems

> **Part 2 · Second-Order Linear Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 09](09-constant-coefficients.md) (the three root cases) and [Chapter 12](12-undetermined-coefficients.md) (particular solutions, resonance). Newton's second law, $F = ma$.
>
> **After this chapter you can:**
> - set up $mu'' + cu' + ku = F(t)$ from a word problem, in US or SI units;
> - classify the motion as undamped, underdamped, critically damped or overdamped, and find the critical damping;
> - write an oscillation in amplitude–phase form $R\cos(\omega t - \delta)$, with $\delta$ in the correct quadrant;
> - describe forced motion: transient and steady state, resonance and beats;
> - rewrite the equation as a first-order system.

---

## The idea in one paragraph

A mass hangs on a spring. Measure its position $u(t)$ from the **equilibrium** position, where the spring's pull balances gravity, with **down** as positive. Three forces act on the moving mass: the spring pulls back with force $-ku$ (Hooke's law), friction or a dashpot resists the motion with force $-cu'$, and there may be an external force $F(t)$. Newton's law $mu'' = \text{(total force)}$ gives

```math
mu'' + cu' + ku = F(t).
```

This is exactly the constant-coefficient equation of Chapters 09 and 12, now with physical meaning: $m$, $c$ and $k$ are positive, the characteristic roots say whether the mass oscillates, and the right side says how it's pushed.

## When to use this chapter

- Word problems about springs, masses, dashpots, shock absorbers, or anything vibrating.
- Any $ay'' + by' + cy = g$ where you want to describe the motion: amplitude, period, decay, long-term behavior.
- **Not here:** systems of several masses (Part 5), or spring forces that aren't linear.

---

## 14.1 Setting up the equation

**Why gravity disappears.** At equilibrium the spring is stretched by a length $L$, and the spring force balances the weight:

```math
kL = mg.
```

Measuring $u$ from **this** position, gravity and the extra spring force $kL$ cancel, and only $-ku$ is left. That's also how you find $k$ from data: $k = \frac{mg}{L} = \frac{\text{weight}}{\text{stretch}}$.

> [!IMPORTANT]
> **The model.** $u(t)$ = displacement from equilibrium, **positive downward**.
> ```math
> mu'' + cu' + ku = F(t), \qquad u(0) = u_0, \qquad u'(0) = v_0.
> ```
> - $m$: mass. **Weight is not mass:** $m = \frac{w}{g}$.
> - $k$: spring constant, from $k = \frac{w}{L}$ (weight over stretch).
> - $c$: damping constant, from "a resisting force of $f$ at speed $v$": $c = \frac{f}{v}$.
> - $u_0 > 0$ means **below** equilibrium; $v_0 > 0$ means moving **down**.

**Units.**

| System | Mass | Force | Length | $g$ |
|---|---|---|---|---|
| US | slug | lb | ft | $32\ \text{ft/s}^2$ |
| SI | kg | N | m | $9.8\ \text{m/s}^2$ |

Convert inches to feet ($6$ in $= \frac12$ ft) and centimeters to meters **before** computing $k$.

### Example 14.1: US units, no damping

A mass weighing 4 lb stretches a spring 6 in. The mass is pulled down 3 in below equilibrium and released. Ignore damping. Find $u(t)$, the amplitude and the period.

**Constants.**

```math
m = \frac{w}{g} = \frac{4}{32} = \frac{1}{8}\ \text{slug}, \qquad k = \frac{w}{L} = \frac{4}{1/2} = 8\ \text{lb/ft}.
```

**Initial conditions.** "Pulled down 3 in": $u(0) = \frac{3}{12} = \frac{1}{4}$ ft. "Released": $u'(0) = 0$.

**Equation.** $\frac{1}{8}u'' + 8u = 0$, or $u'' + 64u = 0$. The roots are $\pm 8i$, so

```math
u = c_1\cos 8t + c_2\sin 8t.
```

$u(0) = c_1 = \frac{1}{4}$ and $u'(0) = 8c_2 = 0$:

```math
u = \frac{1}{4}\cos 8t.
```

**Amplitude** $\frac{1}{4}$ ft; **natural frequency** $\omega_0 = \sqrt{k/m} = 8$ rad/s; **period** $\frac{2\pi}{8} = \frac{\pi}{4} \approx 0.785$ s.

## 14.2 Amplitude–phase form

Undamped motion $u = A\cos\omega_0t + B\sin\omega_0t$ is a single cosine wave, shifted:

> [!IMPORTANT]
> ```math
> A\cos\omega t + B\sin\omega t = R\cos(\omega t - \delta), \qquad R = \sqrt{A^2 + B^2},
> ```
> where $\delta$ is the angle of the point $(A, B)$:
> ```math
> \cos\delta = \frac{A}{R}, \qquad \sin\delta = \frac{B}{R}.
> ```

**Why.** Expand: $R\cos(\omega t - \delta) = R\cos\delta\cos\omega t + R\sin\delta\sin\omega t$. Match with $A$ and $B$.

> [!WARNING]
> **The quadrant correction.** $\tan\delta = \frac{B}{A}$, but $\arctan\frac{B}{A}$ only returns angles in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, which is quadrants I and IV. Look at the **signs** of $A$ and $B$:
> - $A > 0$: $\delta = \arctan\frac{B}{A}$ (add $2\pi$ if you want $\delta \ge 0$).
> - $A < 0$: $\delta = \pi + \arctan\frac{B}{A}$.
> - $A = 0$: $\delta = \frac{\pi}{2}$ if $B > 0$, $\delta = \frac{3\pi}{2}$ if $B < 0$.

### Example 14.2: SI units, a phase in quadrant II

A $0.5$ kg mass stretches a spring $9.8$ cm. It starts $10$ cm **above** equilibrium, moving **down** at $1$ m/s. Ignore damping. Write $u(t)$ in amplitude–phase form.

**Constants.** $k = \frac{mg}{L} = \frac{0.5 \times 9.8}{0.098} = 50$ N/m, and $\omega_0 = \sqrt{50/0.5} = 10$ rad/s.

**Initial conditions.** Above equilibrium is negative: $u(0) = -0.1$ m. Moving down is positive: $u'(0) = 1$ m/s.

**Solution.** $u = A\cos 10t + B\sin 10t$ with $A = u(0) = -0.1$ and $10B = u'(0) = 1$, so $B = 0.1$.

**Amplitude.** $R = \sqrt{0.01 + 0.01} = 0.1\sqrt2 \approx 0.141$ m.

**Phase.** $(A, B) = (-0.1, 0.1)$ is in **quadrant II**. Here $\arctan\frac{B}{A} = \arctan(-1) = -\frac{\pi}{4}$, so

```math
\delta = \pi + \left(-\frac{\pi}{4}\right) = \frac{3\pi}{4}, \qquad u = 0.1\sqrt2\,\cos\!\left(10t - \frac{3\pi}{4}\right).
```

![The plane of coefficients, A across and B up. A solid arrow from the origin points into quadrant II to (A, B) = (−1, 1) (the example scaled by 10), with a solid arc from the positive A axis marking the correct angle δ = 3π/4. A dashed arrow points the opposite way into quadrant IV, with a dashed arc marking arctan(B/A) = −π/4, labeled "points the wrong way".](../../assets/figures/ch14-phase-angle.svg)

Using $\delta = -\frac{\pi}{4}$ would give $0.1\sqrt2\cos\left(10t + \frac{\pi}{4}\right)$, which starts at $+0.1$: the mass on the wrong side of equilibrium. **Check $u(0)$** after converting: $0.1\sqrt2\cos\left(-\frac{3\pi}{4}\right) = 0.1\sqrt2\cdot\left(-\frac{\sqrt2}{2}\right) = -0.1$ ✓.

## 14.3 Damping

With damping and no forcing, $mu'' + cu' + ku = 0$ has characteristic equation $mr^2 + cr + k = 0$ and roots

```math
r = \frac{-c \pm\sqrt{c^2 - 4mk}}{2m}.
```

> [!IMPORTANT]
> | Discriminant | Name | Motion |
> |---|---|---|
> | $c^2 < 4mk$ | **underdamped** | decaying oscillation $e^{-ct/(2m)}R\cos(\mu t - \delta)$ |
> | $c^2 = 4mk$ | **critically damped** | $(c_1 + c_2t)e^{-ct/(2m)}$, no oscillation |
> | $c^2 > 4mk$ | **overdamped** | $c_1e^{r_1t} + c_2e^{r_2t}$ with $r_1$, $r_2 < 0$, no oscillation |
>
> The **critical damping** is $c_{\text{crit}} = 2\sqrt{mk}$.

Since $m$, $c$, $k > 0$, every root has negative real part, so **every unforced damped motion dies out**.

**Underdamped terms.** The roots are $-\frac{c}{2m} \pm i\mu$ with **quasi-frequency** $\mu = \frac{\sqrt{4mk - c^2}}{2m}$. The **quasi-period** is $\frac{2\pi}{\mu}$. Damping makes $\mu < \omega_0$: the oscillation is slower than without friction (P14.D1).

**No oscillation in the other two cases.** A critically damped or overdamped mass crosses equilibrium **at most once**. Critical damping is the dividing line: any less friction and the mass oscillates.

### Example 14.3: one spring, three dampers

A $1$ kg mass on a spring with $k = 25$ N/m starts at $u(0) = 1$, $u'(0) = 0$. Find $c_{\text{crit}}$ and solve for $c = 6$, $10$ and $26$.

**Critical damping.** $c_{\text{crit}} = 2\sqrt{1 \cdot 25} = 10$.

**$c = 6$ (underdamped).** $r^2 + 6r + 25 = 0$ gives $r = -3 \pm 4i$. With $u = e^{-3t}(c_1\cos 4t + c_2\sin 4t)$: $c_1 = 1$ and $-3c_1 + 4c_2 = 0$, so $c_2 = \frac{3}{4}$.

```math
u = e^{-3t}\left(\cos 4t + \tfrac{3}{4}\sin 4t\right) = \tfrac{5}{4}\,e^{-3t}\cos(4t - \delta), \qquad \delta = \arctan\tfrac{3}{4} \approx 0.644.
```

($R = \sqrt{1 + \frac{9}{16}} = \frac{5}{4}$, and $(1, \frac34)$ is in quadrant I.) Quasi-period $\frac{2\pi}{4} = \frac{\pi}{2}$ s.

**$c = 10$ (critical).** $(r + 5)^2 = 0$. With $u = (c_1 + c_2t)e^{-5t}$: $c_1 = 1$, $c_2 - 5c_1 = 0$:

```math
u = (1 + 5t)\,e^{-5t}.
```

**$c = 26$ (overdamped).** $r^2 + 26r + 25 = (r + 1)(r + 25)$. With $u = c_1e^{-t} + c_2e^{-25t}$: $c_1 + c_2 = 1$ and $-c_1 - 25c_2 = 0$, so $c_1 = \frac{25}{24}$ and $c_2 = -\frac{1}{24}$:

```math
u = \frac{25e^{-t} - e^{-25t}}{24}.
```

The overdamped mass returns **slowest**: its $e^{-t}$ term decays more slowly than $e^{-5t}$. Too much friction gets in the way. (Compare the figure in [Chapter 09](09-constant-coefficients.md#95-what-the-roots-tell-you), which shows the same three shapes.)

## 14.4 Forced vibrations

### Example 14.4: transient and steady state

A system with $m = 1$, $c = 2$, $k = 5$ is driven by $F(t) = 10\cos t$. Find the steady-state motion.

**Homogeneous part.** $r^2 + 2r + 5 = 0$ gives $r = -1 \pm 2i$, so $u_c = e^{-t}(c_1\cos 2t + c_2\sin 2t)$, which dies out. It's called the **transient**.

**Particular part.** Try $U = A\cos t + B\sin t$ ($i$ is not a root):

```math
U'' + 2U' + 5U = (4A + 2B)\cos t + (4B - 2A)\sin t = 10\cos t.
```

So $4A + 2B = 10$ and $4B - 2A = 0$. From the second, $A = 2B$; then $10B = 10$, so $B = 1$ and $A = 2$.

```math
U = 2\cos t + \sin t = \sqrt5\cos(t - \delta), \qquad \delta = \arctan\tfrac{1}{2} \approx 0.464.
```

This is the **steady state**: after the transient dies out, the mass oscillates at the **forcing** frequency $1$, with amplitude $\sqrt5$, lagging behind the force by the phase $\delta$, no matter how it started.

> [!NOTE]
> **With damping**, $u = (\text{transient}) + (\text{steady state})$: the transient decays and the steady state is a bounded oscillation at the forcing frequency. **Without damping**, nothing decays, and forcing at the natural frequency $\omega_0$ causes **resonance**: $u$ grows like $t$ (Example 12.7, P14.D2).

### Example 14.5: beats

Solve $u'' + 25u = 9\cos 4t$, $u(0) = 0$, $u'(0) = 0$.

The natural frequency is $\omega_0 = 5$ and the forcing frequency is $4$: close, but not equal.

**Particular.** $U = A\cos 4t$ gives $(25 - 16)A = 9$, so $A = 1$.

**IVP.** $u = c_1\cos 5t + c_2\sin 5t + \cos 4t$. Then $u(0) = c_1 + 1 = 0$ and $u'(0) = 5c_2 = 0$:

```math
u = \cos 4t - \cos 5t.
```

**Rewrite as a product.** With $\cos a - \cos b = 2\sin\frac{a + b}{2}\sin\frac{b - a}{2}$:

```math
u = 2\sin\frac{t}{2}\,\sin\frac{9t}{2}.
```

A fast oscillation $\sin\frac{9t}{2}$ inside a slowly varying amplitude $2\sin\frac{t}{2}$. The amplitude swells and fades with period $2\pi$: these are **beats**.

![The solution u = cos 4t − cos 5t of Example 14.5 for 0 ≤ t ≤ 4π (solid), between the dashed envelope curves ±2 sin(t/2). The fast oscillation grows to amplitude 2 near t = π and 3π and shrinks to zero at t = 0, 2π and 4π.](../../assets/figures/ch14-beats.svg)

## 14.5 As a first-order system

Set $x_1 = u$ (position) and $x_2 = u'$ (velocity). Then $x_1' = x_2$, and the equation $mu'' = -ku - cu' + F$ gives $x_2'$:

```math
\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}' = \begin{pmatrix} 0 & 1 \\ -\dfrac{k}{m} & -\dfrac{c}{m} \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix} + \begin{pmatrix} 0 \\ \dfrac{F(t)}{m} \end{pmatrix}.
```

### Example 14.6: the system for Example 14.3

For $m = 1$, $c = 6$, $k = 25$:

```math
\mathbf{x}' = \begin{pmatrix} 0 & 1 \\ -25 & -6 \end{pmatrix}\mathbf{x}, \qquad \mathbf{x}(0) = \begin{pmatrix} 1 \\ 0 \end{pmatrix}.
```

The eigenvalues of this matrix solve $`\det\begin{pmatrix} -\lambda & 1 \\ -25 & -6 - \lambda \end{pmatrix} = \lambda^2 + 6\lambda + 25 = 0`$: the **same** polynomial as the characteristic equation. Part 5 builds on this: phase portraits of such systems show the same motions as curves in the $(u, u')$ plane.

---

## Common mistakes

1. **Using weight as mass.** In US units, $m = \frac{w}{32}$. A "4-lb mass" problem almost always means weight 4 lb.
2. **Not converting units:** inches to feet, cm to m, before computing $k$.
3. **Sign errors in the initial conditions.** Down is positive: "above equilibrium" is $u_0 < 0$; "pushed upward" is $v_0 < 0$.
4. **Forgetting the quadrant correction.** Always check the signs of $A$ and $B$, then check that $R\cos(-\delta) = u(0)$.
5. **Confusing $\omega_0 = \sqrt{k/m}$ with the quasi-frequency $\mu$** in damped problems.
6. **Calling the critically damped case "no motion".** It moves; it just doesn't oscillate.
7. **Thinking the steady state depends on the initial conditions.** It doesn't; only the transient does.

## Special cases worth knowing

- **Undamped period** $T = 2\pi\sqrt{m/k}$: heavier masses and softer springs oscillate more slowly.
- **Static stretch shortcut:** since $k/m = g/L$, the natural frequency is $\omega_0 = \sqrt{g/L}$, from the stretch alone.
- **Amplitude of the steady state** for $F = F_0\cos\omega t$: $\frac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$. It's largest near $\omega_0$ when damping is small (P14.D2).
- **Energy** $E = \frac{1}{2}mu'^2 + \frac{1}{2}ku^2$ is constant without damping and decreases with damping (P14.D3).

## Exam strategy

- **List $m$, $c$, $k$, $F(t)$, $u_0$, $v_0$ with units** before writing the equation. Most lost points are here.
- **Classify** with $c^2$ vs $4mk$ before solving; it tells you which solution form to write.
- **For "amplitude and phase":** compute $R$, find the quadrant of $(A, B)$, and give $\delta$. Check $u(0)$.
- **For forced problems:** say which part is transient and which is steady state; for undamped ones, check whether the forcing frequency equals $\omega_0$.

## Summary

- $mu'' + cu' + ku = F(t)$, with $u$ measured from equilibrium, down positive, $k = \frac{w}{L}$, $m = \frac{w}{g}$.
- Undamped: $u = R\cos(\omega_0t - \delta)$, $\omega_0 = \sqrt{k/m}$, with $\delta$ in the quadrant of $(A, B)$.
- Damping: underdamped ($c^2 < 4mk$), critical ($c = 2\sqrt{mk}$), overdamped ($c^2 > 4mk$); all unforced damped motion decays.
- Forcing: transient + steady state with damping; resonance or beats without.

## Practice

Problems sorted by difficulty: [practice/2-second-order/14-spring-mass.md](../../practice/2-second-order/14-spring-mass.md)
Full solutions: [solutions/2-second-order/14-spring-mass.md](../../solutions/2-second-order/14-spring-mass.md)

---

[Chapter index](../README.md) · Previous: [13 Variation of Parameters](13-variation-of-parameters.md) · Next: [15 The Laplace Transform](../3-laplace/15-laplace-transform.md)
