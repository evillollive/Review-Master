#!/usr/bin/env bash
# build-skill.sh — package this repo as a claude.ai-upload-ready .skill file.
# Usage: bash scripts/build-skill.sh  (run from repo root)
#
# Produces dist/review-master.skill, a zip with a single top-level
# `review-master/` directory containing SKILL.md and the scripts/ runtime.
# claude.ai's skill upload has a 200-file cap; the zip -d strips below keep
# the bundle lean. (They live here, not in .gitattributes export-ignore,
# because Anthropic's plugin directory refuses repositories that use it.)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "error: working tree is dirty; commit or stash before building" >&2
  exit 1
fi

mkdir -p dist
OUT="dist/review-master.skill"
git archive --format=zip --prefix=review-master/ --output="$OUT" HEAD

# claude.ai's .skill bundle needs only SKILL.md and the runtime files. Strip
# dev, docs, test and example files, plus the Claude Code plugin parts
# (hooks/, commands/, .claude-plugin/), to keep a single canonical SKILL.md
# and stay well under the 200-file cap.
zip -d "$OUT" \
  "review-master/tests/*" \
  "review-master/docs/*" \
  "review-master/examples/*" \
  "review-master/.github/*" \
  "review-master/.gitignore" \
  "review-master/hooks/*" \
  "review-master/commands/*" \
  "review-master/.claude-plugin/*" \
  "review-master/.codex-plugin/*" \
  > /dev/null 2>&1 || true

COUNT=$(unzip -l "$OUT" | tail -1 | awk '{print $2}')
SIZE=$(du -h "$OUT" | cut -f1)

if [ "$COUNT" -gt 200 ]; then
  echo "error: $COUNT files in zip, claude.ai's cap is 200" >&2
  echo "       check this script's zip -d excludes" >&2
  exit 1
fi

SKILL_MD_COUNT=$(unzip -l "$OUT" | grep -c "SKILL.md" || true)
if [ "$SKILL_MD_COUNT" -ne 1 ]; then
  echo "error: expected exactly one SKILL.md, found $SKILL_MD_COUNT" >&2
  exit 1
fi

echo "built $OUT ($COUNT files, $SIZE)"
echo "upload via the claude.ai skill UI"
