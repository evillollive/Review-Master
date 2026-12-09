# Captions Reel

Subtitles or a transcript for one or more videos, with no report. No frames, no `process.py`, no Word document.

## Needs

Only `yt-dlp` (see `references/setup.md`; `captions.py` prints install guidance when it is missing). A local video with no subtitle files also needs a Whisper key.

## Ask only what is missing

- Language, if the user named none and the video is not in English (default `en`).
- Format, if the user named none: SRT (default), VTT, a plain timestamped transcript (`txt`), or several.
- Where to save, unless saved settings or the request already say.

## Run

```bash
python3 "${SKILL_DIR}/scripts/captions.py" \
  --source "<url>" [--source "<url2>" ...] \
  --out-dir "<absolute output dir>" \
  [--langs en] [--format srt] [--no-auto] [--list]
```

`--format` also takes `vtt`, `txt`, a comma list, or `all`. `--list` shows the available languages without downloading. Full options and the output format are in `references/downloads.md`.

`--source` also takes a local video: subtitle files next to it (`clip.srt`, `clip.en.vtt`) are converted; with none, the audio goes to Whisper if a key is set, so ask first (`--no-whisper` stops it).

## When the download is blocked

YouTube often blocks downloads from cloud machines. If `captions.py` reports a bot check or a block and the agent can use a browser, open the video page, open its transcript panel, and copy the transcript text with its timestamps into a `.txt` file in the output folder. Say that the transcript came from the video page, not from a caption file. Otherwise follow `references/downloads.md`.

## Hand off

Pass the written file paths to the Output Reel. It reports them and adds the footer. Do not offer cleanup, appendices or a PDF for caption files.
