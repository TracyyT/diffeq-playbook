r"""Check Markdown math against the rules in STYLE_GUIDE.md.

GitHub renders $...$ and ```math blocks with MathJax, but Markdown parsing
runs first and can eat backslashes and underscores. These rules keep math
rendering reliably:

  1. Display math goes in ```math fenced blocks, never $$ ... $$.
  2. Inline math that contains a backslash followed by punctuation
     (\{ \} \, \; \! \\ ...) or an asterisk (convolution) must use the
     $`...`$ form, since Markdown may read * as emphasis.
  3. Inline math must not start or end with a space.
  4. No \\newcommand (macros don't carry across blocks) and no align
     environments (use aligned inside a ```math block).
  5. Every inline $ must be paired on its line.

Usage: python scripts/lint_math.py [files...]   (default: all *.md)
Exits with status 1 if any problem is found.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "reference-materials", ".venv"}

FENCE = re.compile(r"^\s*(?:>\s*)*(```+|~~~+)(.*)$")
BACKTICK_MATH = re.compile(r"\$`[^`]*`\$")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
INLINE_MATH = re.compile(r"(?<![\\$])\$(?!\$)(.+?)(?<!\\)\$")
BACKSLASH_PUNCT = re.compile(r"\\[!-/:-@\[-`{-~]")


def markdown_files(args):
    if args:
        return [Path(a) for a in args]
    return sorted(
        p for p in ROOT.rglob("*.md") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)
    )


def lint(path):
    problems = []
    fence = None  # the marker that opened the current fence, e.g. "```"
    fence_is_math = False
    n = 0
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = FENCE.match(line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence, fence_is_math = marker, m.group(2).strip() == "math"
                continue
            if marker[0] == fence[0] and len(marker) >= len(fence) and not m.group(2).strip():
                fence = None
                continue
        in_fence = fence is not None
        if in_fence:
            if fence_is_math:
                if "\\newcommand" in line:
                    problems.append((n, "\\newcommand is not supported across blocks"))
                if re.search(r"\\begin\{align\*?\}", line):
                    problems.append((n, "use \\begin{aligned} instead of align"))
            continue

        rest = BACKTICK_MATH.sub("", line)
        rest = CODE_SPAN.sub("", rest)
        if "$$" in rest:
            problems.append((n, "use a ```math block instead of $$"))
            continue
        for mm in INLINE_MATH.finditer(rest):
            body = mm.group(1)
            if body != body.strip():
                problems.append((n, f"inline math has edge spaces: ${body}$"))
            if BACKSLASH_PUNCT.search(body) or "*" in body:
                problems.append((n, f"use $`...`$ for: ${body}$"))
            if "\\newcommand" in body:
                problems.append((n, "\\newcommand is not supported"))
        leftover = INLINE_MATH.sub("", rest).replace("\\$", "")
        if "$" in leftover:
            problems.append((n, "unpaired $ on this line"))
    if fence is not None:
        problems.append((n, "unclosed code fence"))
    return problems


def main():
    failed = False
    for path in markdown_files(sys.argv[1:]):
        for n, msg in lint(path):
            failed = True
            shown = path.resolve()
            shown = shown.relative_to(ROOT) if shown.is_relative_to(ROOT) else shown
            print(f"{shown}:{n}: {msg}")
    if failed:
        sys.exit(1)
    print("math lint: ok")


if __name__ == "__main__":
    main()
