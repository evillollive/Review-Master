"""Output Reel: an Analysis spec becomes a Markdown document with its frames beside it."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import spec_to_md  # noqa: E402


def _spec(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    frame = work / "frame_0001.jpg"
    frame.write_bytes(b"\xff\xd8\xff\xd9")
    sheet = work / "contact_sheet.jpg"
    sheet.write_bytes(b"\xff\xd8\xff\xd9")
    transcript = work / "transcript.txt"
    transcript.write_text("[00:01] hello\n")
    return {
        "out": str(tmp_path / "out" / "clip-analysis.docx"),
        "title": "Video Analysis",
        "subtitle": "Content summary",
        "videos": [{
            "title": "Clip",
            "source": "https://youtu.be/abc",
            "meta": "Uploader · 3:00",
            "sections": [{
                "heading": "Opening (0:00 to 0:18)",
                "body": "First paragraph.\n\nSecond paragraph.",
                "frames": [
                    {"path": str(frame), "caption": "A title card.", "timestamp_formatted": "00:19"},
                    {"path": str(frame), "caption": "Same frame again.", "timestamp_seconds": 3725.0},
                ],
            }],
        }],
        "observations": "Shared structure.",
        "appendix_contact_sheets": [{"path": str(sheet), "heading": "Chunk 1", "caption": "Overview."}],
        "appendix_transcript": [{"heading": "Clip", "path": str(transcript)}],
    }, work


def test_markdown_document_with_copied_frames(tmp_path):
    spec, work = _spec(tmp_path)
    out = tmp_path / "out" / "clip-analysis.md"
    text = spec_to_md.render(spec, out)
    assert text.startswith("# **Video Analysis**\n\n*Content summary*")
    assert "**Source:** https://youtu.be/abc" in text
    assert "### Opening (0:00 to 0:18)" in text
    assert "First paragraph.\n\nSecond paragraph." in text
    assert "![A title card.](clip-analysis_frames/v1_0_19.jpg)" in text
    assert "**0:19** *A title card.*" in text
    assert "(clip-analysis_frames/v1_1_02_05.jpg)" in text
    assert "## Observations Across Videos" in text
    assert "## Contact Sheet Appendix" in text
    assert "```text\n[00:01] hello\n```" in text
    frames = sorted(p.name for p in (tmp_path / "out" / "clip-analysis_frames").iterdir())
    assert frames == ["contact_sheet_1.jpg", "v1_0_19.jpg", "v1_1_02_05.jpg"]
    # The document survives cleanup of the working folder.
    for f in work.iterdir():
        f.unlink()
    assert (tmp_path / "out" / "clip-analysis_frames" / "v1_0_19.jpg").is_file()


def test_repeated_times_get_unique_names(tmp_path):
    spec, _ = _spec(tmp_path)
    frames = spec["videos"][0]["sections"][0]["frames"]
    frames[1] = dict(frames[0])
    text = spec_to_md.render(spec, tmp_path / "out" / "a.md")
    assert "a_frames/v1_0_19.jpg" in text and "a_frames/v1_0_19_2.jpg" in text


def test_missing_frame_and_cli(tmp_path, capsys):
    spec, work = _spec(tmp_path)
    path = tmp_path / "spec.json"
    path.write_text(json.dumps(spec))
    assert spec_to_md.main(["--spec", str(path), "--out", str(tmp_path / "doc.md")]) == 0
    assert spec_to_md.main(["--spec", str(path), "--out", "relative.md"]) == 2
    (work / "frame_0001.jpg").unlink()
    with pytest.raises(SystemExit):
        spec_to_md.main(["--spec", str(path), "--out", str(tmp_path / "doc2.md")])
