---
name: review-master
description: >-
  Review-Master: one skill whose jobs are reels, loaded one at a time.
  Captions (subtitles or a transcript), Download (a video or audio copy),
  Analysis (a report on a video), Breakdown (how a video was made, or a
  playbook from several), Plot (a full story analysis of a film, book or
  series), and Output (formats, combined documents, delivery). Triggers
  include "Review-Master reels", "reels", "help", "what can Review-Master do",
  "analyze this video", "make a report from this video", "download the
  captions", "get the subtitles", "transcript of this video", "download this
  video", "best quality copy", "just the audio", "how was this made", "break
  down this video", "story analysis of", "analyze the plot of", and "export as
  an Open Filmmaker Toolkit project".
allowed-tools: Bash, Read, Write, AskUserQuestion
homepage: https://github.com/evillollive/Review-Master
repository: https://github.com/evillollive/Review-Master
license: AGPL-3.0
user-invocable: true
---

# Review-Master

Review-Master is one skill with several jobs, called reels. Like a View-Master that holds one reel at a time, load only the reel the request needs: each reel is a file in `reels/`, read when it is chosen.

It works with any agent that can run shell commands, on macOS, Linux or Windows. Two conventions used in every reel:

- **Ask the user** means use your environment's question tool if it has one, otherwise ask in plain text.
- **Deliver** means give the user the absolute path of the file, as a clickable file link if your environment supports them.

## The reels

| Reel | File | Job | Needs video tools |
|---|---|---|---|
| Captions | `reels/captions.md` | Subtitles or a transcript | yt-dlp |
| Download | `reels/download.md` | A video or audio copy | yt-dlp, ffmpeg |
| Analysis | `reels/analysis.md` | A report on a video: general (default), content summary or reference review | yt-dlp, ffmpeg |
| Breakdown | `reels/breakdown.md` | How a video was made, for one video or several; with several, a shared playbook | yt-dlp, ffmpeg |
| Plot | `reels/plot.md` | A full story analysis of a film, book or series | none |
| Output | `reels/output.md` | Formats, combined documents, appendices, cleanup, save location and the footer, for every reel | Node.js for Word only |

Every reel hands its finished work to the Output Reel. Do not deliver from inside another reel. Every document is delivered in Markdown by default, with Word, PDF and other formats offered.

## Choosing a reel

1. Run `python3 "${SKILL_DIR}/scripts/defaults.py" --show` once at the start (see "Skill directory" below for `SKILL_DIR`). If Python is not available, skip this step and the menu tracking.
2. **First use** (`first_use` is true): show the menu below as a short introduction, then record it with `python3 "${SKILL_DIR}/scripts/defaults.py" --menu-shown`. If the request was clear, go on to its reel in the same turn.
3. **A clear request** loads its reel directly, without the menu. A request is clear when it names a job: subtitles or a transcript (Captions), a copy of the video or audio (Download), a report or summary of a video (Analysis), how a video was made (Breakdown), a story or plot analysis of a title (Plot).
4. **An unclear request** shows the menu and asks which reel: "use Review-Master", "reels", "help", "what can this do?", or a bare link with no job. Do not guess a reel from a bare link.

The menu, one line per reel:

> **Review-Master reels**
> - **Captions:** subtitles or a transcript
> - **Download:** a video or audio copy
> - **Analysis:** a report on a video (general, content summary or reference review)
> - **Breakdown:** how a video was made, or a playbook from several
> - **Plot:** a full story analysis of a film, book or series

Output is not on the menu: it runs after every reel.

A job becomes its own reel when it has its own inputs, its own document or its own trigger phrases; otherwise it is an option inside a reel. When a request needs two reels (download a video, then analyze it), run them in order and hand both results to the Output Reel together.

## Skill directory

Reels that run scripts need `SKILL_DIR`, the absolute path of the folder this `SKILL.md` lives in. Some agents expose it as an environment variable (for example `CLAUDE_SKILL_DIR` or `COPILOT_SKILL_DIR`). If none is set, fill in the path you loaded this file from. Then check it, because a wrong value makes every later command fail with "file not found":

```bash
SKILL_DIR="${SKILL_DIR:-${CLAUDE_SKILL_DIR:-${COPILOT_SKILL_DIR:-}}}"
# If that is empty, set it yourself:
#   SKILL_DIR="/absolute/path/to/review-master"
test -f "$SKILL_DIR/scripts/process.py" && echo "skill dir ok" || echo "SKILL_DIR is wrong: '$SKILL_DIR'"
```

Shells that start fresh on every command do not remember the variable; set it again at the start of each command. Use `"$SKILL_DIR/scripts/..."` consistently and never hardcode a cache path.

## Video tool setup

Only the reels marked in the table above need video tools. Before the first script of such a reel in a session, run the setup check in `references/setup.md`. The Plot Reel needs none of them, and the Output Reel needs Node.js only to build a Word file.

## Reference files

Reels point at these when a situation calls for them. They live in `${SKILL_DIR}/references/`.

| File | Read it when |
|---|---|
| `setup.md` | A reel that needs video tools is about to run its first script, or setup failed |
| `downloads.md` | A download fails or comes back degraded, the user wants a best-quality copy, or you need the full caption options |
| `environments.md` | Commands time out, setup and processing run in different places, a download is blocked only from this machine, tools are installed but not found, or you are on Windows |
| `docx-spec.md` | The Output Reel builds a Word file from an analysis: layouts, appendices, PDF, standalone files, cleanup, or the `docx` module cannot be found |
| `pipeline-options.md` | A run was interrupted, or you need output files, manifest fields, caching, parallelism, saved defaults or promo trimming |
| `oft-export.md` | The user wants an Open Filmmaker Toolkit project file |
| `lenses.md` | An Analysis or Breakdown document needs its lens: general, filmmaker breakdown, content summary or reference review |
| `plot-template.md` | The Plot Reel writes or checks a story analysis |
| `plot-review.md` | The Plot Reel briefs its writer or runs its reviewer and second check |

## Safety and privacy boundary

The video reels run `yt-dlp`, `ffmpeg` and `ffprobe` locally. Source video files, frames, contact sheets, manifests and documents stay on the user's machine. Extracted audio is sent to Groq or OpenAI only when no native captions are available and a Whisper key is configured. The Plot Reel reads public web pages and any copy or transcript the user supplies.

Do not try to bypass platform bot detection or access controls. If a site blocks unauthenticated downloads, the safe fallback is explicit user authorization: ask whether the user wants to use their own browser session via `--cookies-from-browser <browser>` or a cookies file via `--cookies <path>`. Do not spoof watch sessions, forge tokens, automate hidden playback to trick a site, or use unrelated hosting or services as an evasion layer.

The skill does not upload source video, persist cookies, post to platform accounts, or access platform accounts by default. Cookie-based retries start only after the user agrees, with the user's own authorized browser or session.

Saved settings (folders, usual answers) live in the user's config folder through `scripts/defaults.py`, never in the skill. Bundled runtime: the scripts in `scripts/` (Python, plus `build-docx.js`).
