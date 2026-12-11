# Practice 05 · Modeling with First-Order Equations

> Notes: [Chapter 05](../../notes/1-first-order/05-modeling.md) · Solutions: [solutions/1-first-order/05-modeling.md](../../solutions/1-first-order/05-modeling.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every modeling problem, follow the checklist from Section 5.1: variables with units, the law, each term with a units check, the initial condition, the full IVP, then an answer in words.

---

## A · Warm-up

**P05.A1.** A fish population grows at a rate proportional to its size, with constant $k$ per year, and fishing removes 300 fish per year. Write the differential equation for the population $P(t)$, and give the units of $k$.

**P05.A2.** In $T' = -k(T - T_{\text{env}})$ with $T$ in °C and $t$ in hours, what are the units of $k$? Why must $k$ be positive?

**P05.A3.** A 40 L tank is fed 2 L/min of water containing 3 g/L of dye. The mixture leaves at 2 L/min. Write $\frac{dQ}{dt}$ for the amount of dye $Q(t)$ in grams.

**P05.A4.** For the tank in A3, find the equilibrium amount of dye without solving. Explain why it makes sense.

## B · Core

**P05.B1.** Solve the tank in A3 with $Q(0) = 40$ g. When does the tank hold 100 g?

**P05.B2.** An object at 90°C is placed in a 25°C room. After 5 minutes it's at 60°C. What's its temperature after 15 minutes?

**P05.B3.** You borrow \$20,000 at 6% per year, compounded continuously, and repay at a constant rate of $p$ dollars per year, continuously. Find $p$ so the loan is paid off in exactly 5 years. How much do you pay in total?

**P05.B4.** A falling object's velocity (in m/s, downward positive) satisfies $v' = 9.8 - 0.2v$, $v(0) = 0$. Solve, and find the terminal velocity.

<details>
<summary>Hint for B2</summary>

You don't need $k$ itself. Write $e^{-k\cdot 5}$ as a single number, then use $e^{-15k} = \left(e^{-5k}\right)^3$.
</details>

## C · Exam-style

**P05.C1.** A lake holds $2 \times 10^6$ m³ of water. A river brings in 1000 m³/day carrying a pollutant at 0.05 kg/m³, and water leaves at the same rate. The lake is initially clean. Write the full model (variables, units, law, IVP), solve it, and find how long it takes for the pollutant to reach half of its long-run amount.

**P05.C2.** A tank holds 60 L of pure water. Water with 1 g/L of salt flows in at 2 L/min, and the well-mixed solution drains at 3 L/min.

(a) Find $V(t)$ and the time interval on which the model is valid.

(b) Solve for $Q(t)$.

(c) When is the amount of salt largest, and how much is it?

**P05.C3.** At 10:00 pm a body is found at 30°C in a 20°C room. At 11:00 pm it's at 28°C. Assuming Newton's law of cooling and a normal body temperature of 37°C, estimate the time of death.

**P05.C4 (spot the error).** For Example 5.1 a student writes $Q' = (4)(0.2) - 4Q$. Use units to show what's wrong, and fix it.

**P05.C5.** A retiree has \$500,000 earning 4% per year, compounded continuously, and withdraws \$30,000 per year continuously. Does the money last forever? If not, when does it run out?

## D · Challenge

**P05.D1.** Tank A holds 100 L with 5 kg of salt. Pure water flows into A at 10 L/min; A's mixture flows into tank B (100 L, initially pure water) at 10 L/min; B's mixture flows out at 10 L/min. Find the amount of salt in tank B at any time, and the maximum amount B ever holds.

**P05.D2.** For a constant-volume tank with volume $V$, flow rate $r$ in and out, and inflow concentration $c$, show that the equilibrium amount is $cV$ no matter what $r$ is. What does $r$ affect instead?

---

[Back to Chapter 05](../../notes/1-first-order/05-modeling.md) · [Solutions](../../solutions/1-first-order/05-modeling.md)
