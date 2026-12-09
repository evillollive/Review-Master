# How the video pipeline saves time, tokens and disk

Details behind the Analysis, Breakdown, Captions and Download reels. Back to the [README](../README.md).

## Contact sheets save tokens

Every frame the AI reads costs tokens. Instead of reading 100+ frames one by one, the skill tiles frames into contact sheets. The AI scans those overviews, picks the frames that matter, and only reads those at full resolution. `--quick` trims the frame budget and skips the contact-sheet preview for a faster, cheaper pass.

## Built for long videos

- **Resume:** extracted frames are reused when the source and settings have not changed (pass `--force` to redo them). Each extraction config gets its own folder, and `status.json` plus `manifest_partial.json` record progress.
- **Chunking:** videos over 12 minutes are split into chunks of about 10 minutes, each with its own contact sheet, so you can read only the part you need.
- **Keyframe sampling:** long videos sample frames straight from the source's keyframes when they are spaced far enough apart to stay visually distinct. This removes most of the decoding work without changing the frames you get. `--keyframe-sampling never` turns it off.
- **Static outros:** repeated end-card promos or static outros can be detected and trimmed with `--trim-static-outro`.
- **Interrupted downloads:** if a download stops (a runner timeout, a dropped connection, or `Ctrl-C`), re-running the same command picks up where it stopped. `--force` discards the partial data and starts over.

## Download cache

Downloaded videos are cached once per URL at `~/.cache/review-master/downloads/` and reused across runs. At the end of each run the cache evicts entries older than 14 days and trims its total size back under 5 GB, least recently used first. It never removes a download an active run is using. Tune the limits with `ANALYZE_VIDEO_CACHE_MAX_AGE_DAYS` and `ANALYZE_VIDEO_CACHE_MAX_GB` (set either to `0` to disable that limit), or wipe the cache with:

```bash
python3 scripts/setup.py --clear-cache
```

## Downloads sized to what the report uses

Frames are rendered at `--resolution` pixels wide (512 by default) and embedded in the document at roughly 640 pixels, so source pixels beyond that are downloaded and then thrown away. `process.py` caps the source **width** yt-dlp selects at `max(854, --resolution)`. On a 16:9 video that means a 480p stream instead of 720p: roughly half to a third of the bytes, with no visible change to the frames or the document. Capping on width rather than height keeps portrait video honest, since a 9:16 clip needs a taller stream to reach the same frame width. Sites that do not report format widths are unaffected.

Pass `--download-max-width 0` to fetch the best available stream, or a pixel width to set your own budget. A cached download made under a narrower budget is never reused for a wider request.

## Transcript cache

Transcribing is the most expensive step after the download: it decodes the whole video's audio, uploads it, and pays for a Whisper API call. A repeat run on the same video and range reuses the stored result and skips all three. Entries are keyed by the source file's identity plus the requested range and backend or model, so a re-downloaded or edited video always re-transcribes. They are tiny, so they are kept for 90 days (`ANALYZE_VIDEO_TRANSCRIPT_CACHE_MAX_AGE_DAYS`, `0` to disable) and cleared by `--clear-cache` along with the downloads. Use `--force` to re-transcribe, or `--no-download-cache` to keep a run fully self-contained.

## Use it from any MCP client (experimental)

`scripts/mcp_server.py` exposes the pipeline as MCP tools: `prepare` (download, frames, transcript, contact sheets), `captions`, `validate` (spec paths and alt text) and `get_image` (return a frame or contact sheet). Building the document is not exposed yet.

```bash
pip install "mcp<2"
python3 scripts/mcp_server.py   # stdio; point your client's MCP config at this command
```
