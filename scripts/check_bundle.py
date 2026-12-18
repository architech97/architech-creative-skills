#!/usr/bin/env python3
"""Validate the structure of this bundle without loading code or using a network.

Checks: the skill folders, SKILL.md frontmatter, that every reference is linked
and every script named in its SKILL.md, that each skill carries an exact copy of
the shared house rules and links it, that the plugin manifests are valid JSON and
point at real skills, that local Markdown links resolve, and that no substantial
line of guidance appears in more than one place (the house-rule copies excepted).
"""
from pathlib import Path
import json
import re
from collections import defaultdict
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    "architech-creative",
    "architech-video-editor",
    "architech-2d-3d-render",
    "architech-ui-ux-design",
    "architech-motion-graphics",
    "architech-explainer-diagrams",
    "architech-readme-demos",
    "architech-shot-direction",
    "architech-graphic-design",
    "architech-presentations",
    "architech-data-visualisation",
    "architech-app-design",
    "architech-frontend-build",
    "architech-3d-animation",
}
SHARED = ROOT / "shared" / "architech-house.md"
HOUSE_LINK = "references/architech-house.md"
MIN_DUP = 60  # characters; shorter lines (labels, table headers) may repeat
directory = ROOT / "skills"
issues = []

actual = {path.name for path in directory.iterdir() if path.is_dir()}
if actual != NAMES:
    issues.append(f"Unexpected skill directories: {sorted(actual ^ NAMES)}")
if not SHARED.is_file():
    raise SystemExit("Missing shared/architech-house.md")
house = SHARED.read_bytes()

for name in sorted(NAMES):
    skill = directory / name / "SKILL.md"
    if not skill.is_file():
        issues.append(f"Missing {skill.relative_to(ROOT)}")
        continue
    raw = skill.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.+?)\n---\n", raw, re.S)
    if not match:
        issues.append(f"{name}: no YAML frontmatter")
        continue
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if not sep or key in fields:
            issues.append(f"{name}: invalid or repeated flat metadata field: {key!r}")
        fields[key] = value.strip().strip('"').strip("'")
    if fields.get("name") != name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        issues.append(f"{name}: invalid or mismatched name")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        issues.append(f"{name}: invalid description length")
    if len(raw.splitlines()) > 500:
        issues.append(f"{name}: move detailed guidance to a reference file")
    copy = skill.parent / HOUSE_LINK
    if not copy.is_file() or copy.read_bytes() != house:
        issues.append(f"{name}: {HOUSE_LINK} is missing or differs from shared/ (run scripts/sync_shared.py)")
    if HOUSE_LINK not in raw:
        issues.append(f"{name}: SKILL.md doesn't link the house rules")
    scripts = skill.parent / "scripts"
    for script in sorted(scripts.rglob("*")) if scripts.is_dir() else []:
        if script.is_file() and "__pycache__" not in script.parts and script.name not in raw:
            issues.append(f"{name}: script isn't named in SKILL.md: {script.relative_to(skill.parent)}")
    refs = [r for r in (skill.parent / "references").glob("*.md") if r.name != "architech-house.md"]
    if not refs:
        issues.append(f"{name}: no companion reference")
    for ref in refs:
        if ref.relative_to(skill.parent).as_posix() not in raw:
            issues.append(f"{name}: companion reference isn't linked: {ref.name}")

for manifest in [ROOT / ".claude-plugin" / "marketplace.json", ROOT / ".codex-plugin" / "plugin.json"]:
    if not manifest.is_file():
        issues.append(f"Missing {manifest.relative_to(ROOT)}")
        continue
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except ValueError as err:
        issues.append(f"{manifest.relative_to(ROOT)}: invalid JSON ({err})")
        continue
    listed = []
    for plugin in data.get("plugins", []):
        listed += plugin.get("skills", [])
    for path in listed:
        if not (ROOT / path).joinpath("SKILL.md").is_file():
            issues.append(f"{manifest.relative_to(ROOT)}: no SKILL.md under {path}")
    if listed and {Path(p).name for p in listed} != NAMES:
        issues.append(f"{manifest.relative_to(ROOT)}: skills listed don't match the skill folders")

pages = sorted(p for p in ROOT.rglob("*.md") if not {"dist", ".git", "node_modules"} & set(p.relative_to(ROOT).parts))
for page in pages:
    for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
        href = unquote(target.split("#", 1)[0])
        if not href or href.startswith(("https://", "http://", "mailto:")):
            continue
        local = (page.parent / href).resolve()
        if not local.is_relative_to(ROOT) or not local.exists():
            issues.append(f"{page.relative_to(ROOT)}: unresolved local link {href!r}")

seen = defaultdict(list)
for page in pages:
    if page.name == "architech-house.md" and page.parent.name == "references":
        continue
    for n, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
        key = re.sub(r"^[\s>*\-|#\d.\[\]x]+", "", line).strip().lower()
        key = re.sub(r"\s+", " ", key)
        if len(key) >= MIN_DUP:
            seen[key].append(f"{page.relative_to(ROOT)}:{n}")
for key, where in seen.items():
    if len(where) > 1:
        issues.append(f"Repeated line in {', '.join(where)}: {key[:70]}...")

if issues:
    raise SystemExit("\n".join(issues))
print(f"PASS: {len(NAMES)} skills, metadata, references, house-rule copies, manifests, "
      f"local links, and no repeated lines across {len(pages)} Markdown files.")
