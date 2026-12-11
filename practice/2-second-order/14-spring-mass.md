# Practice 14 · Spring–Mass Systems

> Notes: [Chapter 14](../../notes/2-second-order/14-spring-mass.md) · Solutions: [solutions/2-second-order/14-spring-mass.md](../../solutions/2-second-order/14-spring-mass.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

Conventions: $u$ is the displacement from equilibrium, **positive downward**. Use $g = 32\ \text{ft/s}^2$ and $g = 9.8\ \text{m/s}^2$.

---

## A · Warm-up

**P14.A1.** An object weighing 6 lb stretches a spring 4 in. Find the mass $m$ and the spring constant $k$.

**P14.A2.** A $3$ kg mass stretches a spring $24.5$ cm. Find $k$ and the natural frequency $\omega_0$.

**P14.A3.** Write each in the form $R\cos(2t - \delta)$ with $0 \le \delta < 2\pi$.

(a) $3\cos 2t + 4\sin 2t$ (b) $-3\cos 2t - 4\sin 2t$

**P14.A4.** Classify each system as underdamped, critically damped or overdamped.

(a) $m = 2$, $c = 8$, $k = 8$ (b) $m = 1$, $c = 3$, $k = 5$ (c) $m = 1$, $c = 5$, $k = 4$

## B · Core

**P14.B1.** An object weighing 8 lb stretches a spring 2 ft. A dashpot exerts a resisting force of 2 lb when the velocity is 1 ft/s. The object is pushed up 1 ft above equilibrium and released. Find $u(t)$, classify the damping, and decide whether the object ever passes through equilibrium.

**P14.B2.** A $0.5$ kg mass is attached to a spring with $k = 8$ N/m, with no damping. It starts $30$ cm below equilibrium, moving **upward** at $1.6$ m/s. Find $u(t)$ in amplitude–phase form, and the period.

**P14.B3.** Solve $u'' + 2u' + 10u = 0$, $u(0) = 0$, $u'(0) = 6$. Find the quasi-period, and a time after which $\lvert u\rvert < 0.1$ for sure.

**P14.B4.** A $0.5$ kg mass hangs on a spring with $k = 18$ N/m. What damping constant makes the system critically damped?

**P14.B5.** Find the steady-state solution of $u'' + 4u' + 3u = 10\cos t$, and write it as $R\cos(t - \delta)$.

<details>
<summary>Hint for B2</summary>

"Moving upward" means $u'(0) < 0$. You should get $A = 0.3$ and $B = -0.4$, so $(A, B)$ is in quadrant IV.
</details>

## C · Exam-style

**P14.C1.** Solve $u'' + 2u' + 2u = 10\sin t$, $u(0) = 0$, $u'(0) = 0$. Identify the transient and the steady state, and write the steady state as $R\cos(t - \delta)$.

**P14.C2.** Solve $u'' + 16u = 7\cos 3t$, $u(0) = 0$, $u'(0) = 0$. Write the answer as a product of sines. What is the largest distance $\lvert u\rvert$ from equilibrium, and when is it reached?

**P14.C3 (spot the error).** A student writes $u = -\cos t - \sqrt3\sin t$ as $2\cos\left(t - \frac{\pi}{3}\right)$, using $\delta = \arctan\frac{-\sqrt3}{-1} = \arctan\sqrt3 = \frac{\pi}{3}$. Check the answer at $t = 0$, explain the mistake, and correct it.

**P14.C4.** Write $2u'' + 3u' + 4u = \cos t$ as a first-order system $\mathbf{x}' = A\mathbf{x} + \mathbf{f}(t)$, and show that the eigenvalues of $A$ are the roots of the characteristic equation $2r^2 + 3r + 4 = 0$.

## D · Challenge

**P14.D1.** For an underdamped system, show that $\omega_0^2 - \mu^2 = \frac{c^2}{4m^2}$, where $\omega_0 = \sqrt{k/m}$ and $\mu$ is the quasi-frequency. Conclude that damping lengthens the period.

**P14.D2.** For $mu'' + cu' + ku = F_0\cos\omega t$ with $c > 0$:

(a) Show that the steady-state amplitude is $\dfrac{F_0}{\sqrt{(k - m\omega^2)^2 + c^2\omega^2}}$.

(b) Show that, if $c^2 < 2mk$, the amplitude is largest at $\omega^2 = \frac{k}{m} - \frac{c^2}{2m^2}$. What happens as $c \to 0$?

**P14.D3.** Let $E(t) = \frac{1}{2}mu'^2 + \frac{1}{2}ku^2$ (kinetic plus spring energy) for a solution of $mu'' + cu' + ku = 0$. Show that $E' = -cu'^2$, and interpret the result for $c = 0$ and $c > 0$.

---

[Back to Chapter 14](../../notes/2-second-order/14-spring-mass.md) · [Solutions](../../solutions/2-second-order/14-spring-mass.md)
