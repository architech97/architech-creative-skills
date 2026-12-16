#!/usr/bin/env python3
"""Package each skill as a self-contained zip in dist/.

Every skill already carries its own copy of the house rules
(references/architech-house.md, kept in step by sync_shared.py), so a zip is
the skill folder plus the repository LICENSE.
"""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

for skill in sorted((ROOT / "skills").iterdir()):
    if not (skill / "SKILL.md").is_file():
        continue
    out = DIST / f"{skill.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(skill.rglob("*")):
            if path.is_dir() or "__pycache__" in path.parts:
                continue
            z.write(path, f"{skill.name}/{path.relative_to(skill).as_posix()}")
        z.write(ROOT / "LICENSE", f"{skill.name}/LICENSE")
    print(f"wrote {out.relative_to(ROOT)}")
