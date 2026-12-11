# Contributing

Thanks for helping improve diffeq-playbook. Corrections are the most valuable contribution: a single wrong sign can cost a student an hour.

## Ways to help

- **Report an error.** Open an issue with the *Erratum* template. Include the file, the example or problem ID (like `P17.B3`), what's wrong, and what you think is right.
- **Improve an explanation.** If a step confused you, it probably confuses others. Small, focused edits are easiest to review.
- **Add practice problems.** Add them to the end of the right tier, with a full solution and a verification test.
- **Write a planned chapter.** Open an issue first so work isn't duplicated.

## Ground rules for content

1. **Original work only.** Don't copy text, examples, problems, or figures from textbooks, lecture notes, slides, homework, or exams, including with changed numbers. Use them to decide *what* to cover, then write your own explanation and invent your own problems.
2. **Verify every result.** Each worked example and solution needs a passing check in `scripts/verify/`. See [STYLE_GUIDE.md](STYLE_GUIDE.md#verification).
3. **Follow the style guide**, especially the rules for math in Markdown.
4. **Never include real exam questions**, from any course.

## Workflow

1. Fork the repository and create a branch.
2. Make your change. New chapters start from [templates/](templates/).
3. If you changed figures, regenerate them:

   ```sh
   python visualizations/ch17_step_functions.py   # one script per chapter
   ```

4. Run the checks:

   ```sh
   python -m pip install -r requirements.txt
   python scripts/lint_math.py
   python scripts/check_links.py
   python -m pytest scripts/verify
   ```

5. Preview the Markdown on GitHub (your fork's branch view) to confirm the math renders.
6. Open a pull request describing what changed and why.

## Licensing of contributions

By contributing, you agree that your content contributions are licensed under [CC BY 4.0](LICENSE-CONTENT.md) and your code contributions under the [MIT License](LICENSE), matching the rest of the repository.
