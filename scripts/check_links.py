"""Check that every relative link and image in the Markdown files resolves.

Checks [text](path), ![alt](path), and <a href> / <img src> targets that
point inside the repository, including #heading anchors. External URLs are
not fetched.

Usage: python scripts/check_links.py
Exits with status 1 if any link is broken.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "reference-materials", ".venv", "templates"}  # templates hold placeholder links

MD_LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_LINK = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(?:>\s*)*(```+|~~~+)(.*)$")


def slugify(text):
    """Approximate GitHub's heading anchor rules."""
    text = re.sub(r"<[^>]+>", "", text)            # drop inline HTML
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # keep link text
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)          # drop punctuation
    return text.replace(" ", "-")


def outside_fences(path):
    """Yield (line number, line) for lines that are not inside code fences."""
    fence = None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = FENCE.match(line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not m.group(2).strip():
                fence = None
            continue
        if fence is None:
            yield n, line


def anchors(path):
    found, seen = set(), {}
    for _, line in outside_fences(path):
        m = HEADING.match(line)
        if m:
            slug = slugify(m.group(1))
            n = seen.get(slug, 0)
            found.add(slug if n == 0 else f"{slug}-{n}")
            seen[slug] = n + 1
    return found


def targets(path):
    for n, line in outside_fences(path):
        for regex in (MD_LINK, HTML_LINK):
            for m in regex.finditer(line):
                yield n, m.group(1)


def main():
    files = sorted(
        p for p in ROOT.rglob("*.md") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)
    )
    cache, broken = {}, []
    for path in files:
        for n, target in targets(path):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):  # http:, mailto:, ...
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / unquote(file_part)).resolve() if file_part else path
            where = f"{path.relative_to(ROOT)}:{n}"
            if not dest.exists():
                broken.append(f"{where}: missing {target}")
                continue
            if anchor and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors(dest)
                if anchor.lower() not in cache[dest]:
                    broken.append(f"{where}: no heading #{anchor} in {dest.relative_to(ROOT)}")
    for b in broken:
        print(b)
    if broken:
        sys.exit(1)
    print(f"links: ok ({len(files)} files)")


if __name__ == "__main__":
    main()
