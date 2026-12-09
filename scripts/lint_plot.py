#!/usr/bin/env python3
"""Mechanical checks for a Plot Reel story analysis.

The reviewer agent checks facts against sources; this script checks the
things a machine can: the template's sections and their order, the character
table, the diagram, the works cited and every [n] that points at them, the
style rules (no dashes used as dashes, short quotes, no box office figures)
and the length. Run it on every draft, after every fix, and before delivery.

    lint_plot.py /abs/Plot_Reel_Laura.md
    lint_plot.py /abs/Plot_Reel_Laura.md --json

Exit code 0: no errors (warnings may remain). Exit code 1: errors.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "The Character Matrix",
    "Narrative Architecture",
    "The Ending",
    "Thematic Dimensions",
    "Production",
    "Reception and Legacy",
    "What an Adapter Has to Work With",
]
NOVEL_SECTION = "The Novel and How the Film Differs"
# The source section may be renamed for other source forms ("The Play and How
# the Film Differs", "The 1965 Film and How the Remake Differs").
SOURCE_SECTION = re.compile(r"^The .+ and How the .+ Differs$")
MATRIX_COLUMNS = ["Character", "Actor", "Standing", "Key trait", "Purpose in the story"]
ADAPTER_PARTS = ["Strong material", "Thin or missing", "Open questions in the sources"]
WORDS_MIN, WORDS_MAX = 3500, 5000
QUOTE_MAX_WORDS = 14  # "under 15 words"

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
CITATION = re.compile(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\](?!\()")
WORKS_ENTRY = re.compile(r"^\s*(\d+)\.\s+(.*)$")
QUOTE = re.compile(r"[\"“]([^\"“”\n]+?)[\"”]")
BOX_OFFICE = re.compile(
    r"\b(box[- ]office|grossed|grosses|gross(?:ing)? (?:of|over|\$)|admissions|"
    r"(?:worldwide|domestic|us|north american|theatrical) rentals|ticket sales|opening weekend|"
    # Box office by euphemism: no figure, but still a statement about takings.
    r"commercial (?:success|hit|failure|flop|disappointment)|(?:highest|top)[- ]grossing|"
    r"(?:big|bigger|biggest|huge|major|smash|surprise) (?:box[- ]office )?hit|"
    r"(?:hugely |highly |very |most )?profitable|money[- ]?maker)\b",
    re.IGNORECASE,
)
FILLER = [
    (re.compile(r"\b(?:it|this|that) (?:wasn't|was not|isn't|is not)\b[^.]{0,80}?[,;] (?:it|this|that) (?:was|is)\b",
                re.IGNORECASE), "\"it wasn't X, it was Y\" construction"),
    (re.compile(r"\bnot (?:just|only|merely) [^.]{1,60}?, but\b", re.IGNORECASE), "\"not just X, but Y\" construction"),
    (re.compile(r"\b(?:this|the following) (?:section|document|analysis) (?:sets out|explores|examines|will|looks at)\b",
                re.IGNORECASE), "meta line about the document"),
    (re.compile(r"\b(?:in conclusion|ultimately|it is worth noting|it's worth noting|needless to say)\b",
                re.IGNORECASE), "filler phrase"),
    (re.compile(r"\b(?:seminal|monumental|masterful|unforgettable|must-see|tour de force|stunning)\b",
                re.IGNORECASE), "sales adjective"),
]


def plain(text: str) -> str:
    return re.sub(r"(\*\*|__|\*|_|`)", "", text).strip()


def split_lines(text: str):
    """Yield (line_number, line, in_code_block)."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            yield number, line, True
            continue
        yield number, line, in_fence


def cited_numbers(token: str) -> list[int]:
    numbers: list[int] = []
    for part in re.split(r"\s*,\s*", token):
        bounds = re.split(r"\s*[–-]\s*", part)
        if len(bounds) == 2 and all(b.isdigit() for b in bounds):
            numbers.extend(range(int(bounds[0]), int(bounds[1]) + 1))
        elif part.strip().isdigit():
            numbers.append(int(part))
    return numbers


def lint(text: str, path: Path | None = None) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    lines = list(split_lines(text))

    # Headings and sections.
    headings = [(n, len(m.group(1)), plain(m.group(2))) for n, line, code in lines
                if not code and (m := HEADING.match(line))]
    if not headings or headings[0][1] != 1:
        errors.append("the document must open with a level-1 title")
    elif "**" not in text.splitlines()[headings[0][0] - 1]:
        warnings.append("the title should be bold, as in the archive docs: # **Title: Subtitle**")
    elif ":" not in headings[0][2]:
        warnings.append("the title should carry a subtitle after a colon")
    level2 = [(n, title) for n, level, title in headings if level == 2]
    titles = [title for _, title in level2]
    expected = list(REQUIRED_SECTIONS)
    source_section = next((t for t in titles if SOURCE_SECTION.match(t)), None)
    if source_section:
        expected.insert(expected.index("Reception and Legacy"), source_section)
    for name in expected:
        if name not in titles:
            errors.append(f"missing section: ## {name}")
    present = [t for t in titles if t in expected]
    if present != [t for t in expected if t in titles]:
        errors.append("sections are out of order; expected: " + " / ".join(expected))
    works = [(n, level) for n, level, title in headings if title.lower() == "works cited"]
    if not works:
        errors.append("missing the Works cited heading")
    elif headings[-1][2].lower() != "works cited":
        errors.append("Works cited must be the last heading")

    def section_lines(name: str) -> list[str]:
        start = next((n for n, t in level2 if t == name), None)
        if start is None:
            return []
        later = [n for n, level, _ in headings if n > start and level <= 2]
        end = min(later) if later else len(lines) + 1
        return [line for n, line, _ in lines if start < n < end]

    # Character Matrix table.
    matrix = section_lines("The Character Matrix")
    header = next((line for line in matrix if line.strip().startswith("|")), None)
    if matrix and header is None:
        errors.append("The Character Matrix needs a table")
    elif header is not None:
        cells = [plain(c) for c in header.strip().strip("|").split("|")]
        if [c.lower() for c in cells] != [c.lower() for c in MATRIX_COLUMNS]:
            errors.append("Character Matrix columns must be: " + " | ".join(MATRIX_COLUMNS))
    if matrix and not any(HEADING.match(line) and line.startswith("### ") for line in matrix):
        warnings.append("The Character Matrix has no subsection per major character")

    # Narrative Architecture diagram.
    architecture = section_lines("Narrative Architecture")
    if architecture and not any(FENCE.match(line) for line in architecture):
        errors.append("Narrative Architecture needs an ASCII diagram in a code block")

    # Adapter section.
    adapter = "\n".join(section_lines("What an Adapter Has to Work With"))
    for part in ADAPTER_PARTS:
        if adapter and f"**{part}**" not in adapter:
            errors.append(f"What an Adapter Has to Work With is missing **{part}**")

    # Works cited.
    works_start = works[-1][0] if works else len(lines) + 1
    entries: dict[int, str] = {}
    for n, line, code in lines:
        if n > works_start and not code and (m := WORKS_ENTRY.match(line)):
            entries[int(m.group(1))] = m.group(2)
    if works and not entries:
        errors.append("Works cited has no numbered entries")
    if entries:
        numbers = sorted(entries)
        if numbers != list(range(1, len(numbers) + 1)):
            errors.append("Works cited must be numbered 1, 2, 3 ... with no gaps")
        for number, entry in entries.items():
            if "accessed" not in entry.lower():
                errors.append(f"Works cited [{number}] has no access date")
            if not re.search(r"https?://", entry):
                errors.append(f"Works cited [{number}] has no URL")

    # Body text: everything before Works cited, outside code blocks.
    body = [(n, line) for n, line, code in lines if n < works_start and not code]
    body_text = "\n".join(line for _, line in body)

    used: set[int] = set()
    for n, line in body:
        for token in CITATION.findall(line):
            for number in cited_numbers(token):
                used.add(number)
                if entries and number not in entries:
                    errors.append(f"line {n}: [{number}] is not in Works cited")
    if entries:
        unused = sorted(set(entries) - used)
        if unused:
            errors.append("Works cited entries never cited: " + ", ".join(f"[{u}]" for u in unused))
    if not used:
        errors.append("no inline citations like [1] found")

    # Style rules.
    for n, line, code in lines:
        if code:
            continue
        if "—" in line:
            errors.append(f"line {n}: em dash")
        for match in re.finditer("–", line):
            before, after = line[max(0, match.start() - 1)], line[match.end():match.end() + 1]
            if not (before.isdigit() and after.isdigit()):
                errors.append(f"line {n}: en dash used as a dash")
        if re.search(r"\w --? \w", line) or re.search(r"\w--\w", line):
            errors.append(f"line {n}: hyphens used as a dash")
    for n, line in body:
        if (m := BOX_OFFICE.search(line)):
            errors.append(f"line {n}: box office figures are not allowed ({m.group(0)!r})")

    quotes_by_source: dict[int, int] = {}
    for n, line in body:
        for m in QUOTE.finditer(line):
            words = len(m.group(1).split())
            if words > QUOTE_MAX_WORDS:
                errors.append(f"line {n}: quote of {words} words; quotes must be under 15 words")
            rest = line[m.end():]
            sentence_end = re.search(r"[.!?](?:\s|$)", rest)
            window = rest[:sentence_end.end()] if sentence_end else rest
            # A quote cited later in its paragraph still counts against that source.
            cite = CITATION.search(window) or CITATION.search(rest)
            if cite and words >= 3:
                source = cited_numbers(cite.group(1))[0]
                quotes_by_source[source] = quotes_by_source.get(source, 0) + 1
    for source, count in sorted(quotes_by_source.items()):
        if count > 1:
            warnings.append(f"[{source}] seems to supply {count} quotes; the rule is one quote per source")

    for n, line in body:
        for pattern, label in FILLER:
            if pattern.search(line):
                warnings.append(f"line {n}: {label}")

    words = len(re.findall(r"\b[\w'’]+\b", re.sub(CITATION, "", body_text)))
    if words < WORDS_MIN or words > WORDS_MAX:
        warnings.append(f"{words} words before Works cited; about {WORDS_MIN:,} to {WORDS_MAX:,} is the target")

    if path is not None and not re.fullmatch(r"Plot_Reel_[A-Za-z0-9_]+\.md", path.name):
        warnings.append(f"file name {path.name!r} should be Plot_Reel_<Title>.md (underscores, no spaces)")

    return {
        "errors": errors,
        "warnings": warnings,
        "words": words,
        "sources": len(entries),
        "citations_used": len(used),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="lint_plot.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("document", type=Path)
    ap.add_argument("--json", action="store_true", help="print the full report as JSON")
    args = ap.parse_args(argv)
    if not args.document.is_file():
        print(f"not found: {args.document}", file=sys.stderr)
        return 2
    report = lint(args.document.read_text(encoding="utf-8"), args.document)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for error in report["errors"]:
            print(f"ERROR: {error}")
        for warning in report["warnings"]:
            print(f"WARNING: {warning}")
        print(f"{len(report['errors'])} errors, {len(report['warnings'])} warnings; "
              f"{report['words']} words, {report['sources']} sources")
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
