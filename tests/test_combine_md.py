"""Output Reel: several Markdown documents become one with a table of contents."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import combine_md  # noqa: E402

DOC_A = """# **Five Names: A Story Analysis of Test (1968)**

Intro [1].

## **The Character Matrix**

```
# not a heading
EPISODE 1
```

#### **Works cited**

1. Source, accessed December 9, 2026, https://example.com
"""

DOC_B = """# Gilda Analysis

## The Character Matrix

Text [1].
"""


def _write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_chapters_contents_and_demoted_headings(tmp_path):
    a = _write(tmp_path, "a.md", DOC_A)
    b = _write(tmp_path, "b.md", DOC_B)
    out = combine_md.combine("Archive", [a, b], intro="Two analyses.")
    lines = out.splitlines()
    assert lines[0] == "# Archive"
    assert "Two analyses." in lines
    assert "1. [Five Names: A Story Analysis of Test (1968)](#five-names-a-story-analysis-of-test-1968)" in lines
    assert "2. [Gilda Analysis](#gilda-analysis)" in lines
    assert "## Five Names: A Story Analysis of Test (1968)" in lines
    assert "### **The Character Matrix**" in lines
    assert "##### **Works cited**" in lines
    # Code blocks are left alone.
    assert "# not a heading" in lines
    # Each chapter keeps its own citations.
    assert "1. Source, accessed December 9, 2026, https://example.com" in lines


def test_anchor_collisions_get_suffixes(tmp_path):
    a = _write(tmp_path, "a.md", "# Same\n\n## Same\n")
    b = _write(tmp_path, "b.md", "# Same\n")
    out = combine_md.combine("Book", [a, b])
    assert "1. [Same](#same)" in out
    assert "2. [Same](#same-2)" in out


def test_appendix_text_is_fenced(tmp_path):
    a = _write(tmp_path, "a.md", DOC_B)
    t = _write(tmp_path, "transcript.txt", "[0:01] # hello\n")
    out = combine_md.combine("Book", [a], appendices=[t])
    assert "## Appendix: transcript" in out
    assert "```text\n[0:01] # hello\n```" in out


def test_cli_refuses_to_overwrite_a_source(tmp_path, capsys):
    a = _write(tmp_path, "a.md", DOC_B)
    assert combine_md.main([str(a), "--title", "T", "--out", str(a)]) == 1
    assert combine_md.main([str(a), "--title", "T", "--out", str(tmp_path / "missing" / "c.md")]) == 0
    assert (tmp_path / "missing" / "c.md").is_file()
