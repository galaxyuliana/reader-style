import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate


def test_all_checks_pass_on_repo():
    for check in validate.CHECKS:
        assert check() == [], check.__name__


def test_manifest_version_mismatch_detected(tmp_path):
    (tmp_path / ".claude-plugin").mkdir()
    (tmp_path / ".claude-plugin" / "plugin.json").write_text(
        '{"name": "reader-style", "version": "1.0.0"}')
    (tmp_path / ".claude-plugin" / "marketplace.json").write_text(
        '{"metadata": {"version": "0.9.0"}}')
    (tmp_path / "CHANGELOG.md").write_text("# Changelog\n\n## 1.0.0\n")
    errors = validate.check_manifests(tmp_path)
    assert "plugin.json and marketplace.json versions differ" in errors


def test_missing_profile_section_detected(tmp_path):
    refs = tmp_path / "skills" / "reader-style" / "references"
    refs.mkdir(parents=True)
    (refs / "adhd.md").write_text("# adhd\n\n## What the evidence says\n\ntext\n")
    errors = validate.check_profile_sections(tmp_path)
    assert any("adhd.md: missing section" in e for e in errors)


def test_broken_link_detected(tmp_path):
    (tmp_path / "README.md").write_text("[missing](docs/nope.md)")
    errors = validate.check_links(tmp_path)
    assert errors == ["README.md: broken link docs/nope.md"]
