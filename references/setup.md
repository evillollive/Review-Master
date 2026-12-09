# Video tool setup

The Captions, Download, Analysis and Breakdown reels run local video tools. Run this check once per session, on the machine where processing will run, before the reel's first script. The Plot Reel needs none of it.

```bash
python3 "${SKILL_DIR}/scripts/setup.py" --check
```

Exit code `0` means local dependencies are ready. Treat any non-zero exit as "not ready" and run the installer:

```bash
python3 "${SKILL_DIR}/scripts/setup.py"
```

The Captions Reel needs only `yt-dlp` and can skip the full check: if `yt-dlp` is missing, `captions.py` prints install guidance. The Download Reel needs `yt-dlp`, `ffprobe` and `ffmpeg`, not the Word stack.

The installer adds what it can without administrator rights and prints exact install commands for the rest:

- macOS with Homebrew: installs missing `ffmpeg`, `yt-dlp`, Node.js, Deno and the `docx` npm module.
- Linux: installs `yt-dlp`, Deno and the `docx` npm module without sudo; prints commands for `ffmpeg` and Node.js.
- Windows: installs `yt-dlp` with pip and missing `ffmpeg`, Node.js and Deno with winget, plus the `docx` npm module; prints commands for anything that fails.

If setup prints `export PATH=...` lines, apply them before running the pipeline. On Windows, newly installed tools are found by the scripts right away, but need a new terminal before you can call them by name. If `--check` notes that yt-dlp is more than 45 days old, `setup.py --update-ytdlp` updates it.

## Whisper key (optional)

Without a key, videos with native captions still get transcript analysis and captionless videos are processed frames-only. If the user wants transcripts for captionless videos, ask whether they have a Groq key (preferred) or an OpenAI key, then store it:

```bash
python3 "${SKILL_DIR}/scripts/setup.py" --set-key groq "<KEY>"
# or:
python3 "${SKILL_DIR}/scripts/setup.py" --set-key openai "<KEY>"
```

Keys are stored in the user's config folder (`~/.config/review-master/.env`) with owner-only permissions. Settings saved by the older analyze-video skill are moved there automatically on the first run.

## When setup fails

Setup state belongs to the machine it ran on. If setup and processing happen in different places, or commands are cut off by a time limit, read `environments.md`. Whisper keys are optional; the local dependencies are not.
