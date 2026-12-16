#!/usr/bin/env python3
"""Package each skill as a self-contained zip in dist/.

In the repository the shared house rules live once, in shared/. A skill
installed on its own needs them beside it, so each zip gets a copy at
references/architech-house.md, the link in SKILL.md is rewritten to point
there, and the repository LICENSE is added. The repository itself keeps one
copy of everything.
"""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "shared" / "architech-house.md"
LINK_IN_REPO = "../../shared/architech-house.md"
LINK_IN_ZIP = "references/architech-house.md"
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

for skill in sorted((ROOT / "skills").iterdir()):
    if not skill.is_dir():
        continue
    out = DIST / f"{skill.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(skill.rglob("*")):
            if path.is_dir() or "__pycache__" in path.parts:
                continue
            arc = f"{skill.name}/{path.relative_to(skill).as_posix()}"
            if path.name == "SKILL.md":
                z.writestr(arc, path.read_text(encoding="utf-8").replace(LINK_IN_REPO, LINK_IN_ZIP))
            else:
                z.write(path, arc)
        z.write(SHARED, f"{skill.name}/{LINK_IN_ZIP}")
        z.write(ROOT / "LICENSE", f"{skill.name}/LICENSE")
    print(f"wrote {out.relative_to(ROOT)}")
