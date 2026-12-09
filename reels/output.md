# Output Reel

Every reel hands its finished work here. This reel offers formats, combines documents, handles appendices and standalone copies, cleans up, saves to the right place, and ends every delivery with the footer.

Contents: What arrives · 1 Ask the delivery questions · 2 Build · 3 Combine · 4 Save, clean up, deliver · The footer

## What arrives

| From | Work handed over | Default format |
|---|---|---|
| Captions | Caption or transcript files | The files as written |
| Download | Video or audio files and their measured details | The files as written |
| Analysis | A document spec (`spec.json`) and each video's `manifest_lite.json` | Markdown |
| Breakdown | A document spec and manifests; for several videos, a Markdown playbook as well | Markdown |
| Plot | One Markdown analysis per title | Markdown |

Every document is delivered in Markdown by default. Word and PDF are always offered, and an Open Filmmaker Toolkit project where the content allows.

## 1. Ask the delivery questions

Check saved settings first (`defaults.py --show`): accepted saved answers skip their questions. Then ask once for the whole batch, and skip any option that does not apply:

> "A few delivery options:
> 1. Format: Markdown, or also Word, PDF, or an Open Filmmaker Toolkit project?
> 2. Combine these into one document with a table of contents?
> 3. Include the contact sheet(s) as a visual appendix *inside* the document?
> 4. Include the full transcript as an appendix *inside* the document?
> 5. Keep standalone copies of the contact sheet(s) and/or the transcript as separate files next to the document?
> 6. Clean up the remaining working files afterward?"

Which options apply:

- **Format:** Word and PDF for any document. An Open Filmmaker Toolkit project only for an Analysis or Breakdown spec, since it needs frames and timestamps (`references/oft-export.md`).
- **Combine:** only when there are two or more documents, or when the user points at a folder of earlier ones (for example "make the archive one compendium").
- **Appendices and standalone copies:** only for video work, and the transcript options only when a transcript exists (`transcript_segment_count > 0`).
- **Cleanup:** only when the reel left working files (video folders, frames, a spec, drafts and review notes).
- Captions and Download: skip the questions. Report the files and go to the footer.

Treat no answer as "no" to every option. Appendices are off by default, and there is exactly one build, after the answers. Never add an appendix on your own initiative. With no saved settings, offer once at the end to save the answers (`references/pipeline-options.md`).

## 2. Build

**Markdown from an Analysis or Breakdown spec** (always). Add the approved appendices to the spec first (`appendix_contact_sheets`, `appendix_transcript`; see `references/docx-spec.md`), then validate and write:

```bash
python3 "${SKILL_DIR}/scripts/validate_spec_paths.py" --spec "$OUT_DIR/spec.json" &&
python3 "${SKILL_DIR}/scripts/lint_spec_quality.py" --spec "$OUT_DIR/spec.json" &&
python3 "${SKILL_DIR}/scripts/spec_to_md.py" --spec "$OUT_DIR/spec.json" --out "<save folder>/<name>.md"
```

The frames the document shows are copied into `<name>_frames/` beside it and linked by relative path, so cleanup cannot break the document. Deliver the folder with the file.

**Word from an Analysis or Breakdown spec** (if asked). Build from the same spec, which gives the best frame layout:

```bash
python3 "${SKILL_DIR}/scripts/validate_spec_paths.py" --spec "$OUT_DIR/spec.json" &&
python3 "${SKILL_DIR}/scripts/lint_spec_quality.py" --spec "$OUT_DIR/spec.json" &&
node "${SKILL_DIR}/scripts/build-docx.js" --spec "$OUT_DIR/spec.json"
```

`validate_spec_paths.py` is mandatory. If it fails, a path is stale or mistyped: take the paths again from this session's `select_frames.py` output and validate again.

**Word from a Markdown document.** The same builder takes a Markdown file. Write a small spec and build:

```json
{ "out": "/absolute/path/Plot_Reel_Laura.docx", "markdown": "/absolute/path/Plot_Reel_Laura.md" }
```

```bash
node "${SKILL_DIR}/scripts/build-docx.js" --spec "$OUT_DIR/md-spec.json"
```

Headings, tables, lists, links, block quotes and code blocks (ASCII diagrams) carry over. Add `"page_break_before_level": 2` for a combined document, so each chapter starts on a new page.

**PDF.** Build the Word file first, then convert it if LibreOffice is installed:

```bash
libreoffice --headless --convert-to pdf "<file>.docx" --outdir "<folder>"
```

If LibreOffice is not available, say so and deliver the Word file. If the user wanted only a PDF, delete the intermediate Word file afterward.

**Open Filmmaker Toolkit project:** follow `references/oft-export.md`.

## 3. Combine

Combine several Markdown documents into one, each as a chapter, with a linked table of contents:

```bash
python3 "${SKILL_DIR}/scripts/combine_md.py" \
  --title "<title of the combined document>" \
  --out "<absolute path>.md" \
  [--intro "<one or two sentences on what is collected and why>"] \
  [--appendix "<file>" ...] \
  "<first.md>" "<second.md>" ...
```

Each source's first heading becomes its chapter title and its other headings move down one level; tables, diagrams and numbered works cited stay as written, and each chapter keeps its own citations. List the sources in a deliberate order (by year, by the order of a playbook, or as the user asks) and say which order you used. Then build Word or PDF from the combined file as above, with `"page_break_before_level": 2`.

Examples: a whole archive of Plot Reel analyses as one compendium; a Breakdown playbook followed by the analyses it was drawn from.

For the video reels, several videos can also go in one spec with several `videos` (the Analysis Reel's "one combined document" answer). Markdown documents from separate specs combine with `combine_md.py` like any other, as long as they sit in the same folder as their frame folders.

## 4. Save, clean up, deliver

- **Save location:** the folder the user named; otherwise the reel's saved folder (`save_folder` for Analysis and Breakdown, `plot_folder` for Plot, `download_folder` for Download); otherwise ask, unless your environment has a standard place for deliverables. A saved folder must still exist.
- **Standalone copies** (only if approved), made before any cleanup, with collision-safe names: each transcript to `<out-dir>/<video-slug>-transcript.txt`, each contact sheet to `<out-dir>/contact_sheets/<video-slug>-chunk-N.jpg`.
- **Cleanup** (only if approved): remove working folders and scratch files (video folders, frames, specs, drafts, review notes), and keep every deliverable and standalone copy. Downloaded source videos live in the shared cache, not the out-dir; see `references/docx-spec.md` for the cache and `--no-download-cache`.
- **Deliver:** confirm each file exists, then give every path, with any measured details the reel passed along (codecs, resolution, word count, number of sources).

## The footer

End every delivery, from every reel, with one line:

> Type **Review-Master reels** to see what else it can do.

Use the full phrase "Review-Master reels", not "reels" alone, which in a new chat could mean Instagram Reels. The footer goes in the delivery message, not inside the documents.
