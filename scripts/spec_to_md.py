#!/usr/bin/env python3
"""Write an Analysis or Breakdown spec as a Markdown document.

Markdown is Review-Master's default format. The Analysis and Breakdown reels
write a JSON spec (the same one `build-docx.js` builds Word from); this script
turns it into Markdown, and copies every frame it shows into a folder next to
the document, so the document still works after the working files are
cleaned up.

    spec_to_md.py --spec /abs/spec.json --out /abs/Some_Video_analysis.md

Frames go to `<document name>_frames/` beside the .md and are linked by
relative path. Approved appendices in the spec (contact sheets, transcripts)
are included the same way.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path


def _time(frame: dict) -> str:
    text = str(frame.get("timestamp_formatted") or "").strip()
    if re.fullmatch(r"\d{1,2}(:\d{2}){1,2}", text):
        return re.sub(r"^0(\d)", r"\1", text)
    seconds = frame.get("timestamp_seconds")
    if isinstance(seconds, (int, float)) and seconds >= 0:
        whole = int(seconds)
        h, m, s = whole // 3600, (whole % 3600) // 60, whole % 60
        return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"
    return ""


def _paragraphs(text: str) -> list[str]:
    blocks = [b.strip() for b in re.split(r"\n\s*\n", str(text or "")) if b.strip()]
    out: list[str] = []
    for block in blocks:
        out += [block, ""]
    return out


class FrameCopier:
    """Copy images next to the document under unique names."""

    def __init__(self, out: Path):
        self.folder = out.parent / f"{out.stem}_frames"
        self.used: set[str] = set()

    def copy(self, source: str, label: str) -> str:
        src = Path(source)
        if not src.is_file():
            raise SystemExit(f"missing image: {source}")
        base = re.sub(r"[^A-Za-z0-9_]+", "_", label).strip("_") or "frame"
        name = f"{base}{src.suffix.lower() or '.jpg'}"
        n = 2
        while name in self.used:
            name = f"{base}_{n}{src.suffix.lower() or '.jpg'}"
            n += 1
        self.used.add(name)
        self.folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, self.folder / name)
        return f"{self.folder.name}/{name}"


def render(spec: dict, out: Path) -> str:
    if not spec.get("title"):
        raise SystemExit("spec.title is required")
    videos = spec.get("videos") or []
    if not videos:
        raise SystemExit("spec.videos must be a non-empty list")
    copier = FrameCopier(out)
    show_times = spec.get("show_timestamps") is not False
    lines: list[str] = [f"# **{spec['title']}**", ""]
    if spec.get("subtitle"):
        lines += [f"*{spec['subtitle']}*", ""]

    for vi, video in enumerate(videos, start=1):
        if video.get("title"):
            lines += [f"## {video['title']}", ""]
        if video.get("source"):
            lines += [f"**Source:** {video['source']}", ""]
        if video.get("meta"):
            lines += [f"*{video['meta']}*", ""]
        for section in video.get("sections") or []:
            if section.get("heading"):
                lines += [f"### {section['heading']}", ""]
            lines += _paragraphs(section.get("body", ""))
            for frame in section.get("frames") or []:
                if not frame or not frame.get("path"):
                    continue
                time = _time(frame) if show_times else ""
                caption = str(frame.get("caption") or "").strip()
                alt = (frame.get("alt") or caption or "video frame").replace("]", ")").replace("[", "(")
                link = copier.copy(frame["path"], f"v{vi}_{time.replace(':', '_') or 'frame'}")
                lines += [f"![{alt}]({link})", ""]
                label = " ".join(p for p in [f"**{time}**" if time else "", f"*{caption}*" if caption else ""] if p)
                if label:
                    lines += [label, ""]

    if spec.get("observations"):
        lines += ["## Observations Across Videos", ""] + _paragraphs(spec["observations"])

    sheets = [s for s in spec.get("appendix_contact_sheets") or [] if s and s.get("path")]
    if sheets:
        lines += ["## Contact Sheet Appendix", "",
                  "Each grid is a chronological overview of the extracted frames for a video or chunk.", ""]
        for i, sheet in enumerate(sheets, start=1):
            if sheet.get("heading"):
                lines += [f"### {sheet['heading']}", ""]
            alt = sheet.get("alt") or sheet.get("caption") or "contact sheet"
            lines += [f"![{alt}]({copier.copy(sheet['path'], f'contact_sheet_{i}')})", ""]
            if sheet.get("caption"):
                lines += [f"*{sheet['caption']}*", ""]

    transcripts = [t for t in spec.get("appendix_transcript") or [] if t]
    if transcripts:
        lines += ["## Transcript Appendix", ""]
        for entry in transcripts:
            if entry.get("heading"):
                lines += [f"### {entry['heading']}", ""]
            if entry.get("path"):
                text = Path(entry["path"]).read_text(encoding="utf-8")
            elif entry.get("lines"):
                text = "\n".join(str(x) for x in entry["lines"])
            else:
                text = str(entry.get("text") or "")
            lines += ["```text", text.rstrip("\n"), "```", ""]

    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="spec_to_md.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--spec", required=True, type=Path, help="the Analysis or Breakdown spec.json")
    ap.add_argument("--out", required=True, type=Path, help="absolute path of the .md to write")
    args = ap.parse_args(argv)
    if not args.out.is_absolute():
        print("--out must be an absolute path", file=sys.stderr)
        return 2
    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    text = render(spec, args.out)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
