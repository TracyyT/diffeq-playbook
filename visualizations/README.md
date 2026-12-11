# Visualizations

Scripts that generate every figure in `assets/figures/`. Regenerate a chapter's figures from the repository root:

```sh
python -m pip install -r requirements.txt
python visualizations/ch17_step_functions.py
```

The output is deterministic: running a script twice without changes produces identical files, so diffs only show real changes.

`direction_field.py` is a standalone tool for students: it plots the direction field of any $y' = f(t, y)$ with optional solution curves. See [Chapter 02](../notes/1-first-order/02-direction-fields.md#25-plotting-with-python) for how to use it.

`style.py` holds the shared look (colors, line weights, how jump discontinuities are drawn). See the Figures section of [STYLE_GUIDE.md](../STYLE_GUIDE.md#figures).

These scripts are licensed under the [MIT License](../LICENSE). The figures they produce are licensed under [CC BY 4.0](../LICENSE-CONTENT.md).
