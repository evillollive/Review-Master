"""Settings and caches move from the old analyze-video folders on first run."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import paths  # noqa: E402


def test_legacy_folders_are_renamed(tmp_path):
    (tmp_path / ".config" / "analyze-video").mkdir(parents=True)
    (tmp_path / ".config" / "analyze-video" / ".env").write_text("GROQ_API_KEY=x\n")
    (tmp_path / ".cache" / "analyze-video" / "downloads").mkdir(parents=True)
    moved = paths.migrate_legacy(tmp_path)
    assert (tmp_path / ".config" / "review-master" / ".env").read_text() == "GROQ_API_KEY=x\n"
    assert (tmp_path / ".cache" / "review-master" / "downloads").is_dir()
    assert not (tmp_path / ".config" / "analyze-video").exists()
    assert len(moved) == 2


def test_existing_new_folder_is_never_overwritten(tmp_path):
    (tmp_path / ".config" / "analyze-video").mkdir(parents=True)
    (tmp_path / ".config" / "review-master").mkdir(parents=True)
    (tmp_path / ".config" / "review-master" / "keep").write_text("new")
    assert paths.migrate_legacy(tmp_path) == []
    assert (tmp_path / ".config" / "analyze-video").is_dir()
    assert (tmp_path / ".config" / "review-master" / "keep").read_text() == "new"


def test_nothing_to_move(tmp_path):
    assert paths.migrate_legacy(tmp_path) == []


def test_folder_names():
    assert paths.CONFIG_DIR.name == "review-master"
    assert paths.CACHE_ROOT.name == "review-master"
