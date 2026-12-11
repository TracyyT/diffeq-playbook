# 05 · Modeling with First-Order Equations

> **Part 1 · First-Order Equations** · [Chapter index](../README.md)
>
> **Before this chapter:** [Chapter 03](03-separable-equations.md) and [Chapter 04](04-linear-equations.md). Almost every model here is linear, and many are also separable.
>
> **After this chapter you can:**
> - turn a word problem into an IVP, with every quantity named and its units stated;
> - set up "rate in − rate out" for mixing problems, including tanks whose volume changes;
> - use Newton's law of cooling and continuous-interest models;
> - solve the IVP and answer the question in words, with units, and say where the model stops being valid.

---

## The idea in one paragraph

A model is a translation. The word problem describes **how something changes**, and your job is to write that as an equation in symbols, without losing or inventing information. The solving part uses Chapters 03–04 and is usually routine. Most lost points come from the translation: an unnamed variable, a missing unit, a rate that's really a concentration, a forgotten initial condition. So this chapter is mostly about a reliable **process**, practiced on the classic first-order models.

## When to use this chapter

- A problem describes a quantity that changes over time and gives you **rates**: liters per minute, degrees per hour, dollars per year, "proportional to".
- Key phrases: "flows in/out", "well-mixed", "cools", "interest compounded continuously", "proportional to the amount present".

---

## 5.1 A modeling checklist

Follow these steps, in order, and write each one down.

1. **Name the variables.** Independent (usually $t$) and dependent (the unknown function), *each with units*. For example: "$Q(t)$ = amount of salt in the tank (kg) at time $t$ (min)."
2. **List the given constants**, each with units.
3. **State the law** you're using in words: "rate of change = rate in − rate out", "Newton's law of cooling", and so on.
4. **Translate each term** into symbols, and **check units**: every term must have the units of $\frac{dQ}{dt}$.
5. **State the initial condition** and where it comes from in the problem ("initially pure water" means $Q(0) = 0$).
6. **Write the full IVP** in one place: the equation and the condition together.
7. **Solve, then answer the question asked**, in a sentence with units. Check that the answer is reasonable (sign, size, long-term behavior), and say over what time interval the model applies.

> [!TIP]
> In a mixing problem, the most useful sentence is "**concentration = amount ÷ volume**". Outflow carries the *tank's* concentration, $\frac{Q(t)}{V(t)}$, not the inflow's.

## 5.2 Mixing problems

**The law.** For the amount $Q(t)$ of a substance in a well-mixed tank:

```math
\frac{dQ}{dt} = \underbrace{(\text{inflow rate})(\text{inflow concentration})}_{\text{rate in}} - \underbrace{(\text{outflow rate})\cdot\frac{Q(t)}{V(t)}}_{\text{rate out}}.
```

Units: $\frac{\text{L}}{\text{min}}\cdot\frac{\text{kg}}{\text{L}} = \frac{\text{kg}}{\text{min}}$, the units of $\frac{dQ}{dt}$ ✓.

### Example 5.1: constant volume

A 100 L tank contains water with 5 kg of salt dissolved in it. Brine containing 0.2 kg of salt per liter flows in at 4 L/min, and the well-mixed solution flows out at 4 L/min. (a) Write the IVP. (b) Find the amount of salt at any time. (c) When does the tank contain 15 kg of salt?

**(a) Modeling.**
- $t$: time (min). $Q(t)$: salt in the tank (kg).
- Volume: inflow equals outflow, so $V = 100$ L for all time.
- Rate in: $(4\ \text{L/min})(0.2\ \text{kg/L}) = 0.8$ kg/min.
- Rate out: $`(4\ \text{L/min})\cdot\dfrac{Q}{100}\ \text{kg/L} = 0.04\,Q`$ kg/min.
- Initially 5 kg: $Q(0) = 5$.

```math
\frac{dQ}{dt} = 0.8 - 0.04\,Q, \qquad Q(0) = 5.
```

**(b) Solving.** This is $Q' = aQ - b$ from Chapter 01, with $a = -0.04$ and $b = -0.8$. The equilibrium is $\frac{0.8}{0.04} = 20$ kg, so

```math
Q(t) = 20 + (5 - 20)\,e^{-0.04t} = 20 - 15e^{-t/25}\ \text{kg}.
```

The equilibrium makes sense: in the long run, the tank's concentration matches the inflow's, $0.2$ kg/L, and $0.2 \times 100 = 20$ kg.

**(c)** Set $Q = 15$: $15e^{-t/25} = 5$, so $e^{-t/25} = \frac{1}{3}$, giving $t = 25\ln 3 \approx 27.5$ minutes.

### Example 5.2: when the volume changes

A tank holds 50 L of pure water and has a capacity of 150 L. Starting at $t = 0$, brine with 0.1 kg/L flows in at 3 L/min, and the well-mixed solution drains out at 2 L/min. How much salt is in the tank when it starts to overflow, and what is the concentration then?

**Modeling.**
- $t$: time (min). $Q(t)$: salt (kg). $V(t)$: volume (L).
- The volume grows by $3 - 2 = 1$ L/min, so $V(t) = 50 + t$. It reaches 150 L at $t = 100$ min. After that the tank overflows and **the model no longer applies**.
- Rate in: $3 \times 0.1 = 0.3$ kg/min. Rate out: $2\cdot\dfrac{Q}{50 + t}$ kg/min.
- Pure water initially: $Q(0) = 0$.

```math
\frac{dQ}{dt} = 0.3 - \frac{2Q}{50 + t}, \qquad Q(0) = 0, \qquad 0 \le t \le 100.
```

**Solving (linear, Chapter 04).** Standard form $Q' + \frac{2}{50 + t}Q = 0.3$. Then $\mu = e^{2\ln(50 + t)} = (50 + t)^2$, and

```math
\big((50 + t)^2Q\big)' = 0.3(50 + t)^2 \quad\Longrightarrow\quad (50 + t)^2Q = 0.1(50 + t)^3 + C.
```

At $t = 0$: $0 = 0.1(125000) + C$, so $C = -12500$:

```math
Q(t) = 0.1(50 + t) - \frac{12500}{(50 + t)^2}\ \text{kg}.
```

**Answer.** At overflow, $t = 100$:

```math
Q(100) = 15 - \frac{12500}{22500} \approx 14.44\ \text{kg}, \qquad \text{concentration} = \frac{14.44}{150} \approx 0.0963\ \text{kg/L}.
```

So when the tank starts to overflow it holds about 14.4 kg of salt, at a concentration just under the inflow's 0.1 kg/L.

![Two panels. Left, Example 5.1: the salt amount rises from 5 kg toward a dashed equilibrium line at 20 kg, passing 15 kg at about t = 27.5 minutes (marked with a dot). Right, Example 5.2: the concentration Q/V rises from 0 toward the dashed inflow concentration of 0.1 kg/L; the curve stops at a dotted vertical line at t = 100, labeled "tank overflows", where it is just below 0.1.](../../assets/figures/ch05-mixing.svg)

> [!WARNING]
> When inflow and outflow rates differ, $V$ is **not** constant. Writing $\frac{Q}{50}$ instead of $\frac{Q}{50 + t}$ is the single most common mixing-problem error.

## 5.3 Newton's law of cooling

**The law.** An object's temperature changes at a rate proportional to the difference between its temperature and the surroundings':

```math
\frac{dT}{dt} = -k\,(T - T_{\text{env}}), \qquad k > 0.
```

The minus sign makes a hot object cool and a cold object warm. The units of $k$ are 1/time. The solution, by Chapter 01, is

```math
T(t) = T_{\text{env}} + \big(T(0) - T_{\text{env}}\big)e^{-kt}.
```

### Example 5.3: finding k from a measurement

A loaf of bread comes out of the oven at 180°C into a 20°C kitchen. After 10 minutes it's 120°C. When will it reach 40°C?

**Modeling.** $T(t)$ in °C, $t$ in minutes. $T' = -k(T - 20)$, $T(0) = 180$. Solution: $T = 20 + 160e^{-kt}$.

**Find $k$ from the measurement.** $T(10) = 120$ means $100 = 160e^{-10k}$, so $e^{-10k} = \frac{5}{8}$ and

```math
k = \frac{1}{10}\ln\frac{8}{5} \approx 0.0470\ \text{min}^{-1}.
```

**Answer the question.** $T = 40$ means $20 = 160e^{-kt}$, so $e^{-kt} = \frac{1}{8}$ and

```math
t = \frac{\ln 8}{k} = \frac{10\ln 8}{\ln(8/5)} \approx 44.2\ \text{minutes}.
```

**Check:** cooling from 180°C to 120°C took 10 minutes, but going from 120°C to 40°C takes much longer, about 34 minutes. That's reasonable, since cooling slows as the bread approaches room temperature.

## 5.4 Continuous interest

**The law.** Money in an account earning interest at annual rate $r$, compounded continuously, grows at rate $rS$. Deposits add to that rate, and withdrawals subtract:

```math
\frac{dS}{dt} = rS + (\text{deposit rate}) - (\text{withdrawal rate}).
```

### Example 5.4: saving with regular deposits

You open an account at 5% per year, compounded continuously, and deposit \$2400 per year (spread evenly over the year). How much is in it after 20 years?

**Modeling.** $S(t)$ in dollars, $t$ in years:

```math
\frac{dS}{dt} = 0.05\,S + 2400, \qquad S(0) = 0.
```

**Solving.** The equilibrium is $S = -\frac{2400}{0.05} = -48000$ (not physical, but it gives the formula):

```math
S(t) = -48000 + (0 + 48000)e^{0.05t} = 48000\left(e^{0.05t} - 1\right).
```

**Answer.** $`S(20) = 48000(e - 1) \approx \$82{,}478`$. You deposited $`20 \times 2400 = \$48{,}000`$, so about \$34,478 of the balance is interest.

---

## Common mistakes

1. **Using the inflow concentration for the outflow.** The outflow carries the tank's concentration, $Q/V$.
2. **Treating $V$ as constant** when the inflow and outflow rates differ.
3. **Mixing up rates and concentrations.** A concentration (kg/L) isn't a rate (kg/min) until it's multiplied by a flow rate (L/min). Check units term by term.
4. **Inconsistent units,** like a rate in L/min with time in hours. Convert everything first.
5. **Forgetting the initial condition** or misreading it. "Pure water" means $Q(0) = 0$; "contains 5 kg" means $Q(0) = 5$.
6. **Answering with a formula** when the question asks a number, or a number with no units.
7. **Applying the model past its limits:** after a tank overflows or empties, or after an account hits zero.
8. **Sign errors in cooling.** $T' = -k(T - T_{\text{env}})$ with $k > 0$; check that a hot object cools.

## Special cases worth knowing

- **Equilibrium shortcut:** in a constant-volume tank, the long-run concentration equals the inflow concentration, so the long-run amount is (inflow concentration) × $V$ (Practice P05.D2).
- **Draining tanks:** if the outflow exceeds the inflow, $V(t)$ hits zero at a finite time, and the model stops there (P05.C2).
- **Several tanks in a row** give one equation per tank. Each one's inflow is the previous one's outflow (P05.D1). Larger versions become systems (Part 5).
- **Changing inputs** (a valve that turns off, a pollutant that stops) are handled with step functions and Laplace transforms (Chapter 17).

## Exam strategy

- **Write the checklist items as labeled lines.** Variables with units, the law, each term, the initial condition, the IVP. Graders often award most of the modeling points before any solving happens.
- **Do a units check on each term** in a short margin note. It catches the outflow-concentration mistake immediately.
- **Find the equilibrium first.** It gives the long-run answer and a check on your solution.
- **Finish with a sentence**: "The tank contains about 14.4 kg of salt when it overflows at $t = 100$ min."

## Summary

- Modeling = naming variables with units, stating the law, translating each term (checking units), and writing the full IVP with its initial condition.
- Mixing: $Q' = (\text{rate in}) - (\text{outflow})\cdot\frac{Q}{V(t)}$, with $V(t)$ = initial volume + (inflow − outflow)·$t$.
- Cooling: $T' = -k(T - T_{\text{env}})$, so $T = T_{\text{env}} + (T_0 - T_{\text{env}})e^{-kt}$; find $k$ from a measurement.
- Interest: $S' = rS \pm (\text{deposits/withdrawals})$.
- Answer in words with units, and state where the model is valid.

## Practice

Problems sorted by difficulty: [practice/1-first-order/05-modeling.md](../../practice/1-first-order/05-modeling.md)
Full solutions: [solutions/1-first-order/05-modeling.md](../../solutions/1-first-order/05-modeling.md)

---

[Chapter index](../README.md) · Previous: [04 Linear Equations](04-linear-equations.md) · Next: [06 Existence and Uniqueness](06-existence-uniqueness.md)
