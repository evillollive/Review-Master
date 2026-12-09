# Analysis Reel

A report on one or more videos: frames, captions or a Whisper transcript, and a timestamped written analysis. Options: **general** (default), **content summary** or **reference review** (see `references/lenses.md`). A request about how a video was made goes to the Breakdown Reel instead.

Contents: Needs · 1 Parse the request · 2 Ask only when needed · 3 Process each video · 4 Read the manifest · 5 Select frames · 6 Write the analysis · 7 Write the spec and hand off

## Needs

`yt-dlp`, `ffmpeg` and `ffprobe`; Node.js with the `docx` module only if the user wants Word. Run the setup check in `references/setup.md` first.

## 1. Parse the request

Extract:
- One or more video sources: HTTP(S) URLs or local video paths.
- Optional focus range, such as "2:30 to 3:15" or "the demo section at 1:30".
- Optional speed or quality intent. If the user asks for a quick scan, use `--quick`.
- The option: general, content summary or reference review. Infer it from the request when you can.

Infer focus ranges from the request and pass them with `--start` and `--end`. Do not ask about focus unless the request is ambiguous enough that processing the full video would likely waste time or tokens.

## 2. Ask only when needed

First run `python3 "${SKILL_DIR}/scripts/defaults.py" --show`. If it has saved answers, read its `summary` back and ask once whether to use them; then ask only what they don't cover (here and in the Output Reel). With none, ask as below and offer once at the end to save the answers. Details: `pipeline-options.md`.

Ask the user once for the batch:

1. **Frames per video** if the user did not specify. This is a required question unless the user explicitly says "pick for me" or equivalent. Suggest:
   - Under 2 min: 6 to 8
   - 2 to 5 min: 8 to 12
   - 5 to 15 min: 12 to 20
   - Over 15 min: 16 to 25, or a focused range
   If the user delegates the choice, use the middle of the range for the video's length (20 for videos over 15 minutes) and say which number you used. If you do not know the video's length yet, you may ask this after step 3, when `manifest_lite.json` gives the duration. The count is not needed until step 5.
2. **Output format** only for 2+ videos: one combined `.docx` (default) or a separate `.docx` per video.
3. **Where to save the document**, if the user has not said, saved settings have no `save_folder`, and your environment has no standard place for deliverables.
4. **Option**, only if the request leaves it unclear and the answer would change the document: general, content summary or reference review.

If a URL failed because the site requires login or bot verification and the user is authorized to view it, ask whether they want to retry with their own browser cookies. Do not ask for cookies before a failure.

## 3. Process each video

Create one numbered output directory per video inside the working folder for this job (the folder the user chose, or your environment's output folder):

```bash
OUT_DIR="<absolute path to the working folder>"
VIDEO_DIR="$OUT_DIR/video_1"

python3 "${SKILL_DIR}/scripts/process.py" \
  --source "<url-or-path>" \
  --out-dir "$VIDEO_DIR"
```

Add flags as the request calls for them:

- `--start 2:30 --end 3:15`: process only a focus range.
- `--quick`: a faster, cheaper pass with a smaller frame budget.
- `--source-url "<original-url>"`: when `--source` is a local file that was downloaded from a URL, so the real title and captions can be recovered.
- `--force`: ignore cached output and redo everything.

`process.py` prints the path to `manifest_lite.json` on stdout. Progress and warnings go to stderr.

A video downloaded from a URL is kept in a shared cache (`~/.cache/review-master/downloads/`), not in the out-dir, so later runs do not download it again. Add `--no-download-cache` if the user wants the video file kept with the other working files.

Process videos one at a time. Do not run several videos in parallel; a single run already uses the machine fully.

If a run is interrupted, re-run the exact same command. It resumes instead of starting over. If a download is blocked, explain the specific access problem and read `references/downloads.md` before retrying. Offer the user's own browser cookies only after a failure, and only with their agreement.

## 4. Read the manifest and preview visuals

Do not read every frame. The pipeline produces contact sheets and a lightweight manifest so you can preview the video at low cost:

1. Read `manifest_lite.json` first. It has chunk metadata, timestamps, contact-sheet paths, `docx_image_dimensions`, `suggested_docx_name`, `transcript_path` and quick-mode flags, but no transcript text or per-frame arrays.
2. If `quick_mode` is true, skip contact-sheet preview unless the user asked for detailed visual analysis.
3. Otherwise read each relevant contact sheet from `manifest_lite.chunks[].contact_sheet.absolute_path`. Each tile is labeled with its tile number and its time in the video. For very long videos, read only the chunks that match the user's focus.
4. Read the full `manifest.json` only when you need transcript text (`manifest.transcript_segments[]`) for quotes, section writing, or refining section boundaries.

Videos over 12 minutes are split into chunks of about 10 minutes, each with its own contact sheet and frame spacing; chunks overlap by a few seconds, so neighboring sheets can repeat a moment. If `manifest_lite.preview_cost_warning` is true and the user asked about a narrow moment, prefer re-running with `--start` and `--end` over reading every contact sheet.

## 5. Select frames

Start from the helper's picks:

```bash
python3 "${SKILL_DIR}/scripts/select_frames.py" "$VIDEO_DIR/manifest_lite.json" <N>
```

It spreads the picks across the video, swaps out frames nearly identical to one already picked (so a one-camera talk gives the speaker plus the cutaways), and avoids near-blank frames. Add `--even` only if the user wants strictly even spacing.

The output is a JSON list with `chunk_index`, `frame_index`, `tile`, `absolute_path` and timestamps. Always run it in the current session; do not reuse frame paths from earlier notes or summaries.

The helper judges how frames look, not what they mean. Refine its picks after looking at the contact sheets:

- Shift toward visible scene transitions.
- Include opening and closing frames if visually distinct.
- Prefer frames that show concrete UI, text or action.
- Bring back anything important it dropped, such as a name graphic or title card.
- Do not spend more than one frame on end credits or a static end card unless the user asked about them.

To swap frames, read the tile number printed on the contact sheet and ask for the final set by tile, written `<chunk>:<tile>`:

```bash
python3 "${SKILL_DIR}/scripts/select_frames.py" "$VIDEO_DIR/manifest_lite.json" --tiles 1:4,1:19,2:59
```

That returns the same fields for exactly those frames, in the order given. If a sheet has no labels (`contact_sheet.labeled` is false in the manifest), count tiles left to right, top to bottom, starting at 1.

Read the selected full-resolution frames in one parallel batch per video. For batch processing, finish one video before reading frames for the next.

## 6. Write the analysis

For a content summary or a reference review, read `references/lenses.md` and follow that lens: it changes what to look for, how to organize the sections, and which frames to prefer. Otherwise write a general analysis as described here.

Write time-based sections with descriptive headings, for example:
- "Opening setup (0:00 to 0:18)"
- "Live demo walkthrough (2:30 to 3:15)"

For each section:
- Describe what is visible: layout, people, on-screen text, expressions, UI, camera focus, motion, and visual transitions.
- Connect transcript evidence when available using timestamps from `manifest.transcript_segments`.
- Note what is significant or surprising.

Quoting from captions needs care. `manifest_lite.transcript_source` says where the transcript came from, but not whether a person or a machine wrote it. Machine captions often have no punctuation, misrecognized words, and sound markers such as `[Applause]` in the middle of a sentence.

- Quote only words that appear together, in order, in the transcript. Do not join text across a sound marker or silently drop one.
- Use the timestamp of the segment where the quoted words begin.
- If a word looks misrecognized, paraphrase instead of quoting it.
- Add punctuation and capitals for readability, but do not change words.

Be concrete and observational. Avoid vague summaries such as "the presenter explains the feature" when the visual evidence supports a richer description. For caption style, consult `${SKILL_DIR}/templates/caption_guide.md`.

For combined multi-video docs, add an "Observations Across Videos" section covering shared structure, visual style, themes, and differences.

## 7. Write the spec and hand off

Write the analysis as a JSON spec. The Output Reel turns it into Markdown (the default) and, when asked, Word through the bundled builder. Do not write JavaScript at runtime. Minimal shape (the full shape is in `references/docx-spec.md`):

```json
{
  "out": "/absolute/path/<title-slug>-analysis.docx",
  "title": "Video Analysis",
  "subtitle": "General analysis",
  "frame_layout": "1up",
  "videos": [
    {
      "title": "Video title",
      "source": "https://youtu.be/abc123",
      "meta": "Uploader · Duration",
      "image_dimensions": { "width": 480, "height": 270 },
      "sections": [
        {
          "heading": "Opening (0:00 to 0:18)",
          "time_range": "0:00 to 0:18",
          "body": "Analysis prose.",
          "frames": [
            {
              "path": "/absolute/path/frame_0001.jpg",
              "timestamp_seconds": 3.5,
              "timestamp_formatted": "0:03",
              "caption": "Concrete frame caption."
            }
          ]
        }
      ]
    }
  ],
  "observations": "Optional cross-video observations."
}
```

Rules for the spec:

- `out`: an absolute path in the folder where the document should be saved, ending in `.docx` (the Markdown file gets the same name with `.md`). For one video, use the manifest's `suggested_docx_name` as the file name. For a combined document, build a similar name from the videos (for example the first title slug plus `-and-2-more`) and end it with `-analysis.docx`.
- `subtitle`: name the option (for example "Content summary").
- `source`: the original URL or local path the user gave (`manifest_lite.source`, or `manifest_lite.url` for URLs). Never a cache or download path.
- `image_dimensions`: use `manifest_lite.docx_image_dimensions`.
- Frame paths: from this session's `select_frames.py` output, including its `--tiles` output for frames you swapped in. Never from an earlier session's notes.
- `meta`: a short line under the title. Do not repeat the source URL there; the builder prints it on its own "Source:" line.
- `body`: separate paragraphs with a blank line.
- Frame times: keep `timestamp_seconds` and `timestamp_formatted` on each frame, copied from `select_frames.py`. The builder prints the time in front of the caption, so do not write it into the caption yourself.
- `time_range` is recorded for other tools and is not printed. Put the time range in the section heading.
- `frame_layout`: `"1up"` (default) or `"2up"`, settable at the top level, per video, or per section.
- Leave out appendices here. The Output Reel adds them only if the user asks.

Then hand the spec path, each video's `manifest_lite.json` path and the save folder to the Output Reel. It asks the delivery questions, builds the document, and delivers it. Markdown is the default format.

## When something fails

- **Anything about downloading** (blocked, rate limited, geo restricted, low quality, yt-dlp errors or updates): `references/downloads.md`.
- **Timeouts, setup done on a different machine, tools not found, Windows**: `references/environments.md`.
- **No transcript**: proceed frames-only and say so in the document. If the video came from a URL but was processed from a separately downloaded local file, add the transcript without re-downloading: `python3 "${SKILL_DIR}/scripts/process.py" --captions-only --source <url> --out-dir <video-dir>`.
- **Whisper backend failed**: when both keys exist, `process.py` tries Groq then OpenAI. If both fail, proceed frames-only.
- **Whisper audio too large**: re-run with a focused `--start`/`--end` range, or use a source with native captions.
- **Long-video preview warning**: prefer a focused re-run or quick mode over reading every contact sheet.
- **Spec has stale or missing frame paths**: re-run `select_frames.py` in the current session and regenerate `spec.json`.
