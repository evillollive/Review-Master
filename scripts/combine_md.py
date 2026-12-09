#!/usr/bin/env python3
"""Combine several Markdown documents into one, with a table of contents.

Used by the Output Reel, for example to turn a folder of Plot Reel analyses
into one compendium, or a Breakdown playbook plus its source analyses into one
document. Each source document becomes a chapter: its first heading is the
chapter title, its other headings move down one level, and everything else
(tables, code blocks, numbered works cited) is kept as written. Citations stay
inside their own chapter, so [3] in one chapter still points at that chapter's
works cited.

    combine_md.py --title "Story Analysis Archive" --out /abs/Compendium.md \\
        /abs/Plot_Reel_Laura.md /abs/Plot_Reel_Gilda.md
    combine_md.py ... --intro "Four analyses from the archive." \\
        --appendix /abs/transcript.txt
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")


def plain(text: str) -> str:
    """Heading text without Markdown emphasis or link syntax."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(\*\*|__|\*|_|`)", "", text)
    return text.strip()


def slug(text: str, seen: dict[str, int]) -> str:
    """GitHub-style anchor for a heading, unique within the document."""
    base = re.sub(r"[^\w\- ]", "", plain(text).lower(), flags=re.UNICODE).strip().replace(" ", "-")
    base = base or "section"
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f"{base}-{count}"


def split_title(text: str, fallback: str) -> tuple[str, list[str]]:
    """Return the document's first heading and the remaining lines."""
    lines = text.splitlines()
    in_fence = False
    for i, line in enumerate(lines):
        if FENCE.match(line):
            in_fence = not in_fence
        if in_fence:
            continue
        match = HEADING.match(line)
        if match:
            return plain(match.group(2)), lines[:i] + lines[i + 1:]
        if line.strip():
            break
    return fallback, lines


def demote(lines: list[str], levels: int = 1) -> list[str]:
    """Push every heading down by `levels`, leaving code blocks untouched."""
    out: list[str] = []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        match = None if in_fence else HEADING.match(line)
        if match:
            depth = min(len(match.group(1)) + levels, 6)
            out.append(f"{'#' * depth} {match.group(2)}")
        else:
            out.append(line)
    return out


def heading_anchors(lines: list[str]) -> list[str]:
    """Anchors for every heading in order, the way Markdown viewers and the
    Word builder compute them, so Contents links match."""
    seen: dict[str, int] = {}
    anchors: list[str] = []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        match = None if in_fence else HEADING.match(line)
        if match:
            anchors.append(slug(match.group(2), seen))
    return anchors


def _trim(lines: list[str]) -> list[str]:
    lines = [line.rstrip() for line in lines]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return lines


def combine(title: str, sources: list[Path], intro: str = "", appendices: list[Path] | None = None) -> str:
    chapters: list[tuple[str, list[str]]] = []
    for path in sources:
        chapter_title, rest = split_title(path.read_text(encoding="utf-8"), path.stem.replace("_", " "))
        chapters.append((chapter_title, _trim(demote(rest))))
    for path in appendices or []:
        body = path.read_text(encoding="utf-8").splitlines()
        if path.suffix.lower() in {".md", ".markdown"}:
            body = demote(body)
        else:
            body = ["```text", *body, "```"]
        chapters.append((f"Appendix: {path.stem.replace('_', ' ')}", _trim(body)))

    head: list[str] = [f"# {title}", ""]
    if intro:
        head += [intro.strip(), ""]
    head += ["## Contents", ""]
    body: list[str] = []
    for name, lines in chapters:
        body += [f"## {name}", "", *lines, ""]

    # The Contents list adds no headings, so anchors can be computed on the
    # document without it; chapter headings are the level-2 headings after it.
    anchors = heading_anchors(head + body)
    chapter_anchors: list[str] = []
    index = len(heading_anchors(head))
    in_fence = False
    for line in body:
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        match = None if in_fence else HEADING.match(line)
        if match:
            if line.startswith("## "):
                chapter_anchors.append(anchors[index])
            index += 1
    toc = [f"{n}. [{name}](#{anchor})" for n, ((name, _), anchor) in
           enumerate(zip(chapters, chapter_anchors), start=1)]
    return "\n".join(head + toc + [""] + body).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="combine_md.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("sources", nargs="+", type=Path, help="Markdown files, in chapter order")
    ap.add_argument("--title", required=True, help="title of the combined document")
    ap.add_argument("--out", required=True, type=Path, help="absolute path of the combined .md")
    ap.add_argument("--intro", default="", help="a short paragraph under the title")
    ap.add_argument("--appendix", action="append", type=Path, default=[], help="a file to add as an appendix")
    args = ap.parse_args(argv)

    missing = [str(p) for p in [*args.sources, *args.appendix] if not p.is_file()]
    if missing:
        print("missing: " + ", ".join(missing), file=sys.stderr)
        return 1
    if args.out.resolve() in {p.resolve() for p in args.sources}:
        print("--out must not be one of the sources", file=sys.stderr)
        return 1
    text = combine(args.title, args.sources, args.intro, args.appendix)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out} ({len(args.sources)} chapters, {len(args.appendix)} appendices)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
