#!/usr/bin/env python3
"""Copy shared/architech-house.md into every skill as references/architech-house.md.

The shared file is the one to edit. Each skill carries a copy so it still works
when an installer copies the skill folder on its own (npx skills, plugin
marketplaces, a plain folder copy). check_bundle.py fails if a copy drifts.
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "shared" / "architech-house.md"
for skill in sorted((ROOT / "skills").iterdir()):
    if (skill / "SKILL.md").is_file():
        target = skill / "references" / "architech-house.md"
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(SHARED, target)
        print(f"synced {target.relative_to(ROOT)}")
