"""Tests for mdtoc - Markdown table of contents generator."""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from mdtoc import slugify, extract_headings, render_toc, generate_toc


class TestSlugify:
    def test_ascii(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Special !@#") == "special"

    def test_cjk(self):
        assert slugify("实验简报") == "实验简报"

    def test_mixed(self):
        r = slugify("已提交到 git 的")
        assert "git" in r

    def test_dashes_collapsed(self):
        assert slugify("a -- b") == "a-b"

    def test_trailing_dashes_stripped(self):
        assert slugify("-hello-") == "hello"


class TestExtractHeadings:
    def test_basic(self):
        md = "# A\n## B\n### C\n"
        h = extract_headings(md)
        assert len(h) == 3
        assert h[0] == (1, "A", "a")
        assert h[1] == (2, "B", "b")

    def test_skips_toc_markers(self):
        md = "# X\n<!-- toc -->\n<!-- /toc -->\n## Y\n"
        h = extract_headings(md)
        assert len(h) == 2

    def test_min_level(self):
        md = "# A\n## B\n### C\n"
        h = extract_headings(md, min_level=2)
        assert len(h) == 2
        assert h[0][1] == "B"

    def test_max_level(self):
        md = "# A\n## B\n### C\n"
        h = extract_headings(md, max_level=2)
        assert len(h) == 2
        assert h[0][1] == "A"

    def test_empty(self):
        assert extract_headings("") == []

    def test_no_headings(self):
        assert extract_headings("just text\n") == []


class TestRenderToc:
    def test_basic_indentation(self):
        h = [(1, "T", "t"), (2, "S", "s")]
        t = render_toc(h)
        assert "- [T]" in t
        assert "  - [S]" in t

    def test_empty(self):
        assert render_toc([]) == ""


class TestGenerateToc:
    def test_stdout(self):
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False)
        f.write("# Hello\n")
        f.close()
        P = type("P", (), {"read_text": lambda s, encoding=None: open(f.name).read(), "__str__": lambda s: f.name})()
        rc = generate_toc(P)
        assert rc == 0
        os.unlink(f.name)

    def test_no_headings_returns_error(self):
        f = tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False)
        f.write("just text\n")
        f.close()
        P = type("P", (), {"read_text": lambda s, encoding=None: open(f.name).read(), "__str__": lambda s: f.name})()
        rc = generate_toc(P)
        assert rc == 1
        os.unlink(f.name)