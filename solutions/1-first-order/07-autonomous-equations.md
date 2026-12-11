# Solutions 07 · Autonomous Equations and Phase Lines

> Problems: [practice/1-first-order/07-autonomous-equations.md](../../practice/1-first-order/07-autonomous-equations.md) · Notes: [Chapter 07](../../notes/1-first-order/07-autonomous-equations.md)
>
> Try each problem before reading its solution. Every classification and number here is checked by `scripts/verify/test_ch07_autonomous_equations.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $y = -2, 0, 2$ |
| A2 | $0$ asymptotically stable; $\pm 2$ unstable |
| A3 | $y = k\pi$; even $k$ unstable, odd $k$ asymptotically stable |
| A4 | semi-stable |
| B1 | $-1$ stable, $1$ unstable, $3$ stable |
| B2 | $P = \dfrac{200}{1 + 3e^{-t/2}}$; $t = 4\ln 3 \approx 4.39$ |
| B3 | concave up for $0 < y < 2$ and $y > 4$; down for $2 < y < 4$ and $y < 0$ |
| B4 | $0 \le h \le 4$; at $h = 4$, one semi-stable equilibrium $P = 2$ |
| B5 | $y = \ln 2$, asymptotically stable |
| C1 | $-2$ stable, $0$ semi-stable, $3$ unstable |
| C2 | $P' = 0.6P(1 - P/375)$; capacity 375 |
| C3 | $y' = y^3$: unstable |
| C4 | $y = \dfrac{6}{3 - e^{2t}}$; blow-up at $t = \frac{\ln 3}{2} \approx 0.549$ |
| D1–D3 | see solutions |

---

## A · Warm-up

### P07.A1

$y^3 - 4y = y(y - 2)(y + 2) = 0$ gives $y = -2, 0, 2$.

### P07.A2

$f'(y) = 3y^2 - 4$:
- $f'(0) = -4 < 0$: **asymptotically stable**;
- $f'(\pm 2) = 8 > 0$: **unstable**.

### P07.A3

$\sin y = 0$ at $y = k\pi$ for every integer $k$. With $f'(y) = \cos y$, $f'(k\pi) = \cos k\pi = (-1)^k$.
- **Even $k$** ($0, \pm 2\pi, \ldots$): $f' = 1 > 0$, unstable.
- **Odd $k$** ($\pm\pi, \pm 3\pi, \ldots$): $f' = -1 < 0$, asymptotically stable.

Stable and unstable equilibria alternate, as they must when $f$ changes sign at each root.

### P07.A4

$f(y) = -(y - 1)^2 \le 0$, zero only at $y = 1$. Arrows point **down** on both sides: below 1 they point away; above 1 they point toward. **Semi-stable.** (The derivative test is inconclusive here, since $f'(1) = 0$.)

---

## B · Core

### P07.B1

**Equilibria:** $y = -1, 1, 3$.

**Signs** (the leading term is $-y^3$, so $f > 0$ far below and $f < 0$ far above):

| Region | Test $y$ | $(1 - y^2)(y - 3)$ | Arrow |
|---|---|---|---|
| $y > 3$ | $4$ | $(-15)(1) < 0$ | down |
| $1 < y < 3$ | $2$ | $(-3)(-1) > 0$ | up |
| $-1 < y < 1$ | $0$ | $(1)(-3) < 0$ | down |
| $y < -1$ | $-2$ | $(-3)(-5) > 0$ | up |

**Classification.**
- $y = 3$: up from below, down from above → **asymptotically stable**.
- $y = 1$: down below, up above (away on both sides) → **unstable**.
- $y = -1$: up from below, down from above → **asymptotically stable**.

**Solutions.**
- $y_0 = 4$: decreases to 3.
- $y_0 = 2$: increases to 3.
- $y_0 = 0$: decreases to $-1$.
- $y_0 = -2$: increases to $-1$.

### P07.B2

Using the general logistic formula with $r = 0.5$, $K = 200$, $y_0 = 50$:

```math
P(t) = \frac{200\cdot 50}{50 + 150e^{-t/2}} = \frac{200}{1 + 3e^{-t/2}}.
```

**When is $P = 150$?** $1 + 3e^{-t/2} = \frac{4}{3}$, so $e^{-t/2} = \frac{1}{9}$ and $t = 2\ln 9 = 4\ln 3 \approx 4.39$.

### P07.B3

$f = y(4 - y) = 4y - y^2$ and $f' = 4 - 2y$, so

```math
y'' = f'(y)\,f(y) = (4 - 2y)\,y(4 - y).
```

Signs, by region:
- $y < 0$: $(+)(-)(+) < 0$ → concave **down**.
- $0 < y < 2$: $(+)(+)(+) > 0$ → concave **up**.
- $2 < y < 4$: $(-)(+)(+) < 0$ → concave **down**.
- $y > 4$: $(-)(+)(-) > 0$ → concave **up**.

So solutions between 0 and 4 have their inflection point at $y = 2$.

### P07.B4

Equilibria solve $P(4 - P) = h$, i.e. $P^2 - 4P + h = 0$. Its discriminant $16 - 4h$ is $\ge 0$ exactly when $h \le 4$. So equilibria exist for $0 \le h \le 4$.
- $h < 4$: two equilibria, $P = 2 \pm \sqrt{4 - h}$ (the upper one stable, the lower one unstable, as in Example 7.4).
- $h = 4$: $f = -(P - 2)^2$, one equilibrium $P = 2$. Since $f \le 0$ on both sides, it's **semi-stable**: populations above 2 decline to 2, those below collapse.
- $h > 4$: no equilibria; $f < 0$ everywhere, so every population collapses.

### P07.B5

$e^{-y} = \frac{1}{2}$ gives $y = \ln 2$. With $f'(y) = -e^{-y}$, $f'(\ln 2) = -\frac{1}{2} < 0$: **asymptotically stable**.

---

## C · Exam-style

### P07.C1

**(a) Equilibria:** $y = -2, 0, 3$.

| Region | Test $y$ | Sign of $y^2(y - 3)(y + 2)$ | Arrow |
|---|---|---|---|
| $y > 3$ | $4$ | $(+)(+)(+)$ | up |
| $0 < y < 3$ | $1$ | $(+)(-)(+)$ | down |
| $-2 < y < 0$ | $-1$ | $(+)(-)(+)$ | down |
| $y < -2$ | $-3$ | $(+)(-)(-)$ | up |

- $y = 3$: down below, up above (away on both sides) → **unstable** ($f'(3) = 45 > 0$ agrees).
- $y = 0$: down on both sides → toward from above, away below → **semi-stable** ($f'(0) = 0$; the test is inconclusive, so signs decide).
- $y = -2$: up from below, down from above → **asymptotically stable** ($f'(-2) = -20 < 0$ agrees).

**(b)**
- $y_0 = 4$: increases without bound (in fact it blows up in finite time, since $f$ grows like $y^4$).
- $y_0 = 1$: decreases toward 0.
- $y_0 = -1$: decreases toward $-2$. It moves away from 0, the unstable side of the semi-stable point.
- $y_0 = -3$: increases toward $-2$.

### P07.C2

The net rate is

```math
P' = 0.8P\left(1 - \frac{P}{500}\right) - 0.2P = 0.6P - \frac{0.8}{500}P^2 = 0.6P\left(1 - \frac{P}{375}\right),
```

since $\frac{0.8/500}{0.6} = \frac{1}{375}$. It's logistic again, with growth rate $0.6$ and carrying capacity **375**, which is stable. Proportional harvesting lowers the carrying capacity but never creates a collapse threshold, unlike constant harvesting.

### P07.C3

$f'(0) = 0$ makes the derivative test **inconclusive**; it doesn't mean "stable". Use signs:
- $y' = y^3$: $f > 0$ for $y > 0$ and $f < 0$ for $y < 0$. Arrows point away on both sides: **unstable**.
- $y' = -y^3$: the opposite signs, arrows point toward 0: **asymptotically stable**.
- $y' = y^2$: $f > 0$ on both sides, toward from below and away above: **semi-stable**.

All three have $f'(0) = 0$ and all three behave differently. That's exactly why the test says nothing in that case.

### P07.C4

**Solve.** $f = y(y - 2)$. Partial fractions: $\frac{1}{y(y-2)} = \frac{1}{2}\left(\frac{1}{y-2} - \frac{1}{y}\right)$, so

```math
\frac{1}{2}\ln\left|\frac{y - 2}{y}\right| = t + C.
```

At $t = 0$: $\frac{1}{2}\ln\frac{1}{3} = C$. Then $\frac{y - 2}{y} = \frac{1}{3}e^{2t}$, i.e. $1 - \frac{2}{y} = \frac{e^{2t}}{3}$, so

```math
y = \frac{2}{1 - \frac{1}{3}e^{2t}} = \frac{6}{3 - e^{2t}}.
```

**Blow-up.** The denominator vanishes at $e^{2t} = 3$, i.e. $t = \frac{\ln 3}{2} \approx 0.549$.

**Consistent?** Yes. Equilibria are $0$ (stable, $f'(0) = -2$) and $2$ (unstable, $f'(2) = 2$). Starting at 3, above the unstable equilibrium, the phase line says $y$ increases without bound. The formula adds what the phase line can't: it happens in finite time.

---

## D · Challenge

### P07.D1

Taylor's theorem at $`y^*`$ gives $`f(y) = f(y^*) + f'(y^*)(y - y^*) + \cdots`$, and $`f(y^*) = 0`$. So for $y$ near $`y^*`$, $`f(y) \approx f'(y^*)(y - y^*)`$.

- If $`f'(y^*) < 0`$: above $`y^*`$ (where $`y - y^* > 0`$), $f < 0$ and solutions fall toward $`y^*`$; below it, $f > 0$ and they rise toward it. Stable.
- If $`f'(y^*) > 0`$: the signs flip and solutions move away. Unstable.
- If $`f'(y^*) = 0`$: the linear term vanishes and higher terms decide, so the test is silent.

**Check** with $f = y^2 - 2y - 3$:
- at $`y^* = 3`$: $f(3 + \varepsilon) = 4\varepsilon + \varepsilon^2$, and the linear coefficient $4 = f'(3)$ ✓;
- at $`y^* = -1`$: $f(-1 + \varepsilon) = -4\varepsilon + \varepsilon^2$, and $-4 = f'(-1)$ ✓.

### P07.D2

At a local max or min, $y' = 0$, so $f(y(t_1)) = 0$: the solution is at an equilibrium value $`y^*`$ at time $t_1$. But the constant $`y \equiv y^*`$ is also a solution through that point. By uniqueness (Chapter 06), the solution **is** the constant $`y^*`$ for all time. So a non-constant solution never has $y' = 0$, which means $y'$ never changes sign and the solution is strictly monotonic. It can't turn around, so it can't oscillate.

### P07.D3

Equilibria solve $y^2 = c$.
- **$c > 0$:** two equilibria $y = \pm\sqrt c$. $f'(y) = 2y$: $f'(-\sqrt c) < 0$, so $-\sqrt c$ is asymptotically stable; $f'(\sqrt c) > 0$, so $\sqrt c$ is unstable.
- **$c = 0$:** one equilibrium, $y = 0$. $f = y^2 \ge 0$, so it's semi-stable.
- **$c < 0$:** no equilibria. $f = y^2 + |c| > 0$ everywhere, so every solution increases (and blows up in finite time).

As $c$ decreases through 0, the stable and unstable equilibria move together, merge, and vanish. This is a **saddle-node bifurcation**, the same thing that happens to the harvesting model at $h = 4$.

---

[Back to the problems](../../practice/1-first-order/07-autonomous-equations.md) · [Back to Chapter 07](../../notes/1-first-order/07-autonomous-equations.md)
