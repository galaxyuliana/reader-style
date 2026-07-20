#!/usr/bin/env python3
"""Structural validation for the reader-style plugin. Exits 1 on any failure."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROFILES = ["adhd", "dyslexia", "low-literacy", "esl", "working-memory"]
EXTRA_REFS = {"universal.md", "conflicts.md", "evidence.md"}
SECTIONS = (
    "## What the evidence says",
    "## Writing guidance",
    "## Layout guidance",
    "## Caveats",
)
CITATIONS = ("Zorzi", "Kuster", "Wery", "Stern", "Ben-Yehudah", "Szpunar",
             "Rets", "Mayer")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)\s]*)?\)")
LINK_FILES = ("README.md", "skills/reader-style/SKILL.md")


def _refs(root):
    return root / "skills" / "reader-style" / "references"


def check_manifests(root=ROOT):
    errors = []
    try:
        plugin = json.loads((root / ".claude-plugin" / "plugin.json").read_text())
    except Exception as e:
        return [f"plugin.json unreadable: {e}"]
    try:
        market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text())
    except Exception as e:
        return [f"marketplace.json unreadable: {e}"]
    if plugin.get("name") != "reader-style":
        errors.append("plugin.json name must be 'reader-style'")
    version = plugin.get("version")
    if version != market.get("metadata", {}).get("version"):
        errors.append("plugin.json and marketplace.json versions differ")
    changelog = root / "CHANGELOG.md"
    if not changelog.exists():
        errors.append("CHANGELOG.md missing")
    elif version and f"## {version}" not in changelog.read_text():
        errors.append(f"CHANGELOG.md has no entry for version {version}")
    return errors


def check_skill_md(root=ROOT):
    path = root / "skills" / "reader-style" / "SKILL.md"
    if not path.exists():
        return ["SKILL.md missing"]
    parts = path.read_text().split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        return ["SKILL.md frontmatter missing"]
    front = parts[1]
    errors = []
    m = re.search(r"^name:\s*(\S+)", front, re.M)
    if not m or m.group(1) != "reader-style":
        errors.append("SKILL.md frontmatter name must be 'reader-style'")
    desc = re.search(r"^description:\s*(.+)$", front, re.M)
    if not desc:
        errors.append("SKILL.md frontmatter has no description")
    else:
        missing = [p for p in PROFILES if p not in desc.group(1)]
        if missing:
            errors.append(f"description missing profile ids: {', '.join(missing)}")
    return errors


def check_references(root=ROOT):
    refs = _refs(root)
    if not refs.is_dir():
        return ["references/ missing"]
    files = {p.name for p in refs.glob("*.md")}
    expected = {f"{p}.md" for p in PROFILES} | EXTRA_REFS
    errors = [f"references/{name} missing" for name in sorted(expected - files)]
    errors += [f"unexpected file references/{name}" for name in sorted(files - expected)]
    return errors


def check_profile_sections(root=ROOT):
    errors = []
    for p in PROFILES:
        path = _refs(root) / f"{p}.md"
        if not path.exists():
            continue  # absence is reported by check_references
        text = path.read_text()
        errors += [f"{path.name}: missing section '{s}'" for s in SECTIONS
                   if s not in text]
    return errors


def check_evidence(root=ROOT):
    path = _refs(root) / "evidence.md"
    if not path.exists():
        return []  # absence is reported by check_references
    text = path.read_text()
    return [f"evidence.md missing citation: {name}" for name in CITATIONS
            if name not in text]


def check_links(root=ROOT):
    errors = []
    refs = _refs(root)
    targets = [root / f for f in LINK_FILES]
    if refs.is_dir():
        targets += sorted(refs.glob("*.md"))
    for path in targets:
        if not path.exists():
            continue  # README/SKILL absence is reported by other checks
        for m in LINK_RE.finditer(path.read_text()):
            href = m.group(1)
            if "://" in href or href.startswith("mailto:"):
                continue
            if not (path.parent / href).exists():
                errors.append(f"{path.relative_to(root)}: broken link {href}")
    return errors


CHECKS = (check_manifests, check_skill_md, check_references,
          check_profile_sections, check_evidence, check_links)


def main():
    errors = []
    for check in CHECKS:
        errors += check()
    for e in errors:
        print(f"FAIL: {e}")
    print(f"{'PASS' if not errors else 'FAIL'}: reader-style validation ({len(errors)} error(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
