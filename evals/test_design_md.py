"""Adversarial fixtures for the optional structured DESIGN.md subset checker."""
import importlib.util
import tempfile
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/architech-ui-ux-design"
spec = importlib.util.spec_from_file_location("design_md", SKILL / "scripts/check_design_md.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
BASE = (SKILL / "examples/DESIGN.md").read_text()

class DesignMDTests(unittest.TestCase):
    def run_check(self, value):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/"DESIGN.md"
            p.write_text(value)
            return m.check(p)

    def test_supported_example(self):
        self.assertEqual(self.run_check(BASE)[0], [])

    def test_duplicate_key(self):
        self.assertTrue(self.run_check(BASE.replace('  paper: "#f3eee6"', '  paper: "#ffffff"\n  paper: "#f3eee6"'))[0])

    def test_transparent_colour_not_verified(self):
        self.assertTrue(self.run_check(BASE.replace('#2a2420', '#2a242000'))[0])

    def test_invalid_pairs_type(self):
        self.assertTrue(self.run_check(BASE.replace('pairs:\n  - [ink, paper]\n  - [muted, paper]\n  - [accent, paper]', 'pairs: 7'))[0])

    def test_invalid_tokens(self):
        self.assertTrue(self.run_check(BASE.replace('fontFamily: Jost','fontFamily: []'))[0])
        self.assertTrue(self.run_check(BASE.replace('#795333', 'not-a-color'))[0])

    def test_missing_reference(self):
        self.assertTrue(self.run_check(BASE.replace('{typography.heading.fontSize}','{missing.token}'))[0])

if __name__ == "__main__":
    unittest.main()
