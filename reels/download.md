# Download Reel

A local copy of a video, or only its audio, with no analysis. No Word stack, no frames, no contact sheets.

## Needs

`yt-dlp`, `ffprobe` and `ffmpeg` (see `references/setup.md`).

## Ask only what is missing

Check saved settings first (`download.container`, `download.subs`, `download_folder` in `defaults.py --show`). Then ask only for the choices the user has not already made:

1. Deliverable: video file only, or video file plus analysis.
2. Container: MKV (any compatible source codec), edit-friendly MP4 (H.264 video + AAC audio), or both. If the user wants only the audio, use `--container audio` (the original audio track, no re-encode); use `--container mp3` only when they ask for mp3, since converting loses quality.
3. Captions: none, SRT, or SRT plus a timestamped transcript.
4. Destination folder.

## Run

```bash
python3 "${SKILL_DIR}/scripts/download.py" --best \
  --source "<url>" --out-dir "<destination>" \
  --container mkv --audio-lang original --subs none \
  --temp-dir "<a local folder that is not synced by a cloud service>"
```

## Rules that always apply

- Write final files to the destination the user chose. Never assume one.
- If the best available stream is below 720p, stop and ask whether the user accepts it; only then retry with `--allow-low-quality`. This check does not apply to audio-only downloads.
- After downloading, report the actual codecs, resolution, fps and video bitrate the script measured, plus the decode-test result. For audio-only, report the audio codec, bitrate, sample rate and channels instead.
- Say whether a Premium stream was used (`premium_stream`) and pass along `playback_note` (no re-encode needed; which players open it).
- After using an exported cookies file, say it gives access to the account and offer to delete it.
- Stopped for disk space: re-run with `--temp-dir` on a bigger drive. Cut off by a time limit: re-run the same command to resume.
- If the user also wants analysis, download first, then run the Analysis Reel against the local file. Do not analyze or build a document when the user asked for the file only.

Audio language, MP4 behavior and failure handling are in `references/downloads.md`.

## Hand off

Pass the file paths and the measured details to the Output Reel, which reports them and adds the footer.
