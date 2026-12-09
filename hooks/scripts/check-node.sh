#!/usr/bin/env bash
# SessionStart hook for /review-master.
#
# Intentionally silent: the skill's `setup.py --check` (run on first invocation)
# covers all real preflight (ffmpeg, yt-dlp, node, npm, docx module, API key).
# Printing anything here would spam every session of every project, even ones
# that never invoke /review-master.
exit 0
