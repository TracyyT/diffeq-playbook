# Solutions 05 · Modeling with First-Order Equations

> Problems: [practice/1-first-order/05-modeling.md](../../practice/1-first-order/05-modeling.md) · Notes: [Chapter 05](../../notes/1-first-order/05-modeling.md)
>
> Try each problem before reading its solution. Every answer here is checked by `scripts/verify/test_ch05_modeling.py`.

## Answer key

| ID | Answer |
|---|---|
| A1 | $P' = kP - 300$; $k$ in 1/year |
| A2 | 1/hour; positive so a hot object cools |
| A3 | $Q' = 6 - \frac{Q}{20}$ (g/min) |
| A4 | 120 g |
| B1 | $Q = 120 - 80e^{-t/20}$; $t = 20\ln 4 \approx 27.7$ min |
| B2 | $\approx 35.15$°C |
| B3 | $`p \approx \$4629.96`$ per year; total $`\approx \$23{,}149.78`$ |
| B4 | $v = 49(1 - e^{-t/5})$; terminal velocity 49 m/s |
| C1 | $Q = 100000(1 - e^{-t/2000})$ kg; $t = 2000\ln 2 \approx 1386$ days |
| C2 | $V = 60 - t$, $0 \le t < 60$; $Q = (60 - t) - \frac{(60-t)^3}{3600}$; max $\approx 23.09$ g at $t \approx 25.36$ min |
| C3 | about 7:37 pm |
| C4 | rate out must be $\frac{4Q}{100}$ |
| C5 | runs out after $25\ln 3 \approx 27.5$ years |
| D1 | $Q_B = \frac{t}{2}e^{-t/10}$; max $\frac{5}{e} \approx 1.84$ kg at $t = 10$ |
| D2 | (argument) |

---

## A · Warm-up

### P05.A1

Rate of change = growth − removal:

```math
\frac{dP}{dt} = kP - 300.
```

$\frac{dP}{dt}$ is in fish/year and $P$ in fish, so $kP$ must be in fish/year, which makes $k$'s units **1/year**.

### P05.A2

$\frac{dT}{dt}$ is in °C/h and $T - T_{\text{env}}$ in °C, so $k$ has units **1/hour**. If $T > T_{\text{env}}$ the object must cool ($T' < 0$), which requires $-k(T - T_{\text{env}}) < 0$, i.e. $k > 0$.

### P05.A3

- Rate in: $(2\ \text{L/min})(3\ \text{g/L}) = 6$ g/min.
- Volume stays 40 L (equal flows), so the tank's concentration is $\frac{Q}{40}$ g/L.
- Rate out: $(2\ \text{L/min})\cdot\frac{Q}{40}\ \text{g/L} = \frac{Q}{20}$ g/min.

```math
\frac{dQ}{dt} = 6 - \frac{Q}{20}.
```

### P05.A4

Set $Q' = 0$: $Q = 120$ g. It makes sense because in the long run the tank holds the same concentration as the inflow, $3$ g/L, and $3 \times 40 = 120$ g.

---

## B · Core

### P05.B1

With equilibrium 120 and $Q(0) = 40$:

```math
Q(t) = 120 + (40 - 120)e^{-t/20} = 120 - 80e^{-t/20}\ \text{g}.
```

**When is $Q = 100$?** $80e^{-t/20} = 20$, so $e^{-t/20} = \frac{1}{4}$ and $t = 20\ln 4 \approx 27.7$ minutes.

### P05.B2

$T = 25 + 65e^{-kt}$. From $T(5) = 60$: $35 = 65e^{-5k}$, so $e^{-5k} = \frac{7}{13}$. Then

```math
T(15) = 25 + 65\left(e^{-5k}\right)^3 = 25 + 65\left(\frac{7}{13}\right)^3 = 25 + \frac{65\cdot 343}{2197} \approx 25 + 10.15 = 35.15\ \text{°C}.
```

No logarithms needed.

### P05.B3

**Model.** $B(t)$ = balance owed (\$), $t$ in years:

```math
\frac{dB}{dt} = 0.06\,B - p, \qquad B(0) = 20000.
```

**Solve.** Equilibrium $\frac{p}{0.06}$:

```math
B(t) = \frac{p}{0.06} + \left(20000 - \frac{p}{0.06}\right)e^{0.06t}.
```

**Paid off at $t = 5$.** Set $B(5) = 0$ and solve for $p$:

```math
\frac{p}{0.06}\left(e^{0.3} - 1\right) = 20000\,e^{0.3}
\quad\Longrightarrow\quad
p = \frac{1200\,e^{0.3}}{e^{0.3} - 1} \approx \$4629.96 \text{ per year}.
```

**Total paid.** $`5p \approx \$23{,}149.78`$, about \$3,150 in interest.

### P05.B4

Equilibrium (terminal velocity): $9.8 - 0.2v = 0$ gives $v = 49$ m/s. With $v(0) = 0$:

```math
v(t) = 49 + (0 - 49)e^{-0.2t} = 49\left(1 - e^{-t/5}\right)\ \text{m/s}.
```

As $t \to \infty$, $v \to 49$ m/s: gravity and drag balance.

---

## C · Exam-style

### P05.C1

**Variables.** $t$: time (days). $Q(t)$: pollutant in the lake (kg).

**Constants.** Volume $V = 2 \times 10^6$ m³ (constant, since flows balance). Flow $1000$ m³/day. Inflow concentration $0.05$ kg/m³.

**Law.** Rate of change = rate in − rate out:
- rate in $= (1000)(0.05) = 50$ kg/day;
- rate out $= (1000)\cdot\dfrac{Q}{2\times 10^6} = \dfrac{Q}{2000}$ kg/day.

**IVP.** The lake is initially clean:

```math
\frac{dQ}{dt} = 50 - \frac{Q}{2000}, \qquad Q(0) = 0.
```

**Solve.** Equilibrium $Q = 100{,}000$ kg (that is, $0.05 \times 2\times10^6$):

```math
Q(t) = 100000\left(1 - e^{-t/2000}\right)\ \text{kg}.
```

**Half of the long-run amount.** $1 - e^{-t/2000} = \frac{1}{2}$ gives $t = 2000\ln 2 \approx 1386$ days, about 3.8 years.

### P05.C2

**(a)** The volume drops by $3 - 2 = 1$ L/min: $V(t) = 60 - t$. The tank is empty at $t = 60$, so the model is valid for $0 \le t < 60$.

**(b)** Rate in: $2 \times 1 = 2$ g/min. Rate out: $3\cdot\frac{Q}{60 - t}$. So

```math
Q' + \frac{3}{60 - t}\,Q = 2, \qquad Q(0) = 0.
```

$`\int\frac{3}{60 - t}\,dt = -3\ln(60 - t)`$, so $\mu = (60 - t)^{-3}$. Then

```math
\big((60 - t)^{-3}Q\big)' = 2(60 - t)^{-3} \quad\Longrightarrow\quad (60 - t)^{-3}Q = (60 - t)^{-2} + C,
```

since $\frac{d}{dt}(60 - t)^{-2} = 2(60 - t)^{-3}$. Multiply through: $Q = (60 - t) + C(60 - t)^3$. At $t = 0$: $`0 = 60 + 216000\,C`$, so $C = -\frac{1}{3600}$:

```math
Q(t) = (60 - t) - \frac{(60 - t)^3}{3600}\ \text{g}.
```

**(c)** Let $w = 60 - t$, so $Q = w - \frac{w^3}{3600}$. Then $\frac{dQ}{dt} = -\frac{dQ}{dw} = -\left(1 - \frac{3w^2}{3600}\right)$, which is zero when $w^2 = 1200$, i.e. $w = \sqrt{1200} \approx 34.64$. That's $t \approx 25.36$ min, and

```math
Q \approx 34.64 - \frac{34.64^3}{3600} \approx 23.09\ \text{g}.
```

It's a maximum: $Q$ starts at 0, rises, and returns to 0 as the tank empties ($w \to 0$), and this is the only critical point in between.

### P05.C3

Measure $t$ in hours after 10:00 pm. Then $T = 20 + 10e^{-kt}$ (since $T(0) = 30$).

**Find $k$.** $T(1) = 28$: $8 = 10e^{-k}$, so $k = \ln\frac{5}{4} \approx 0.2231$ per hour.

**When was $T = 37$?** $17 = 10e^{-kt}$, so

```math
t = -\frac{\ln 1.7}{\ln 1.25} \approx -2.378\ \text{hours},
```

about 2 hours 23 minutes **before** 10:00 pm: around **7:37 pm**. (A negative time is expected; we're solving backward to the past.)

### P05.C4

Units of each term: $(4\ \text{L/min})(0.2\ \text{kg/L}) = 0.8$ kg/min ✓. But $4Q$ has units $(\text{L/min})(\text{kg}) = \text{kg·L/min}$, not kg/min. The student multiplied the flow rate by the *amount*, not the *concentration*. Divide by the volume:

```math
Q' = 0.8 - 4\cdot\frac{Q}{100} = 0.8 - 0.04\,Q.
```

### P05.C5

**Model.** $A' = 0.04A - 30000$, $A(0) = 500000$.

**Equilibrium.** $A = \frac{30000}{0.04} = 750{,}000$. Since $500{,}000 < 750{,}000$, the interest ($`\$20{,}000`$/yr at the start) is less than the withdrawals, so the balance falls, faster and faster. It doesn't last forever.

**Solve.**

```math
A(t) = 750000 + (500000 - 750000)e^{0.04t} = 750000 - 250000\,e^{0.04t}.
```

**Runs out** when $e^{0.04t} = 3$: $t = 25\ln 3 \approx 27.5$ years. (The model stops there; balances can't go negative.)

---

## D · Challenge

### P05.D1

**Tank A.** Pure water in, so $Q_A' = -10\cdot\frac{Q_A}{100} = -\frac{Q_A}{10}$, $Q_A(0) = 5$. So $Q_A = 5e^{-t/10}$.

**Tank B.** It receives A's outflow, carrying $10\cdot\frac{Q_A}{100}$ kg/min, and loses $10\cdot\frac{Q_B}{100}$:

```math
Q_B' + \frac{Q_B}{10} = \frac{Q_A}{10} = \frac{1}{2}e^{-t/10}, \qquad Q_B(0) = 0.
```

$\mu = e^{t/10}$, so $(e^{t/10}Q_B)' = \frac{1}{2}$, giving $e^{t/10}Q_B = \frac{t}{2} + C$ with $C = 0$:

```math
Q_B(t) = \frac{t}{2}\,e^{-t/10}\ \text{kg}.
```

**Maximum.** $Q_B' = \frac{1}{2}e^{-t/10}\left(1 - \frac{t}{10}\right)$ is positive for $t < 10$ and negative after, so the maximum is at $t = 10$: $Q_B(10) = 5e^{-1} \approx 1.84$ kg.

### P05.D2

$Q' = rc - r\frac{Q}{V}$. Setting $Q' = 0$ gives $rc = \frac{rQ}{V}$, so $Q = cV$: the flow rate $r$ cancels.

What $r$ controls is the **speed** of approach. The solution is $Q = cV + (Q_0 - cV)e^{-rt/V}$, so the time scale is $\frac{V}{r}$, the time it takes the flow to replace one tankful. Faster flow means faster approach to the same equilibrium.

---

[Back to the problems](../../practice/1-first-order/05-modeling.md) · [Back to Chapter 05](../../notes/1-first-order/05-modeling.md)
