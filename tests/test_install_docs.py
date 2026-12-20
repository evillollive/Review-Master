"""The README's install lines must match the marketplace and plugin names."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(name):
    return json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf-8"))


def test_marketplace_lists_this_plugin():
    marketplace = _load("marketplace.json")
    plugin = _load("plugin.json")
    names = [entry["name"] for entry in marketplace["plugins"]]
    assert plugin["name"] in names
    entry = next(e for e in marketplace["plugins"] if e["name"] == plugin["name"])
    assert entry["source"] == "./"


def test_readme_install_lines_match_manifests():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    marketplace = _load("marketplace.json")["name"]
    plugin = _load("plugin.json")["name"]
    expected = [
        f"/plugin install {plugin} --marketplace evillollive/review-master",
        "/plugin marketplace add evillollive/Review-Master",
        f"/plugin install {plugin}@{marketplace}",
        f"/plugin marketplace update {marketplace}",
    ]
    for line in expected:
        assert line in readme, f"README is missing install line: {line}"


def test_readme_jump_link_target_exists():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "(#install-in-60-seconds)" in readme
    assert "\n## Install in 60 seconds\n" in readme
    assert "\n### When a site blocks the download\n" in readme


def test_readme_lists_skills_cli_install():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "npx skills add evillollive/review-master" in readme


def test_readme_sample_link_exists():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "](examples/Plot_Reel_Vertigo.md)" in readme
    assert (ROOT / "examples" / "Plot_Reel_Vertigo.md").is_file()


def test_no_export_ignore_for_plugin_directory():
    # Anthropic's plugin directory stops validation on export-ignore or
    # export-subst in any .gitattributes; build-skill.sh strips files instead.
    for path in ROOT.rglob(".gitattributes"):
        if ".git" in path.relative_to(ROOT).parts[:-1]:
            continue
        text = path.read_text(encoding="utf-8")
        assert "export-ignore" not in text and "export-subst" not in text, path


def test_manifests_describe_current_skill():
    for name in ("plugin.json", "marketplace.json"):
        text = (ROOT / ".claude-plugin" / name).read_text(encoding="utf-8")
        assert "Word" not in text, f"{name} still describes the 1.x Word report"
