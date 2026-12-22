"""Regression fixtures for geometry review outputs, using synthetic images."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None

HELPER = Path(__file__).resolve().parents[1] / "skills/architech-2d-3d-render/scripts/side_by_side.py"


@unittest.skipIf(Image is None, "requires Pillow")
class ComparisonTest(unittest.TestCase):
    def compare(self, root, bsize, stale=False):
        Image.new("RGB", (200, 100), "white").save(root / "a.png")
        Image.new("RGB", bsize, "gray").save(root / "b.png")
        if stale:
            (root / "proof_overlay.jpg").write_bytes(b"stale")
        return subprocess.run(
            [sys.executable, str(HELPER), str(root / "a.png"), str(root / "b.png"),
             "--out", str(root / "proof"), "--height", "100"],
            capture_output=True, text=True)

    def test_mismatched_dimensions_do_not_warp_result(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            result = self.compare(root, (90, 120))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("skipped overlays", result.stdout)
            self.assertEqual(sorted(p.name for p in root.glob("proof*")), ["proof_side_by_side.jpg"])
            with Image.open(root / "proof_side_by_side.jpg") as proof:
                self.assertEqual(proof.size, (287, 100))

    def test_equal_aspect_at_different_resolution(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            result = self.compare(root, (400, 200))
            self.assertEqual(result.returncode, 0, result.stderr)
            with Image.open(root / "proof_overlay.jpg") as proof:
                self.assertEqual(proof.size, (200, 100))
            self.assertTrue((root / "proof_edges.jpg").is_file())

    def test_refuses_stale_overlay_prefix_without_deletion(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            result = self.compare(root, (199, 100), stale=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("use a fresh", result.stderr)
            self.assertEqual((root / "proof_overlay.jpg").read_bytes(), b"stale")
            self.assertFalse((root / "proof_side_by_side.jpg").exists())
