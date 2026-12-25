"""Regression tests for malformed prompt specs and camera path inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROMPT = ROOT / "skills/architech-shot-direction/scripts/beat_prompt.py"
CAMERA = ROOT / "skills/architech-3d-animation/scripts/camera_path.py"

class MotionInputs(unittest.TestCase):
    def run_cli(self, script, *args):
        return subprocess.run([sys.executable, str(script), *map(str, args)],
                              capture_output=True, text=True)

    def test_prompt_valid_and_invalid(self):
        normal = {"duration": 4, "subject": "Courtyard", "beats": [
            {"from": 0, "to": 4, "camera": "hold"}], "locks": ["geometry"]}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "shot.json"
            def run(spec, *args):
                path.write_text(json.dumps(spec))
                return self.run_cli(PROMPT, path, "--json", *args)
            self.assertEqual(run(normal).returncode, 0)
            for spec in (
                dict(normal, duration=float("nan")),
                dict(normal, duration=True),
                dict(normal, locks="geometry"),
                dict(normal, subject=" "),
                dict(normal, beats=[{"from": 0, "to": float("nan"), "camera": "hold"}]),
                dict(normal, beats=[{"from": 0, "to": 4, "camera": 123}]),
                dict(normal, beats=[{"from": 0, "camera": "hold"}]),
                dict(normal, beats=[{"from": 0, "to": 4, "camera": "hold", "light": " "}]),
                [],
            ):
                with self.subTest(spec=spec):
                    result = run(spec)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertNotIn('"checks": "pass"', result.stdout)
            self.assertNotEqual(run(normal, "--min-beat", "nan").returncode, 0)
            self.assertNotEqual(run(normal, "--max-beats", "0").returncode, 0)

    def test_camera_invalid_inputs_do_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "camera.json"
            base = ["orbit", "--target", "0,0,1", "--radius", "2",
                    "--height", "2", "--seconds", "4", "--out", path]
            for extra in (["--seconds", "-1"], ["--radius", "-2"], ["--fps", "0"],
                          ["--lens", "nan"], ["--target", "0,inf,1"],
                          ["--seconds", "1e300"], ["--radius", "0.000001", "--height", "1"]):
                with self.subTest(extra=extra):
                    r = self.run_cli(CAMERA, *base, *extra)
                    self.assertNotEqual(r.returncode, 0)
                    self.assertFalse(path.exists())
                    self.assertNotIn("Traceback", r.stderr)
            r = self.run_cli(CAMERA, "walk", "--points", "0,0;0,0", "--out", path)
            self.assertNotEqual(r.returncode, 0)
            self.assertFalse(path.exists())

    def test_camera_reports_pitch_rotation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "camera.json"
            result = self.run_cli(CAMERA, "crane", "--at", "0,0",
                                  "--from-z", "0", "--to-z", "3",
                                  "--target", "1,0,1", "--seconds", "1",
                                  "--out", path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("rotation above", result.stderr)

    def test_per_beat_light_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "shot.json"
            path.write_text(json.dumps({"duration": 4, "subject": "room",
                "beats": [{"from": 0, "to": 4, "camera": "static",
                           "light": "dusk light warms"}], "locks": ["plan"]}))
            result = self.run_cli(PROMPT, path, "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Light: dusk light warms", json.loads(result.stdout)["prompt"])

    def test_sine_walk_respects_cruise_speed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "camera.json"
            r = self.run_cli(CAMERA, "walk", "--points", "0,0;12,0",
                             "--speed", "1.2", "--ease", "sine", "--fps", "60", "--out", path)
            self.assertEqual(r.returncode, 0, r.stderr)
            f = json.loads(path.read_text())["frames"]
            peak = max(abs(a["position"][0]-b["position"][0])*60 for a,b in zip(f,f[1:]))
            self.assertLessEqual(peak, 1.21)

if __name__ == "__main__":
    unittest.main()
