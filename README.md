# diffeq-playbook

A study guide for a first course in ordinary differential equations: plain-language explanations, fully worked examples, original practice problems with complete solutions, and quick-reference sheets.

The topics and their order follow MATH 308 (Differential Equations) at Texas A&M University, where this project started. It is written for anyone learning ODEs, at any school, and it is not affiliated with or endorsed by Texas A&M.

Every worked example and every practice answer is checked by a computer algebra system before it is published (see [How the math is verified](#how-the-math-is-verified)).

## Contents

- [How to use this guide](#how-to-use-this-guide)
- [Learning roadmap](#learning-roadmap)
- [Practice problems and solutions](#practice-problems-and-solutions)
- [Cheat sheets](#cheat-sheets)
- [Interactive tools](#interactive-tools)
- [How the math is verified](#how-the-math-is-verified)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)
- [License](#license)

## Project status

The guide is being written one chapter at a time. **Available** means written, verified, and ready to use. **Planned** means not written yet.

| | Status |
|---|---|
| Part 1: First-order equations, Chapters 01–08 (notes, practice, solutions, figures) | Available |
| Part 2: Second-order linear equations, Chapters 09–14 (notes, practice, solutions, figures) | Available |
| Direction field plotting tool ([visualizations/direction_field.py](visualizations/direction_field.py)) | Available |
| Part 3: Laplace transforms, Chapters 15–19 (notes, practice, solutions, figures) | Available |
| Verification suite, math linter, link checker | Available |
| Part 4: Power series solutions, Chapters 20–22 (notes, practice, solutions, figures) | Available |
| Chapter 23: Systems of ODEs and a matrix review | Available |
| Chapters 24–29: Eigenvalues, phase portraits, the matrix exponential | Planned |
| Cheat sheets (Markdown and printable PDF) | Planned |
| Interactive tools on GitHub Pages | Planned |
| Full website with notes and tools | Planned |

## How to use this guide

Each chapter follows the same pattern:

1. **The idea**: what the method is for, in a paragraph.
2. **When to use it**: how to recognize the problem type.
3. **Definitions and results**, with the conditions that make them true.
4. **Worked examples**, from easy to exam-level, with no skipped algebra.
5. **Common mistakes**, **special cases**, and **exam strategy**.
6. **A summary** for quick review.

Then try the matching practice set. Problems come in four tiers: **A** warm-up, **B** core, **C** exam-style, and **D** challenge. Solutions are in a separate file so you aren't tempted to peek.

If you're preparing for an exam, read each chapter's summary and common mistakes, then work the C-tier problems under time pressure.

## Learning roadmap

The parts build on each other in order. Within a part, follow the chapter numbers. The full index with links is in [notes/README.md](notes/README.md).

**Part 1 · First-order equations.** What a solution is; direction fields; separable, linear, and exact equations; existence and uniqueness; autonomous equations, phase lines, and stability; modeling.
*Chapters 01–08 · Available: [01](notes/1-first-order/01-what-is-an-ode.md), [02](notes/1-first-order/02-direction-fields.md), [03](notes/1-first-order/03-separable-equations.md), [04](notes/1-first-order/04-linear-equations.md), [05](notes/1-first-order/05-modeling.md), [06](notes/1-first-order/06-existence-uniqueness.md), [07](notes/1-first-order/07-autonomous-equations.md), [08](notes/1-first-order/08-exact-equations.md)*

**Part 2 · Second-order linear equations.** Constant-coefficient equations (real, complex, and repeated roots); the Wronskian and fundamental sets; reduction of order; undetermined coefficients; variation of parameters; spring–mass systems and damping.
*Chapters 09–14 · Available: [09](notes/2-second-order/09-constant-coefficients.md), [10](notes/2-second-order/10-wronskian.md), [11](notes/2-second-order/11-reduction-of-order.md), [12](notes/2-second-order/12-undetermined-coefficients.md), [13](notes/2-second-order/13-variation-of-parameters.md), [14](notes/2-second-order/14-spring-mass.md)*

**Part 3 · Laplace transforms.** The transform and its domain; inverse transforms with partial fractions; solving IVPs; step functions and piecewise forcing; impulse functions; convolution.
*Chapters 15–19 · Available: [15](notes/3-laplace/15-laplace-transform.md), [16](notes/3-laplace/16-inverse-transforms-ivps.md), [17](notes/3-laplace/17-step-functions.md), [18](notes/3-laplace/18-impulse-functions.md), [19](notes/3-laplace/19-convolution.md)*

**Part 4 · Power series solutions.** Convergence and radius; index shifting; recurrence relations; series solutions near ordinary points; lower bounds on the radius of convergence.
*Chapters 20–22 · Available: [20](notes/4-power-series/20-power-series.md), [21](notes/4-power-series/21-series-solutions.md), [22](notes/4-power-series/22-radius-of-convergence.md)*

**Part 5 · Systems.** Matrices and eigenvalues; real, complex, and repeated eigenvalues; generalized eigenvectors; phase portraits and stability; the matrix exponential.
*Chapters 23–29 · Available: [23](notes/5-systems/23-systems.md); others planned*

**Prerequisites.** Calculus I and II (especially integration by parts and partial fractions). Some matrix algebra helps for Part 5, and [Chapter 23](notes/5-systems/23-systems.md) reviews what's needed.

## Practice problems and solutions

| Chapter | Problems | Solutions |
|---|---|---|
| 01 · What an ODE is | [practice](practice/1-first-order/01-what-is-an-ode.md) | [solutions](solutions/1-first-order/01-what-is-an-ode.md) |
| 02 · Direction fields | [practice](practice/1-first-order/02-direction-fields.md) | [solutions](solutions/1-first-order/02-direction-fields.md) |
| 03 · Separable equations | [practice](practice/1-first-order/03-separable-equations.md) | [solutions](solutions/1-first-order/03-separable-equations.md) |
| 04 · Linear equations | [practice](practice/1-first-order/04-linear-equations.md) | [solutions](solutions/1-first-order/04-linear-equations.md) |
| 05 · Modeling | [practice](practice/1-first-order/05-modeling.md) | [solutions](solutions/1-first-order/05-modeling.md) |
| 06 · Existence and uniqueness | [practice](practice/1-first-order/06-existence-uniqueness.md) | [solutions](solutions/1-first-order/06-existence-uniqueness.md) |
| 07 · Autonomous equations | [practice](practice/1-first-order/07-autonomous-equations.md) | [solutions](solutions/1-first-order/07-autonomous-equations.md) |
| 08 · Exact equations | [practice](practice/1-first-order/08-exact-equations.md) | [solutions](solutions/1-first-order/08-exact-equations.md) |
| 09 · Constant-coefficient equations | [practice](practice/2-second-order/09-constant-coefficients.md) | [solutions](solutions/2-second-order/09-constant-coefficients.md) |
| 10 · The Wronskian and fundamental sets | [practice](practice/2-second-order/10-wronskian.md) | [solutions](solutions/2-second-order/10-wronskian.md) |
| 11 · Reduction of order | [practice](practice/2-second-order/11-reduction-of-order.md) | [solutions](solutions/2-second-order/11-reduction-of-order.md) |
| 12 · Undetermined coefficients | [practice](practice/2-second-order/12-undetermined-coefficients.md) | [solutions](solutions/2-second-order/12-undetermined-coefficients.md) |
| 13 · Variation of parameters | [practice](practice/2-second-order/13-variation-of-parameters.md) | [solutions](solutions/2-second-order/13-variation-of-parameters.md) |
| 14 · Spring–mass systems | [practice](practice/2-second-order/14-spring-mass.md) | [solutions](solutions/2-second-order/14-spring-mass.md) |
| 15 · The Laplace transform | [practice](practice/3-laplace/15-laplace-transform.md) | [solutions](solutions/3-laplace/15-laplace-transform.md) |
| 16 · Inverse transforms and IVPs | [practice](practice/3-laplace/16-inverse-transforms-ivps.md) | [solutions](solutions/3-laplace/16-inverse-transforms-ivps.md) |
| 17 · Step functions | [practice](practice/3-laplace/17-step-functions.md) | [solutions](solutions/3-laplace/17-step-functions.md) |
| 18 · Impulse functions | [practice](practice/3-laplace/18-impulse-functions.md) | [solutions](solutions/3-laplace/18-impulse-functions.md) |
| 19 · Convolution | [practice](practice/3-laplace/19-convolution.md) | [solutions](solutions/3-laplace/19-convolution.md) |
| 20 · Power series review | [practice](practice/4-power-series/20-power-series.md) | [solutions](solutions/4-power-series/20-power-series.md) |
| 21 · Series solutions near ordinary points | [practice](practice/4-power-series/21-series-solutions.md) | [solutions](solutions/4-power-series/21-series-solutions.md) |
| 22 · General solutions and the radius of convergence | [practice](practice/4-power-series/22-radius-of-convergence.md) | [solutions](solutions/4-power-series/22-radius-of-convergence.md) |
| 23 · Systems of ODEs and a matrix review | [practice](practice/5-systems/23-systems.md) | [solutions](solutions/5-systems/23-systems.md) |

All problems are original. Each has a stable ID (for example `P17.B3`), so you can point to it exactly when asking a question or reporting an error.

## Cheat sheets

*Planned.* One sheet per part, plus a method selector ("which technique do I use?"), a Laplace transform table with domains, and a phase-portrait reference. Each will come as Markdown and as a printable PDF in [cheat-sheets/](cheat-sheets/).

## Interactive tools

*Planned.* Browser-based tools hosted on GitHub Pages: no install, no account. See [interactive/README.md](interactive/README.md) for the list:

- direction field visualizer
- phase portrait generator
- eigenvalue and eigenvector visualizer
- spring–mass simulation
- power series convergence visualizer
- Laplace transform explorer
- method selector

## How the math is verified

Every worked example and practice answer has a matching check in [scripts/verify/](scripts/verify/), written with [SymPy](https://www.sympy.org). The checks confirm transforms and their domains, compare inverse transforms numerically, and substitute each IVP solution back into its equation on every interval, including the initial conditions and continuity at switch times.

Two more scripts keep the Markdown healthy:
- [scripts/lint_math.py](scripts/lint_math.py) catches math that GitHub would render incorrectly;
- [scripts/check_links.py](scripts/check_links.py) checks that every internal link and image resolves.

To run everything locally:

```sh
python -m pip install -r requirements.txt
python scripts/lint_math.py
python scripts/check_links.py
python -m pytest scripts/verify
```

## Repository layout

```text
notes/           chapters, grouped by part
practice/        problems, mirroring notes/
solutions/       full solutions, mirroring practice/
cheat-sheets/    quick-reference sheets (planned)
interactive/     browser tools for GitHub Pages (planned)
visualizations/  Python scripts that generate every figure
assets/figures/  generated figures used by the notes
scripts/         verification suite, math linter, link checker
templates/       starting points for new chapters and problem sets
```

## Contributing

Corrections, new problems, and clearer explanations are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [STYLE_GUIDE.md](STYLE_GUIDE.md) first. If you've found a mathematical error, please [open an erratum issue](https://github.com/TracyyT/diffeq-playbook/issues/new?template=erratum.md) with the chapter and problem ID.

## License

This repository uses two licenses:

- **Educational content** (notes, problems, solutions, cheat sheets, figures) is licensed under [CC BY 4.0](LICENSE-CONTENT.md). You may share and adapt it, including commercially, as long as you give credit.
- **Code** (interactive tools, scripts, figure generators) is licensed under the [MIT License](LICENSE).

[LICENSE-CONTENT.md](LICENSE-CONTENT.md) lists exactly which files fall under which license.
