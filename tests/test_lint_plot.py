"""Plot Reel: the mechanical checks on a story analysis."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import lint_plot  # noqa: E402

FILLER_WORDS = " ".join(["word"] * 3600)

GOOD = f"""# **Five Names: A Story Analysis of Test (1968)**

*Test* is a film [1]. {FILLER_WORDS}

## **The Character Matrix**

| Character | Actor | Standing | Key trait | Purpose in the story |
| :- | :- | :- | :- | :- |
| **Julie** | Jeanne Moreau | Widow [1]. | Impassive [2]. | Protagonist. |

### **Julie**

Bamber calls her "more shocking than romanticised" [2].

## **Narrative Architecture**

```
PROLOGUE -- window
EPISODE 1: BLISS
```

### **Opening**

She boards a train [1].

## **The Ending**

She is arrested [1].

## **Thematic Dimensions**

Houston argued it [2].

## **Production**

| Item | Detail |
| :- | :- |
| **Budget** | $747,000 [1]. |

## **The Novel and How the Film Differs**

The novel came first [1].

## **Reception and Legacy**

Ebert praised it [1], 1940–1944.

## **What an Adapter Has to Work With**

**Strong material**

- Five targets [1].

**Thin or missing**

- How she learns the names [2].

**Open questions in the sources**

- Names [1][2].

#### **Works cited**

1. Test, Wikipedia, accessed December 9, 2026, [https://en.wikipedia.org/wiki/Test](https://en.wikipedia.org/wiki/Test)
2. Martyn Bamber, Test, Senses of Cinema, accessed December 9, 2026, [https://example.com/b](https://example.com/b)
"""


def _lint(text, name="Plot_Reel_Test.md"):
    return lint_plot.lint(text, Path(name))


def test_a_document_that_follows_the_template_passes():
    report = _lint(GOOD)
    assert report["errors"] == []
    assert report["warnings"] == []
    assert report["sources"] == 2


def test_box_office_is_an_error():
    report = _lint(GOOD.replace("| **Budget** | $747,000 [1]. |",
                                "| **Box office** | $9.6 million [1]. |"))
    assert any("box office" in e for e in report["errors"])
    report = _lint(GOOD.replace("Ebert praised it [1]", "France had 1,274,411 admissions [1]"))
    assert any("box office" in e for e in report["errors"])


def test_box_office_by_euphemism_is_an_error():
    for phrase in ("It was a major commercial success", "It was the studio's biggest hit",
                   "It was hugely profitable", "It became the top-grossing film of 1946"):
        report = _lint(GOOD.replace("Ebert praised it [1]", phrase + " [1]"))
        assert any("box office" in e for e in report["errors"]), phrase


def test_dashes_used_as_dashes_are_errors_but_number_ranges_are_not():
    assert _lint(GOOD)["errors"] == []  # 1940–1944 and the diagram's -- are fine
    report = _lint(GOOD.replace("She boards a train [1].", "She boards a train — alone [1]."))
    assert any("em dash" in e for e in report["errors"])
    report = _lint(GOOD.replace("She boards a train [1].", "She boards a train – alone [1]."))
    assert any("en dash" in e for e in report["errors"])
    report = _lint(GOOD.replace("She boards a train [1].", "She boards a train -- alone [1]."))
    assert any("hyphens" in e for e in report["errors"])


def test_long_quotes_and_repeat_quotes():
    long_quote = '"' + " ".join(["word"] * 15) + '"'
    report = _lint(GOOD.replace('"more shocking than romanticised"', long_quote))
    assert any("quote of 15 words" in e for e in report["errors"])
    report = _lint(GOOD.replace("Houston argued it [2].", 'Houston said "a lamb in wolf clothing" [2].'))
    assert any("[2] seems to supply 2 quotes" in w for w in report["warnings"])


def test_citations_must_match_works_cited():
    report = _lint(GOOD.replace("She is arrested [1].", "She is arrested [3]."))
    assert any("[3] is not in Works cited" in e for e in report["errors"])
    report = _lint(GOOD.replace("[2]", "[1]"))
    assert any("never cited: [2]" in e for e in report["errors"])
    report = _lint(GOOD.replace("accessed December 9, 2026, [https://example.com/b](https://example.com/b)", ""))
    assert any("[2] has no access date" in e for e in report["errors"])


def test_missing_and_misordered_sections():
    report = _lint(GOOD.replace("## **The Ending**", "## **Endings**"))
    assert "missing section: ## The Ending" in report["errors"]
    swapped = GOOD.replace("## **Production**", "## **TMP**").replace(
        "## **Thematic Dimensions**", "## **Production**").replace("## **TMP**", "## **Thematic Dimensions**")
    assert any("out of order" in e for e in _lint(swapped)["errors"])


def test_matrix_columns_diagram_and_adapter_parts():
    report = _lint(GOOD.replace("| Key trait |", "| Trait |"))
    assert any("Character Matrix columns" in e for e in report["errors"])
    report = _lint(GOOD.replace("```\nPROLOGUE -- window\nEPISODE 1: BLISS\n```", "No diagram."))
    assert any("ASCII diagram" in e for e in report["errors"])
    report = _lint(GOOD.replace("**Thin or missing**", "Thin"))
    assert any("**Thin or missing**" in e for e in report["errors"])


def test_novel_section_is_optional_but_placed():
    without = GOOD.replace("## **The Novel and How the Film Differs**\n\nThe novel came first [1].\n\n", "")
    assert _lint(without)["errors"] == []


def test_renamed_source_section_is_checked_and_placed():
    renamed = GOOD.replace("## **The Novel and How the Film Differs**", "## **The 1965 Film and How the Remake Differs**")
    assert _lint(renamed)["errors"] == []
    block = "## **The Novel and How the Film Differs**\n\nThe novel came first [1].\n\n"
    moved = GOOD.replace(block, "").replace("## **Reception and Legacy**",
                                           block.replace("The Novel", "The Play") + "## **Reception and Legacy**")
    assert _lint(moved)["errors"] == []
    misplaced = GOOD.replace(block, "").replace("## **Production**",
                                               block.replace("The Novel", "The Play") + "## **Production**")
    assert any("out of order" in e for e in _lint(misplaced)["errors"])


def test_quote_cited_later_in_its_paragraph_counts_against_that_source():
    text = GOOD.replace("Ebert praised it [1]",
                        'Ebert called it "a cold and clever machine". He also found it "far too long for its story" [1]')
    assert any("[1] seems to supply" in w for w in _lint(text)["warnings"])


def test_filler_word_count_and_file_name_warnings():
    report = _lint(GOOD.replace("She is arrested [1].", "It wasn't revenge, it was grief [1]."),
                   "Comprehensive Analysis.md")
    assert any("it wasn't X" in w for w in report["warnings"])
    assert any("Plot_Reel_<Title>.md" in w for w in report["warnings"])
    short = _lint(GOOD.replace(FILLER_WORDS, "Short."))
    assert any("words before Works cited" in w for w in short["warnings"])


def test_cli_exit_codes(tmp_path, capsys):
    good = tmp_path / "Plot_Reel_Test.md"
    good.write_text(GOOD, encoding="utf-8")
    assert lint_plot.main([str(good)]) == 0
    bad = tmp_path / "Plot_Reel_Bad.md"
    bad.write_text(GOOD.replace("## **The Ending**", ""), encoding="utf-8")
    assert lint_plot.main([str(bad)]) == 1
    assert lint_plot.main([str(tmp_path / "missing.md")]) == 2
