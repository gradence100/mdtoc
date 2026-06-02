# mdtoc

A lightweight Markdown table of contents generator — zero external dependencies, just Python 3 standard library.

Extracts headings (`#` through `######`) from Markdown files and generates clickable GitHub-style anchor links. Supports CJK (Chinese, Japanese, Korean) headings.

## Installation

```bash
# Install from local source (recommended)
pip install .

# Then use anywhere:
mdtoc README.md
```

Or run directly without installation:

```bash
python3 mdtoc.py README.md
```

Requires **Python 3.8 or higher**.

## Usage

```bash
# Print table of contents to stdout
mdtoc README.md

# Process multiple files
mdtoc doc1.md doc2.md doc3.md

# Insert TOC in-place (between <!-- toc --> and <!-- /toc --> markers)
mdtoc -i README.md

# Filter by heading level range
mdtoc --min-level 2 --max-level 3 README.md

# Show version
mdtoc --version
```

## Features

- Extracts headings (# through ######)
- Generates clickable GitHub-style anchor links
- Supports CJK (Chinese, Japanese, Korean) headings
- --in-place mode inserts/updates TOC between <!-- toc --> and <!-- /toc --> markers
- --min-level / --max-level to filter heading levels
- Handles multiple files
- Skips TOC markers when extracting headings
- Zero external dependencies
- Table output aligns with indentation based on heading depth

## Testing

Run tests with pytest:

```bash
python3 -m pytest test_mdtoc.py -v
```

All 16 tests should pass:

```
test_mdtoc.py::TestSlugify::test_ascii PASSED
test_mdtoc.py::TestSlugify::test_special_chars PASSED
test_mdtoc.py::TestSlugify::test_cjk PASSED
test_mdtoc.py::TestSlugify::test_mixed PASSED
test_mdtoc.py::TestSlugify::test_dashes_collapsed PASSED
test_mdtoc.py::TestSlugify::test_trailing_dashes_stripped PASSED
test_mdtoc.py::TestExtractHeadings::test_basic PASSED
test_mdtoc.py::TestExtractHeadings::test_skips_toc_markers PASSED
test_mdtoc.py::TestExtractHeadings::test_min_level PASSED
test_mdtoc.py::TestExtractHeadings::test_max_level PASSED
test_mdtoc.py::TestExtractHeadings::test_empty PASSED
test_mdtoc.py::TestExtractHeadings::test_no_headings PASSED
test_mdtoc.py::TestRenderToc::test_basic_indentation PASSED
test_mdtoc.py::TestRenderToc::test_empty PASSED
test_mdtoc.py::TestGenerateToc::test_stdout PASSED
test_mdtoc.py::TestGenerateToc::test_no_headings_returns_error PASSED
```

## License

MIT
