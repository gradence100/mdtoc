#!/usr/bin/env python3
"""mdtoc - generate a table of contents from Markdown files.

Features:
- Extracts headings (# through ######)
- Generates clickable GitHub-style anchor links
- Supports CJK (Chinese, Japanese, Korean) headings
- --in-place mode inserts/updates TOC between <!-- toc --> and <!-- /toc --> markers
- --min-level / --max-level filtering for heading level range
- Zero external dependencies - pure Python 3 standard library
"""

import argparse
import re
import sys
from pathlib import Path

__version__ = "0.2.0"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)", re.MULTILINE)
TOC_BEGIN = "<!-- toc -->"
TOC_END = "<!-- /toc -->"


def slugify(text):
    """Convert heading text to a GitHub-style anchor slug."""
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\u4e00-\u9fff\- ]", "", s)
    s = s.replace(" ", "-")
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def extract_headings(text, min_level=1, max_level=6):
    """Extract headings within the given level range."""
    headings = []
    for m in HEADING_RE.finditer(text):
        level = len(m.group(1))
        if level < min_level or level > max_level:
            continue
        title = m.group(2).strip()
        if title == "toc" or title == "/toc":
            continue
        slug = slugify(title)
        headings.append((level, title, slug))
    return headings


def render_toc(headings, base=2):
    """Render a list of headings as a Markdown TOC."""
    if not headings:
        return ""
    ml = min(h[0] for h in headings)
    result = []
    for lv, t, s in headings:
        indent = " " * base * (lv - ml)
        result.append(f"{indent}- [{t}](#{s})")
    return "\n".join(result) + "\n"


def inject_toc(text, toc):
    """Replace existing TOC markers with new TOC content."""
    pat = re.compile(re.escape(TOC_BEGIN) + r"\s*.*?\s*" + re.escape(TOC_END), re.DOTALL)
    return pat.sub(f"{TOC_BEGIN}\n{toc}\n{TOC_END}", text)


def generate_toc(path, in_place=False, min_level=1, max_level=6):
    """Generate TOC for a markdown file, optionally updating in place."""
    text = path.read_text(encoding="utf-8")
    headings = extract_headings(text, min_level, max_level)
    if not headings:
        print(f"mdtoc: no headings in {path}", file=sys.stderr)
        return 1
    toc = render_toc(headings)
    if in_place:
        if TOC_BEGIN in text and TOC_END in text:
            text = inject_toc(text, toc)
        else:
            text = text.rstrip("\n") + f"\n\n{TOC_BEGIN}\n{toc}{TOC_END}\n"
        path.write_text(text, encoding="utf-8")
        print(f"mdtoc: updated {path}", file=sys.stderr, flush=True)
    else:
        print(toc, end="")
    return 0


def main():
    p = argparse.ArgumentParser(
        prog="mdtoc",
        description="Generate a table of contents from Markdown files.",
        epilog="Zero external dependencies - pure Python 3 standard library."
    )
    p.add_argument("files", nargs="+", help="Markdown files to process")
    p.add_argument("-i", "--in-place", action="store_true",
                   help="update file in place (between <!-- toc --> markers)")
    p.add_argument("--min-level", type=int, default=1, metavar="N",
                   help="minimum heading level to include (default: 1)")
    p.add_argument("--max-level", type=int, default=6, metavar="N",
                   help="maximum heading level to include (default: 6)")
    p.add_argument("-v", "--version", action="version",
                   version=f"%(prog)s {__version__}",
                   help="print version and exit")
    args = p.parse_args()
    if args.min_level < 1 or args.max_level > 6 or args.min_level > args.max_level:
        print("mdtoc: error: --min-level and --max-level must be between 1 and 6, min <= max",
              file=sys.stderr)
        sys.exit(1)
    ec = 0
    for f in args.files:
        path = Path(f)
        if not path.is_file():
            print(f"mdtoc: error: {f} is not a file", file=sys.stderr)
            ec = 1
            continue
        ec |= generate_toc(path, args.in_place, args.min_level, args.max_level)
    sys.exit(ec)


if __name__ == "__main__":
    main()
