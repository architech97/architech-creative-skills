#!/usr/bin/env python3
"""Validate the structure of this bundle without loading code or using a network.

Checks: the skill folders, SKILL.md frontmatter, that every reference is
linked and every script named in its SKILL.md, that every SKILL.md links the shared house rules,
that local Markdown links resolve, and that no substantial line of guidance
appears in more than one place.
"""
from pathlib import Path
import re
from collections import defaultdict
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    "architech-video-editor", "architech-2d-3d-render", "architech-ui-ux-design",
    "architech-motion-graphics", "architech-explainer-diagrams", "architech-readme-demos",
    "architech-shot-direction",
}
SHARED = "../../shared/architech-house.md"
MIN_DUP = 60  # characters; shorter lines (labels, table headers) may repeat
directory = ROOT / "skills"
issues = []

actual = {path.name for path in directory.iterdir() if path.is_dir()}
if actual != NAMES:
    issues.append(f"Unexpected skill directories: {sorted(actual ^ NAMES)}")
if not (ROOT / "shared" / "architech-house.md").is_file():
    issues.append("Missing shared/architech-house.md")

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
    if SHARED not in raw:
        issues.append(f"{name}: SKILL.md doesn't link the shared house rules")
    for script in sorted((skill.parent / "scripts").glob("*")) if (skill.parent / "scripts").is_dir() else []:
        if script.is_file() and script.name not in raw:
            issues.append(f"{name}: script isn't named in SKILL.md: {script.name}")
    refs = list((skill.parent / "references").glob("*.md"))
    if not refs:
        issues.append(f"{name}: no companion reference")
    for ref in refs:
        if ref.relative_to(skill.parent).as_posix() not in raw:
            issues.append(f"{name}: companion reference isn't linked: {ref.name}")

pages = sorted(p for p in ROOT.rglob("*.md") if "dist" not in p.relative_to(ROOT).parts)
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
    if "dist" in page.relative_to(ROOT).parts:
        continue
    for n, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
        key = re.sub(r"^[\s>*\-|#\d.\[\]x]+", "", line).strip().lower()
        key = re.sub(r"\s+", " ", key)
        if len(key) >= MIN_DUP:
            seen[key].append(f"{page.relative_to(ROOT)}:{n}")
dups = {k: v for k, v in seen.items() if len(v) > 1}
for key, where in dups.items():
    issues.append(f"Repeated line in {', '.join(where)}: {key[:70]}...")

if issues:
    raise SystemExit("\n".join(issues))
print(f"PASS: {len(NAMES)} skills, metadata, references, shared rules, local links, "
      f"and no repeated lines across {len(pages)} Markdown files.")
