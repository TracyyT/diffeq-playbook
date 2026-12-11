# Practice 07 · Autonomous Equations and Phase Lines

> Notes: [Chapter 07](../../notes/1-first-order/07-autonomous-equations.md) · Solutions: [solutions/1-first-order/07-autonomous-equations.md](../../solutions/1-first-order/07-autonomous-equations.md)

**Tiers.** **A** warm-up (one idea at a time) · **B** core (what homework looks like) · **C** exam-style (several steps, full write-up) · **D** challenge (stretch or "spot the error").

For every phase-line problem: find all equilibria, show a sign table (or the graph of $f$), draw the phase line, classify each equilibrium with a reason, and sketch solutions in the $ty$-plane.

---

## A · Warm-up

**P07.A1.** Find all equilibria of $y' = y^3 - 4y$.

**P07.A2.** Use the derivative test to classify the equilibria from A1.

**P07.A3.** Find all equilibria of $y' = \sin y$ and classify them.

**P07.A4.** Classify the equilibrium of $y' = -(y - 1)^2$.

## B · Core

**P07.B1.** Draw the phase line for $y' = (1 - y^2)(y - 3)$, classify each equilibrium, and sketch solutions starting at $y_0 = -2, 0, 2, 4$.

**P07.B2.** Solve $P' = 0.5P\left(1 - \dfrac{P}{200}\right)$, $P(0) = 50$. When does the population reach 150?

**P07.B3.** For $y' = y(4 - y)$, use $y'' = f'(y)f(y)$ to find where solution curves are concave up and where they are concave down.

**P07.B4.** For the harvesting model $P' = P(4 - P) - h$, find the values of $h \ge 0$ for which equilibria exist. What happens at $h = 4$?

**P07.B5.** Find and classify the equilibrium of $y' = e^{-y} - \frac{1}{2}$.

<details>
<summary>Hint for B1</summary>

There are three equilibria. Sketch the graph of $f$, a cubic, and note its leading coefficient is $-1$.
</details>

## C · Exam-style

**P07.C1.** For $y' = y^2(y - 3)(y + 2)$:

(a) Find and classify all equilibria, justifying each.

(b) Describe what happens to the solution as $t \to \infty$ for $y_0 = -3, -1, 1, 4$.

**P07.C2.** A population grows logistically with rate $0.8$ and carrying capacity 500, and is harvested at a rate proportional to its size, $0.2P$. Show that the model is again logistic, and find the new carrying capacity.

**P07.C3 (spot the error).** A student says: "For $y' = y^3$, $f'(0) = 0$, so the equilibrium $y = 0$ is stable." What's wrong? Classify it correctly, and compare with $y' = -y^3$ and $y' = y^2$.

**P07.C4.** Solve $y' = y^2 - 2y$, $y(0) = 3$. When does the solution blow up? Is that consistent with the phase line?

## D · Challenge

**P07.D1.** Explain the derivative test using the approximation $`f(y) \approx f'(y^*)(y - y^*)`$ near an equilibrium. Check the approximation for $f(y) = y^2 - 2y - 3$ at both equilibria.

**P07.D2.** Explain why a solution of $y' = f(y)$ (with $f$ and $f'$ continuous) can never have a local maximum or minimum, so it can't oscillate.

**P07.D3.** For $y' = y^2 - c$, describe the equilibria and their stability when $c > 0$, $c = 0$, and $c < 0$.

---

[Back to Chapter 07](../../notes/1-first-order/07-autonomous-equations.md) · [Solutions](../../solutions/1-first-order/07-autonomous-equations.md)
