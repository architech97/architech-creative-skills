#!/usr/bin/env python3
"""Validate the structure of this bundle without loading code or using a network.

Checks: the skill folders, SKILL.md frontmatter, that every reference is linked
and every script named in its SKILL.md, that each skill carries an exact copy of
the shared house rules and links it, that the plugin manifests are valid JSON and
point at real skills, that local Markdown links resolve, that README and plugin
counts match the folders on disk, and that no substantial line of guidance
appears in more than one place (the house-rule copies and the AGENTS.md routing
block excepted).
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
EXPECTED_SKILLS = 14
EXPECTED_SCRIPTS = 39
EXPECTED_REFS = 80
EXPECTED_EVALS = 46
AUTHOR = "ArchiTECH Design"
LICENSE_ID = "MIT"
PLUGIN_NAME = "architech-creative-skills"
AGENT_PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
directory = ROOT / "skills"
issues = []

actual = {path.name for path in directory.iterdir() if path.is_dir()}
if actual != NAMES:
    issues.append(f"Unexpected skill directories: {sorted(actual ^ NAMES)}")
if len(NAMES) != EXPECTED_SKILLS:
    issues.append(f"NAMES lists {len(NAMES)} skills, expected {EXPECTED_SKILLS}")
if not SHARED.is_file():
    raise SystemExit("Missing shared/architech-house.md")
house = SHARED.read_bytes()

helper_scripts = []
companion_refs = []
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
        if script.is_file() and "__pycache__" not in script.parts:
            helper_scripts.append(script)
            if script.name not in raw:
                issues.append(f"{name}: script isn't named in SKILL.md: {script.relative_to(skill.parent)}")
    refs = [r for r in (skill.parent / "references").glob("*.md") if r.name != "architech-house.md"]
    companion_refs.extend(refs)
    if not refs:
        issues.append(f"{name}: no companion reference")
    for ref in refs:
        if ref.relative_to(skill.parent).as_posix() not in raw:
            issues.append(f"{name}: companion reference isn't linked: {ref.name}")

if len(helper_scripts) != EXPECTED_SCRIPTS:
    issues.append(f"helper script count is {len(helper_scripts)}, expected {EXPECTED_SCRIPTS}")
if len(companion_refs) != EXPECTED_REFS:
    issues.append(f"companion reference count is {len(companion_refs)}, expected {EXPECTED_REFS}")


def load_json(path):
    if not path.is_file():
        issues.append(f"Missing {path.relative_to(ROOT)}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except ValueError as err:
        issues.append(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def require_fields(path, data, fields):
    if data is None:
        return
    for field in fields:
        if field not in data or data[field] in ("", None, []):
            issues.append(f"{path.relative_to(ROOT)}: missing {field}")


def check_author(path, data):
    if not data:
        return
    author = data.get("author") or data.get("owner") or {}
    name = author.get("name") if isinstance(author, dict) else author
    if name != AUTHOR:
        issues.append(f"{path.relative_to(ROOT)}: author/owner should be {AUTHOR!r}")
    if data.get("license") and data.get("license") != LICENSE_ID:
        issues.append(f"{path.relative_to(ROOT)}: license should be {LICENSE_ID}")


portable = load_json(ROOT / "plugin.json")
require_fields(ROOT / "plugin.json", portable, ["$schema", "name", "version", "description", "license", "author"])
if portable:
    if portable.get("$schema") != AGENT_PLUGIN_SCHEMA:
        issues.append("plugin.json: $schema must be the Agent Plugins 1.0.0 identifier")
    if portable.get("name") != PLUGIN_NAME:
        issues.append("plugin.json: unexpected plugin name")
    check_author(ROOT / "plugin.json", portable)
    allowed = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
    extra = sorted(set(portable) - allowed)
    if extra:
        issues.append(f"plugin.json: unknown portable fields {extra}")

codex = load_json(ROOT / ".codex-plugin" / "plugin.json")
require_fields(ROOT / ".codex-plugin" / "plugin.json", codex, ["name", "version", "description", "license", "author", "skills"])
if codex:
    if codex.get("name") != PLUGIN_NAME:
        issues.append(".codex-plugin/plugin.json: unexpected plugin name")
    if codex.get("skills") != "./skills/":
        issues.append(".codex-plugin/plugin.json: skills should be ./skills/")
    check_author(ROOT / ".codex-plugin" / "plugin.json", codex)
    if "thirteen" in json.dumps(codex).lower() and "fourteen" not in json.dumps(codex).lower():
        issues.append(".codex-plugin/plugin.json: description still talks about thirteen skills only")

claude_plugin = load_json(ROOT / ".claude-plugin" / "plugin.json")
require_fields(ROOT / ".claude-plugin" / "plugin.json", claude_plugin, ["name", "version", "description", "license", "author", "skills"])
if claude_plugin:
    if claude_plugin.get("name") != PLUGIN_NAME:
        issues.append(".claude-plugin/plugin.json: unexpected plugin name")
    skills_field = claude_plugin.get("skills")
    if skills_field not in ("./skills/", ["./skills/"]):
        issues.append(".claude-plugin/plugin.json: skills should point at ./skills/")
    check_author(ROOT / ".claude-plugin" / "plugin.json", claude_plugin)

marketplace = load_json(ROOT / ".claude-plugin" / "marketplace.json")
require_fields(ROOT / ".claude-plugin" / "marketplace.json", marketplace, ["name", "owner", "plugins"])
if marketplace:
    check_author(ROOT / ".claude-plugin" / "marketplace.json", marketplace)
    plugins = marketplace.get("plugins") or []
    if len(plugins) != 1 or plugins[0].get("name") != PLUGIN_NAME:
        issues.append(".claude-plugin/marketplace.json: expected one architech-creative-skills plugin")
    elif plugins[0].get("source") not in ("./", "./"):
        issues.append(".claude-plugin/marketplace.json: plugin source should be ./")
    listed = plugins[0].get("skills") if plugins else None
    if listed:
        issues.append(".claude-plugin/marketplace.json: list skills in plugin.json, not the marketplace entry")

codex_market = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
require_fields(ROOT / ".agents" / "plugins" / "marketplace.json", codex_market, ["name", "plugins"])
if codex_market:
    entries = [p for p in codex_market.get("plugins", []) if p.get("name") == PLUGIN_NAME]
    if len(entries) != 1:
        issues.append(".agents/plugins/marketplace.json: list the plugin once")
    else:
        source = entries[0].get("source")
        path = source.get("path") if isinstance(source, dict) else source
        if path not in ("./", "."):
            issues.append(".agents/plugins/marketplace.json: source path should be ./")

skill_dirs = [p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file()]
if len(skill_dirs) != EXPECTED_SKILLS:
    issues.append(f"found {len(skill_dirs)} skills with SKILL.md, expected {EXPECTED_SKILLS}")

evals_path = ROOT / "evals" / "evals.json"
evals = load_json(evals_path)
if evals is not None:
    items = evals.get("evals", [])
    if len(items) != EXPECTED_EVALS:
        issues.append(f"evals/evals.json has {len(items)} evals, expected {EXPECTED_EVALS}")
    covered = {item.get("skill") for item in items}
    missing_evals = sorted(NAMES - covered)
    if missing_evals:
        issues.append(f"evals/evals.json missing skills: {missing_evals}")

agents = ROOT / "AGENTS.md"
if not agents.is_file():
    issues.append("Missing AGENTS.md")
else:
    agents_text = agents.read_text(encoding="utf-8")
    if "BEGIN architech-creative-skills" not in agents_text or "END architech-creative-skills" not in agents_text:
        issues.append("AGENTS.md: missing copy-paste markers")
    if len(agents_text.encode("utf-8")) > 32768:
        issues.append("AGENTS.md: larger than 32768 bytes")
    for name in sorted(NAMES):
        if name not in agents_text:
            issues.append(f"AGENTS.md: does not route {name}")

sources = ROOT / "SOURCES.md"
if not sources.is_file():
    issues.append("Missing SOURCES.md")
else:
    sources_text = sources.read_text(encoding="utf-8")
    for needle in ("agentskills.io/specification", "51bodila/101-percent-of-astra-6.3", "MIT"):
        if needle not in sources_text:
            issues.append(f"SOURCES.md: missing credit for {needle}")

license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
if "Copyright (c) 2026 ArchiTECH Design" not in license_text:
    issues.append("LICENSE: expected Copyright (c) 2026 ArchiTECH Design")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for name in sorted(NAMES):
    if f"skills/{name}/SKILL.md" not in readme:
        issues.append(f"README.md: missing link to skills/{name}/SKILL.md")
for needle, label in (
    (f"skills-{EXPECTED_SKILLS}-", "skill-count badge"),
    (f"helper%20scripts-{EXPECTED_SCRIPTS}-", "helper-script badge"),
    ("npx skills add architech97/architech-creative-skills", "npx skills install"),
    ("codex plugin marketplace add architech97/architech-creative-skills", "Codex marketplace command"),
    ("codex plugin add architech-creative-skills@architech97", "Codex plugin add command"),
    ("Ask ChatGPT which skill you need", "ChatGPT skill picker badge"),
    ("You want to", "pick-a-skill table"),
):
    if needle not in readme:
        issues.append(f"README.md: missing {label}")
if re.search(r"[\u0900-\u097F\u4E00-\u9FFF]", readme):
    issues.append("README.md: expected English only")

pages = sorted(p for p in ROOT.rglob("*.md") if not {"dist", ".git", "node_modules"} & set(p.relative_to(ROOT).parts))
for page in pages:
    for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
        href = unquote(target.split("#", 1)[0])
        if not href or href.startswith(("https://", "http://", "mailto:")):
            continue
        local = (page.parent / href).resolve()
        if not local.is_relative_to(ROOT) or not local.exists():
            issues.append(f"{page.relative_to(ROOT)}: unresolved local link {href!r}")

agents_lines = set()
if agents.is_file():
    for line in agents.read_text(encoding="utf-8").splitlines():
        key = re.sub(r"^[\s>*\-|#\d.\[\]x]+", "", line).strip().lower()
        key = re.sub(r"\s+", " ", key)
        if len(key) >= MIN_DUP:
            agents_lines.add(key)

seen = defaultdict(list)
for page in pages:
    if page.name == "architech-house.md" and page.parent.name == "references":
        continue
    if page.name == "AGENTS.md":
        continue
    for n, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
        key = re.sub(r"^[\s>*\-|#\d.\[\]x]+", "", line).strip().lower()
        key = re.sub(r"\s+", " ", key)
        if len(key) >= MIN_DUP and key not in agents_lines:
            seen[key].append(f"{page.relative_to(ROOT)}:{n}")
for key, where in seen.items():
    if len(where) > 1:
        issues.append(f"Repeated line in {', '.join(where)}: {key[:70]}...")

if issues:
    raise SystemExit("\n".join(issues))
print(f"PASS: {len(NAMES)} skills, {len(helper_scripts)} helper scripts, {len(companion_refs)} references, "
      f"metadata, references, house-rule copies, manifests, local links, and no repeated lines across {len(pages)} Markdown files.")
