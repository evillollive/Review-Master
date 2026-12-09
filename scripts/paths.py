#!/usr/bin/env python3
"""Where Review-Master keeps its settings and caches.

Settings live in ``~/.config/review-master`` and caches in
``~/.cache/review-master``. Before the rename the skill was called
analyze-video and used ``analyze-video`` folders; the first time a script runs
after the update, those folders are renamed so saved keys, defaults and
downloads carry over.
"""
from __future__ import annotations

from pathlib import Path

NAME = "review-master"
LEGACY_NAME = "analyze-video"

CONFIG_DIR = Path.home() / ".config" / NAME
CACHE_ROOT = Path.home() / ".cache" / NAME


def migrate_legacy(home: Path | None = None) -> list[Path]:
    """Rename the old analyze-video folders when the new ones don't exist yet.

    Returns the new folders that were created by a rename. Never overwrites,
    never raises: a failed rename leaves the old folder where it was.
    """
    home = home or Path.home()
    moved: list[Path] = []
    for kind in (".config", ".cache"):
        old = home / kind / LEGACY_NAME
        new = home / kind / NAME
        if old.is_dir() and not new.exists():
            try:
                old.rename(new)
                moved.append(new)
            except OSError:
                pass
    return moved


migrate_legacy()
