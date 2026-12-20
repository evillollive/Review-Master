<img src=".claude-plugin/icon.png" alt="Review-Master icon: a dark reel of amber frames around a play button" width="96" align="right">

# Review-Master

[![CI](https://github.com/evillollive/Review-Master/actions/workflows/ci.yml/badge.svg)](https://github.com/evillollive/Review-Master/actions/workflows/ci.yml)
[![GitHub release](https://img.shields.io/github/v/release/evillollive/Review-Master)](https://github.com/evillollive/Review-Master/releases)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)

**One skill for reviewing films and videos: captions, downloads, video reports, filmmaker breakdowns and full story analyses.**

Review-Master is a skill for Claude and any AI agent that can run shell commands (Claude Code, Codex, and others), on macOS, Linux or Windows. Like a View-Master that holds one reel at a time, it has one job per **reel** and loads only the reel your request needs. Ask for what you want in plain words, or type **Review-Master reels** to see the menu.

**[Install in 60 seconds](#install-in-60-seconds)** in the Claude app, Claude Code, Codex, or any agent that loads skills from a folder.

## The reels

| Reel | Ask for | You get |
| --- | --- | --- |
| [**Captions**](#captions-reel) | Subtitles or a transcript | SRT, VTT or a plain timestamped transcript of a video link or a local file. |
| [**Download**](#download-reel) | A copy of a video or its audio | A verified best-quality file, with no re-encoding. |
| [**Analysis**](#analysis-reel) | A report on a video | A written analysis with timestamped screenshots, for one video or several. |
| [**Breakdown**](#breakdown-reel) | How a video was made | A filmmaker's breakdown, or a shooting playbook drawn from several videos. |
| [**Plot**](#plot-reel) | A story analysis of a film, book or series | A researched, cited analysis checked claim by claim by a second agent. |
| [**Output**](#output-reel) | (runs after every reel) | Markdown by default, Word, PDF or an Open Filmmaker Toolkit project on request, and several documents combined into one. |

The first time you use it, the skill shows the menu once. After that a clear request goes straight to its reel, and a bare link with no job gets the menu so it never guesses.

## See what you get

A full Plot Reel analysis, unedited: [**Vertigo (1958)**](examples/Plot_Reel_Vertigo.md), about 6,000 words with 25 cited sources, covering characters, structure, themes, production, the source novel, and reception. It opens:

> *Vertigo* is an American psychological thriller produced and directed by Alfred Hitchcock for Paramount, from a screenplay by Alec Coppel and Samuel A. Taylor based on *D'entre les morts* (1954), a French novel by Pierre Boileau and Thomas Narcejac [1].

For the Analysis Reel, see the [contact sheet and report preview](#analysis-reel).

## Try it

```text
Review-Master reels
```

```text
Get me English subtitles for https://youtu.be/abc
```

```text
Save just the audio from this video to my Downloads folder.
```

```text
Analyze this video and write me a report: https://youtu.be/abc
```

```text
Just look at the 2:30 to 3:15 section of this clip.
```

```text
How was this video made? Break it down for me.
```

```text
Make a shooting playbook from these four videos.
```

```text
Write a full story analysis of Vertigo (1958), with the novel it came from.
```

```text
Find films that share themes with the analyses in this folder.
```

## Install in 60 seconds

Pick the route for where you use AI. Each one installs the same skill.

### Claude app (claude.ai or Claude desktop)

1. Download `review-master.skill` from the [latest release](https://github.com/evillollive/Review-Master/releases/latest).
2. Upload it in Claude's skill settings.
3. Ask for any reel, or type **Review-Master reels**. The first video job checks for the tools it needs and installs what's missing.

To update, download the newest `.skill` file and upload it again. YouTube often blocks downloads from cloud computers, so if a YouTube link fails in the Claude app, see [When a site blocks the download](#when-a-site-blocks-the-download). Local files and most other sites work as usual, and the Plot Reel needs no video tools at all.

### Claude Code

One command (Claude Code 2.1.275 or later):

```text
/plugin install review-master --marketplace evillollive/review-master
```

On older versions, add the marketplace first, then install:

```text
/plugin marketplace add evillollive/Review-Master
/plugin install review-master@Review-Master
```

To get new releases later, run `/plugin marketplace update Review-Master`.

### Codex and other agents

One command for Codex, Cursor, Gemini CLI and other agents that read skills, using the [skills](https://skills.sh) installer (needs Node.js):

```bash
npx skills add evillollive/review-master
```

The `.skill` file from the [latest release](https://github.com/evillollive/Review-Master/releases/latest) is a zip of the skill folder, so any agent that loads skills from a folder can use the unzipped `review-master/` directly. Or run it from a clone of this repository (Codex reads the plugin files here):

```bash
git clone https://github.com/evillollive/Review-Master.git
cd Review-Master
python3 scripts/setup.py
```

### What each reel needs

| Reel | Tools |
| --- | --- |
| Captions | yt-dlp (plus a Whisper key for a local file with no subtitles) |
| Download | yt-dlp, ffmpeg and ffprobe |
| Analysis and Breakdown | yt-dlp, ffmpeg and ffprobe; optional Whisper key |
| Plot | Web search and page reading, and Python for the lint check |
| Output | Nothing extra for Markdown; Node.js and the `docx` module for Word; LibreOffice for PDF |

`python3 scripts/setup.py` checks or installs all of it: Python 3.9+, Node.js and npm, ffmpeg and ffprobe, yt-dlp, a JavaScript runtime (Deno or Node.js) for full-quality YouTube extraction, the `docx` module, and optional LibreOffice.

Whisper keys are optional. Without one, videos with captions still get transcript-aware analysis, and videos without captions fall back to frames only. To turn on Whisper for videos without captions:

```bash
python3 scripts/setup.py --set-key groq <YOUR_KEY>
# or:
python3 scripts/setup.py --set-key openai <YOUR_KEY>
```

Keys are stored in `~/.config/review-master/.env` with owner-only permissions.

## Captions Reel

Subtitles or a transcript, with no report. Ask "download the captions for <url>", or run it directly (only `yt-dlp` is required):

```bash
python3 scripts/captions.py --source "<url>" --out-dir ~/Downloads             # English SRT
python3 scripts/captions.py --source "<url>" --langs es,fr --format srt,txt    # pick languages and formats
python3 scripts/captions.py --source "<url>" --list                            # see available languages
python3 scripts/captions.py --source clip.mp4 --format srt,txt                 # local file: its .srt/.vtt, else Whisper
```

Formats: `srt` (default), `vtt`, `txt` (a clean timestamped transcript), or `all`. Add `--no-auto` for uploader captions only. Files are named `<title> [<id>].<lang>.<ext>`.

## Download Reel

A verified local copy, with no frames or report. Choose MKV (any source codecs), edit-friendly MP4 (H.264 and AAC only), or audio only, plus optional captions:

```bash
python3 scripts/download.py --best \
  --source "<url>" --out-dir ~/Downloads/video-copy \
  --container mkv --audio-lang original --subs none \
  --temp-dir "$HOME/dltmp"
```

- **Best quality:** it picks YouTube's higher-bitrate Premium stream when one is offered and checks free space first.
- **Verified:** it reports the chosen streams before downloading, then checks the final codecs, resolution, frame rate and measured bitrate with ffprobe and runs a short decode test. It asks before saving anything below 720p.
- **No re-encoding:** MP4 never re-encodes video. If compatible H.264 and AAC streams are not offered, it stops and explains why.
- **Audio only:** `--container audio` saves the original audio track as served (usually m4a or opus). `--container mp3` converts to mp3, which loses quality.
- **Safe with synced folders:** partial files stay in `--temp-dir` until the download finishes, so point it at a folder that is not synced by a cloud service (Dropbox, iCloud, OneDrive).

## Analysis Reel

A report on one or more videos, from a link or a local file. Three kinds: **general** (the default), **content summary**, or **reference review**.

![Preview of a Review-Master contact sheet and generated report](docs/assets/demo-preview.svg)

1. **Get the video** with yt-dlp, or use the local file.
2. **Get the words:** captions when the video has them, or a Whisper transcript if you set a key.
3. **Extract frames** at smart intervals, and tile them into **contact sheets** so the AI can scan the whole video cheaply before reading only the frames that matter.
4. **Pick frames** with even coverage and no look-alikes, with their timestamps.
5. **Write the analysis** from what is seen and said, with a timestamp on each point.
6. **Hand off** to the Output Reel.

Name a range ("just 2:30 to 3:15") to look at one part, or ask for a quick pass. Long videos are split into chunks, runs can resume, and downloads are cached. Each document is named after the video plus `analysis` (for example `how-to-bake-bread-analysis.md`) and records the exact link or file it came from. How the pipeline saves time, tokens and disk: [docs/VIDEO-PIPELINE.md](docs/VIDEO-PIPELINE.md).

## Breakdown Reel

How a video was made: structure, coverage, camera, light, editing, graphics and voice, organized by the video's beats, with what to borrow. It uses more frames than a report, one for each setup, graphic treatment or change in look.

With two or more videos, it can also build a **playbook**: a guide for the filmmaker making the next one, drawn from the set. The playbook covers storytelling, a shot list with example frames for each shot type, interview style, and length and pattern. It proposes the frames for each shot type and lets you swap them before it writes.

## Plot Reel

A full story analysis of a film, book or series, built from research rather than memory. No video tools needed.

**What's in it:** characters (a character matrix and a section per major character), narrative structure with a diagram, the ending and how critics read it, themes, production, the source and how the adaptation differs, reception and legacy, and **what an adapter has to work with** (strong material, what is thin or missing, and real disagreements between sources). Every claim is cited to a numbered works cited list.

**How it works:**

1. **Inputs:** the title, which version (novel, film, remake), anything you have (a copy, a transcript link, video reviews), and where to save.
2. **Sources:** a full dialogue source where one exists, scene-by-scene essays, reference pages, reviews old and new, and video essays through the Captions Reel. Pages are read in full where possible, and the source list says which were read only through a summary.
3. **Write** to a fixed template, citing as it goes, then run `scripts/lint_plot.py`, which checks the template and the style rules.
4. **Review:** a separate agent checks claims, quotes, paraphrase, style and depth against the sources (at least 25 claims) and writes numbered ERROR, FIX and SUGGEST findings. The writer fixes them with a change log, and a second check confirms the fixes landed.
5. **Hand off** to the Output Reel.

**Rules it keeps:** quotes are short and verbatim, disagreements are attributed side by side, there are no box office figures, and it describes the work without making adaptation choices for you. The reviewer's checklist in `references/plot-review.md` grows with each new kind of mistake a reviewer finds.

**Several titles:** batch mode runs one writer and one reviewer per title, in parallel where the agent allows. **Find kin** reads a set of finished analyses, names the themes they share, and suggests related works to analyze next. Analyses are named `Plot_Reel_<Title>.md`.

## Output Reel

Every reel hands its work here, so delivery works the same way everywhere.

- **Formats:** Markdown by default. Word and PDF are always offered, and an Open Filmmaker Toolkit project for Analysis and Breakdown documents, since it needs frames and timestamps.
- **Combine:** several documents become one, each as a chapter, with a linked contents page. For example, a set of story analyses as one volume, or a playbook followed by the breakdowns it was drawn from.
- **Accessible:** every embedded frame and contact sheet carries alt text for screen readers.
- **Saved defaults:** it can remember your usual answers (frame counts, save folders, formats) and confirm them in one question next time.
- **Tidy:** it cleans up working files and saves to the folder you choose.

## Privacy & security

Video processing runs on your own machine.

**Stays on your computer:**

- The video file, extracted frames, contact sheets, manifests, and the finished documents
- Your config at `~/.config/review-master/.env` with owner-only permissions
- Cached downloads at `~/.cache/review-master/downloads/` and cached transcripts at `~/.cache/review-master/transcripts/`, which prune themselves (details in [docs/VIDEO-PIPELINE.md](docs/VIDEO-PIPELINE.md))

**Sent out only when needed:**

- Extracted audio to Groq or OpenAI Whisper, only when captions are missing and you set a key
- Web searches and page reads for the Plot Reel's research

**Never by default:**

- Source video upload
- Platform login
- Cookie access
- Posting or account changes

## Video troubleshooting

### When a site blocks the download

Some sites block download tools with login prompts, bot checks, age gates, members-only access, rate limits, or regional restrictions. The skill classifies those failures and gives a specific next step instead of retrying blindly. Public YouTube requests try several YouTube clients in turn. A result that comes back capped at 360p is retried, and if it is still degraded the skill stops and tells you rather than accepting it.

If you can already watch the video in your own browser, you can let the skill use that session with one of yt-dlp's cookie options:

```bash
python3 scripts/process.py --source "<url>" --out-dir /tmp/video \
  --cookies-from-browser safari
```

or:

```bash
python3 scripts/process.py --source "<url>" --out-dir /tmp/video \
  --cookies /path/to/cookies.txt
```

`--cookies-from-browser` only works when yt-dlp runs on the same machine as the browser. In a sandbox or remote environment, download the video on your own computer (or screen-record it) and pass the local file. The skill does not spoof watch sessions, forge tokens, or automate hidden browser playback. If a video you downloaded yourself lost its captions, recover the transcript without downloading again:

```bash
python3 scripts/process.py --captions-only --source "<url>" --out-dir /tmp/video
```

### Keeping yt-dlp working

YouTube changes its player every few weeks, and yt-dlp usually ships a fix within days. The skill keeps up on its own:

- When a download, caption fetch, or format check fails in a way an update can fix, the skill updates yt-dlp to the latest stable build and retries, then tries the nightly build. Login walls, private videos, region locks, and rate limits never trigger an update. Set `ANALYZE_VIDEO_NO_YTDLP_UPDATE=1` to turn this off.
- `setup.py --check` notes when yt-dlp is more than 45 days old. Update by hand with `python3 scripts/setup.py --update-ytdlp` (add `--nightly` for the nightly build).
- `python3 scripts/health_check.py` asks YouTube which formats a known 1080p video offers, without downloading, and exits non-zero if full quality is gone. Run it on the machine that does the downloads.

Direct links to a media file or a stream manifest (`.mp4`, `.webm`, `.m3u8`, `.mpd` and similar) still download with ffmpeg alone when yt-dlp is missing or fails. For anything else, you can always download the video yourself and pass the local file.

## What's in the box

```text
Review-Master/
├── SKILL.md                     # Router: the menu, choosing a reel, setup
├── reels/                       # One file per job, loaded only when needed
│   ├── captions.md · download.md · analysis.md
│   ├── breakdown.md             # Per-video breakdown and multi-video playbook
│   ├── plot.md                  # Story analysis: sources, write, review, batch, find kin
│   └── output.md                # Formats, combining documents, delivery
├── references/                  # Detail the agent reads only when needed
│   ├── setup.md                 # Video tool preflight
│   ├── plot-template.md         # Plot Reel structure and fixed rules
│   ├── plot-review.md           # Writer brief, error checklist, reviewer brief
│   ├── downloads.md             # Best-copy mode, caption options, download failures
│   ├── environments.md          # Time limits, sandboxes, synced folders, Windows
│   ├── docx-spec.md             # Full document spec, appendices, PDF, cleanup
│   ├── pipeline-options.md      # Outputs, manifest fields, resuming, caching
│   ├── oft-export.md            # Open Filmmaker Toolkit export
│   └── lenses.md                # Filmmaker breakdown, content summary, reference review
├── scripts/
│   ├── process.py               # Video pipeline entry point
│   ├── captions.py              # Caption and transcript downloader, URLs or local files
│   ├── download.py              # Download logic, format choice, failure classification
│   ├── ytdlp.py                 # The one place that talks to yt-dlp; update-and-retry policy
│   ├── frames.py                # Frame extraction and contact sheets
│   ├── select_frames.py         # Picks frames: even coverage without look-alikes, or by tile number
│   ├── transcribe.py · whisper.py  # Caption parsing and the Whisper client
│   ├── lint_plot.py             # Plot Reel template and style checks
│   ├── build-docx.js            # Word renderer (from a spec or from Markdown)
│   ├── markdown-docx.js         # Markdown to Word: headings, tables, links, images
│   ├── spec_to_md.py            # Renders a report spec as Markdown with its frames
│   ├── combine_md.py            # Combines documents with a linked contents page
│   ├── export_oft.py            # Open Filmmaker Toolkit project exporter
│   ├── defaults.py              # Saved answers to the skill's questions
│   ├── setup.py                 # First-run installer and preflight checks
│   ├── health_check.py          # Checks YouTube still offers full quality (no download)
│   ├── mcp_server.py            # Optional MCP server (prepare, captions, validate, get_image)
│   ├── run_guarded_pipeline.py  # Runs setup, process, selection and build with checks between
│   ├── validate_spec_paths.py · lint_spec_quality.py  # Report spec checks
│   ├── cache_utils.py · paths.py · env_utils.py · host_env.py  # Caches, folders, config
│   └── build-skill.sh           # Packages the .skill bundle
├── commands/review-master.md    # Slash-command definition
├── hooks/                       # Silent plugin hooks
├── templates/caption_guide.md   # Style guide for frame captions
├── docs/
│   ├── VIDEO-PIPELINE.md        # Caching, long videos, download sizing, MCP server
│   ├── MANUAL-WORKFLOW.md       # Running the scripts by hand
│   └── SHARING.md               # Launch and share checklist
├── tests/                       # Parsing, setup, guardrail, lint and security tests
├── CHANGELOG.md                 # What changed and when
└── LICENSE                      # AGPL-3.0, always open source
```

## Contributing

Found a bug or have an idea? Issues and pull requests are welcome. To run the scripts by hand, see the [manual script workflow](docs/MANUAL-WORKFLOW.md).

## License

AGPL-3.0-or-later. See [LICENSE](LICENSE).
