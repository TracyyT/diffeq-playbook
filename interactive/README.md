# Interactive Tools

*Status: planned.* Nothing here is built yet.

These will be small browser tools, published with GitHub Pages. They'll run entirely in your browser: no install, no account, no tracking.

| Tool | What it will do | Supports |
|---|---|---|
| Direction field visualizer | Type $y' = f(t, y)$, see the slope field, click to draw solution curves | Chapters 02, 07 |
| Phase portrait generator | Enter a 2×2 matrix, see trajectories, eigenvector lines, and the classification | Chapters 25–28 |
| Eigenvalue and eigenvector visualizer | Drag a vector and watch how the matrix acts on it; eigenvectors stay on their line | Chapter 24 |
| Spring–mass simulation | Set mass, damping, and stiffness; watch the motion next to its graph | Chapter 14 |
| Power series convergence visualizer | Compare partial sums with the true solution inside and outside the radius of convergence | Chapters 20–22 |
| Laplace transform explorer | Build piecewise inputs from step and impulse functions; see the transform and the response | Chapters 15–19 |
| Method selector | Answer a few questions about your equation and get pointed to the right method and chapter | All |

## Planned approach

- Plain HTML, CSS, and JavaScript modules, with no build step, so anyone can open a file and edit it.
- One folder per tool under `interactive/tools/`, sharing a small numerical solver and plotting helper.
- Math typeset with KaTeX, served from this repository rather than a third-party CDN.
- Keyboard accessible, readable at 200% zoom, and usable in light and dark modes.

The tools are licensed under the [MIT License](../LICENSE).
