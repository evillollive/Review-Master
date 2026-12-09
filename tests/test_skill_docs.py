"""Guards for SKILL.md, its reels and its reference files.

The skill is public: its instructions must not assume one agent, machine or
storage service. SKILL.md is a short router; every reel and reference file it
points at must exist, and every one that exists must be linked from SKILL.md
directly (one level deep).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
REFERENCES = sorted((ROOT / "references").glob("*.md"))
REELS = sorted((ROOT / "reels").glob("*.md"))
REEL_NAMES = ["captions", "download", "analysis", "breakdown", "plot", "output"]

# Wording tied to one product or one person's setup.
ENVIRONMENT_SPECIFIC = ["Cowork", "device_bash", "computer://", "Desktop Commander", "session outputs",
                        "Story Analysis Archive", "/Users/", "Claude/Projects", "GitHub Films"]


def _body(text: str) -> str:
    """Drop YAML frontmatter, whose keys are agent-specific by design."""
    return text.split("---", 2)[2] if text.startswith("---") else text


def _frontmatter(key: str) -> str:
    front = SKILL.split("---", 2)[1]
    match = re.search(rf"^{key}:\s*(>-\n(?:  .*\n?)+|.*)$", front, re.MULTILINE)
    assert match, f"frontmatter has no {key}"
    value = match.group(1)
    if value.startswith(">-"):
        value = " ".join(line.strip() for line in value.splitlines()[1:])
    return value.strip()


def test_name_and_description():
    assert _frontmatter("name") == "review-master"
    description = _frontmatter("description")
    assert len(description) <= 1024, f"description is {len(description)} characters"
    for phrase in ["Review-Master reels", '"reels"', '"help"', "what can Review-Master do"]:
        assert phrase in description, f"description lacks trigger {phrase}"
    assert "<" not in description and ">" not in description


def test_router_stays_short():
    assert len(SKILL.splitlines()) < 500, "SKILL.md must stay under 500 lines"
    assert len(SKILL.encode("utf-8")) < 16_000, "SKILL.md is a router; move detail into reels/"


def test_every_reel_exists_and_is_linked():
    assert [p.stem for p in REELS] == sorted(REEL_NAMES)
    for name in REEL_NAMES:
        assert f"`reels/{name}.md`" in SKILL, f"reels/{name}.md is not linked from SKILL.md"


def test_menu_lists_every_reel_but_output():
    for line in ["**Captions:** subtitles or a transcript",
                 "**Download:** a video or audio copy",
                 "**Analysis:** a report on a video (general, content summary or reference review)",
                 "**Breakdown:** how a video was made, or a playbook from several",
                 "**Plot:** a full story analysis of a film, book or series"]:
        assert line in SKILL, f"menu line missing: {line}"


def test_reference_files_named_anywhere_exist():
    texts = [SKILL] + [p.read_text(encoding="utf-8") for p in REELS]
    named = set()
    for text in texts:
        named |= set(re.findall(r"`(?:references/)?([a-z-]+\.md)`", text))
    named -= {"caption_guide.md"} | {f"{n}.md" for n in REEL_NAMES}
    assert named, "SKILL.md should point at its reference files"
    for name in named:
        assert (ROOT / "references" / name).is_file(), f"missing references/{name}"


def test_every_reference_file_is_listed_in_skill():
    for path in REFERENCES:
        assert f"`{path.name}`" in SKILL, f"{path.name} is not listed in SKILL.md"


def test_reels_named_in_files_exist():
    for path in REELS + REFERENCES + [ROOT / "SKILL.md"]:
        for name in re.findall(r"`reels/([a-z-]+)\.md`", path.read_text(encoding="utf-8")):
            assert (ROOT / "reels" / f"{name}.md").is_file(), f"{path.name} links missing reels/{name}.md"


def test_scripts_named_in_instructions_exist():
    for path in REELS + REFERENCES + [ROOT / "SKILL.md"]:
        for name in re.findall(r"scripts/([A-Za-z0-9_-]+\.(?:py|js))", path.read_text(encoding="utf-8")):
            assert (ROOT / "scripts" / name).is_file(), f"{path.name} names missing scripts/{name}"


def test_long_reels_have_contents_lines():
    for path in REELS:
        text = path.read_text(encoding="utf-8")
        if len(text.splitlines()) > 100:
            assert "Contents:" in text, f"{path.name} is over 100 lines and needs a Contents line"


def test_every_reel_hands_off_or_is_output():
    for path in REELS:
        text = path.read_text(encoding="utf-8")
        if path.stem == "output":
            assert "Type **Review-Master reels** to see what else it can do." in text
        else:
            assert "Output Reel" in text, f"{path.name} does not hand off to the Output Reel"


def test_instructions_are_environment_neutral():
    texts = {"SKILL.md": _body(SKILL)}
    texts.update({p.name: p.read_text(encoding="utf-8") for p in REFERENCES + REELS})
    for name, text in texts.items():
        for term in ENVIRONMENT_SPECIFIC:
            assert term not in text, f"{name} mentions {term!r}"
        if name not in {p.name for p in REFERENCES}:
            assert "Dropbox" not in text, f"{name} must not assume a storage service"


def test_no_dashes_in_instructions():
    for path in REELS + REFERENCES + [ROOT / "SKILL.md"]:
        text = path.read_text(encoding="utf-8")
        assert "—" not in text, f"{path.name} has an em dash"
