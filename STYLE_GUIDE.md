# Style Guide

These conventions keep chapters consistent and make sure the math renders correctly on GitHub.

## Voice

- Write for a student seeing the topic for the first time. Plain words beat formal ones.
- Explain *why* a step works, not just what it is.
- Show the algebra that lectures usually skip: completing the square, splitting a numerator, expanding a shifted function, every partial-fraction coefficient.
- Keep sentences short. Prefer "you" to "we" or "one".
- Skip filler ("It is important to note that...", "In this section we will..."). Start with the content.
- Use emphasis sparingly. Bold marks a term the first time it's defined, or a key phrase in a rule.

## Notation

| Thing | Write | Notes |
|---|---|---|
| Independent variable | $t$ | Use $x$ for power-series chapters (Part 4) |
| Derivatives | $y'$, $y''$ | Use $\dfrac{dy}{dt}$ when the variable needs to be explicit |
| Laplace transform | $`\mathcal{L}\{f(t)\} = F(s)`$ | Inverse: $`\mathcal{L}^{-1}\{F(s)\}`$ |
| Unit step | $u_c(t)$ | Mention $H(t-c)$ once as an alternative name |
| Dirac delta | $\delta(t - c)$ | |
| Vectors and matrices | $\mathbf{x}$, $\mathbf{A}$ | Bold, as in most textbooks |
| Arbitrary constants | $C$, or $c_1, c_2$ | Say "where $c_1, c_2$ are arbitrary constants" |
| Domain of a transform | "$s > a$" | Required on every forward transform |

Name theorems by what they do ("the t-shift rule") and mention common alternative names once.

## Math in Markdown

GitHub renders math with MathJax, but the Markdown parser runs first and can strip backslashes. Follow these rules; `scripts/lint_math.py` enforces them.

1. **Display math** goes in a fenced block:

   ````markdown
   ```math
   \mathcal{L}\{u_c(t)\} = \frac{e^{-cs}}{s}
   ```
   ````

   Never use `$$ ... $$`.

2. **Inline math** uses `$...$`. If it contains a backslash followed by punctuation, such as `\{`, `\}`, `\,`, or `\\`, or an asterisk (as in the convolution $`f * g`$), use the backtick form `` $`...`$ `` instead:

   ```markdown
   The transform $`\mathcal{L}\{u_c\}`$ is valid for $s > 0$.
   ```

3. **No math in headings.** It breaks the anchor links. Write "The t-shift rule", not "The $t$-shift rule".
4. **Multi-line equations** use `\begin{aligned}` inside a math block. `align` is not supported.
5. **No `\newcommand`.** Macros don't carry over between blocks.
6. **Don't use `|` inside math in tables.** Use `\lvert x \rvert` for absolute values there.

## Chapter structure

Start every chapter from [templates/chapter.md](templates/chapter.md). The sections, in order:

1. Header: part, prerequisites, learning objectives
2. The idea in one paragraph
3. When to use it
4. Numbered content sections, each with definitions, the method, why it works, and worked examples
5. Common mistakes
6. Special cases worth knowing
7. Exam strategy
8. Summary
9. Links to practice and solutions

Worked examples are numbered `Example <chapter>.<n>` and end with a check: initial conditions, continuity, long-run behavior, or substitution.

## Callouts

Use GitHub's alert syntax, at most a few per chapter:

- `> [!IMPORTANT]` for a theorem or rule statement
- `> [!WARNING]` for a specific, common wrong answer
- `> [!TIP]` for a shortcut
- `> [!NOTE]` for a side remark

## Practice problems

- Every problem is original. Don't copy problems from textbooks, homework, or exams, even with the numbers changed.
- IDs are `P<chapter>.<tier><n>`, for example `P17.B3`. Never renumber a published problem; add new ones at the end of a tier.
- Tiers: **A** warm-up, **B** core, **C** exam-style, **D** challenge or spot-the-error.
- Hints go in `<details>` blocks in the practice file. Solutions go in the mirrored file under `solutions/`, with a short answer key first.

## Figures

- Generate every figure with a script in `visualizations/` and save it as SVG in `assets/figures/`, named `chNN-description.svg`.
- Use the shared style in `visualizations/style.py`: one accent color (blue), one comparison color (orange), and a white background so figures read in dark mode.
- Never rely on color alone. Pair the comparison color with a dashed line or a direct label.
- Every image needs alt text that describes what the figure *shows*, not just its title.
- Open dots mark excluded endpoints; filled dots mark included ones.

## Verification

Each chapter has `scripts/verify/test_chNN_<topic>.py`, with one test per worked example and per practice problem, named to match (`test_example_17_3`, `test_B4`). A chapter isn't done until its tests pass and fail when an answer is deliberately broken.
