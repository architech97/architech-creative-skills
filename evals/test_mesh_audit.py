"""Regression checks for the adapted mesh and map audit helpers."""
from pathlib import Path
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/architech-2d-3d-render/scripts"
MAPS = SCRIPTS / "check_maps.py"
BLENDER = shutil.which("blender")


def write_png(path, width, height, rgb):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + (bytes(rgb) * width) for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    )


def run_maps(args):
    return subprocess.run([sys.executable, str(MAPS), *args], capture_output=True, text=True)


class MapAuditTest(unittest.TestCase):
    def test_flat_tangent_normal_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            normal = root / "flat_normal.png"
            write_png(normal, 8, 8, (128, 128, 255))
            report = root / "maps.json"
            result = run_maps(["--normal", str(normal), "--require-pot", "--out", str(report), "--require-pass"])
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            data = json.loads(report.read_text(encoding="utf-8"))
            self.assertEqual(data["verdict"], "pass")

    def test_inverted_normal_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            normal = root / "flipped_normal.png"
            write_png(normal, 8, 8, (128, 128, 0))
            result = run_maps(["--normal", str(normal), "--require-pass"])
            self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
            self.assertIn("FAIL", result.stdout)


@unittest.skipUnless(BLENDER, "requires Blender")
class BlenderMeshAuditTest(unittest.TestCase):
    def blender(self, blend, script, extra):
        return subprocess.run(
            [BLENDER, "-b", "--factory-startup", "--disable-autoexec", str(blend),
             "--python-exit-code", "1", "--python", str(SCRIPTS / script), "--", *extra],
            capture_output=True, text=True)

    def save_cube(self, path, millimetres=False):
        code = (
            "import bpy\n"
            f"bpy.ops.wm.save_as_mainfile(filepath={str(path)!r})\n"
        )
        if millimetres:
            code = (
                "import bpy\n"
                "s=bpy.context.scene.unit_settings\n"
                "s.system='METRIC'; s.scale_length=0.001; s.length_unit='MILLIMETERS'\n"
                "o=bpy.data.objects['Cube']; o.scale=(10,10,10); o.location=(0,0,10)\n"
                f"bpy.ops.wm.save_as_mainfile(filepath={str(path)!r})\n"
            )
        saved = subprocess.run(
            [BLENDER, "-b", "--factory-startup", "--python-expr", code],
            capture_output=True, text=True)
        self.assertEqual(saved.returncode, 0, saved.stdout + saved.stderr)

    def test_factory_cube_passes_quad_and_hardsurface(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            blend = root / "cube.blend"
            self.save_cube(blend)
            quad = self.blender(blend, "check_quad_mesh.py",
                                ["--out", str(root / "quad.json"), "--force", "--require-pass"])
            self.assertEqual(quad.returncode, 0, quad.stdout + quad.stderr)
            self.assertIn("PASS", quad.stdout)
            hard = self.blender(blend, "check_hardsurface.py",
                                ["--out", str(root / "hs.json"), "--overwrite", "--strict-exit"])
            self.assertEqual(hard.returncode, 0, hard.stdout + hard.stderr)
            self.assertIn("PASS", hard.stdout)

    def test_millimetre_cube_passes_print_audit(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            blend = root / "print_cube.blend"
            self.save_cube(blend, millimetres=True)
            printed = self.blender(blend, "check_print_mesh.py",
                                   ["--min-wall-mm", "1.5", "--out", str(root / "print.json"),
                                    "--overwrite", "--strict-exit"])
            self.assertEqual(printed.returncode, 0, printed.stdout + printed.stderr)
            self.assertIn("PASS", printed.stdout)


if __name__ == "__main__":
    unittest.main()
