"""Synthesize tiny MP4s and exercise export QA plus the review evidence pack."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
QA = ROOT / "skills/architech-video-editor/scripts/qa_export.py"
EVIDENCE = ROOT / "skills/architech-video-editor/scripts/review_evidence.py"
FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")

try:
    from PIL import Image
except ImportError:
    Image = None

try:
    import numpy  # noqa: F401
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False


def ffmpeg(args):
    result = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args],
                            capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr)


def run_qa(path, extra=None):
    cmd = [sys.executable, str(QA), str(path), "--json"]
    if extra:
        cmd.extend(extra)
    return subprocess.run(cmd, capture_output=True, text=True)


@unittest.skipIf(not FFMPEG or not FFPROBE, "requires ffmpeg and ffprobe")
@unittest.skipIf(not HAS_NUMPY, "requires numpy")
class ExportQaTest(unittest.TestCase):
    def make_clip(self, root, name, video_filter, audio_filter, duration=2.0):
        path = root / name
        ffmpeg([
            "-f", "lavfi", "-i", video_filter,
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=%.2f" % duration,
            "-af", audio_filter,
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
            str(path),
        ])
        return path

    def loudnorm_clip(self, src, dest):
        probe = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostats", "-i", str(src),
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
            capture_output=True, text=True)
        start = probe.stderr.rfind("{")
        measured = json.loads(probe.stderr[start:probe.stderr.rfind("}") + 1])
        ffmpeg([
            "-i", str(src),
            "-af",
            "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:"
            "measured_thresh=%s:offset=%s:linear=true" % (
                measured["input_i"], measured["input_tp"], measured["input_lra"],
                measured["input_thresh"], measured["target_offset"]),
            "-c:v", "copy", "-c:a", "aac", str(dest),
        ])
        return dest

    def test_moving_normalised_reel_passes(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            raw = self.make_clip(
                root, "raw.mp4",
                "testsrc=size=180x320:rate=30:duration=2",
                "volume=1.0",
            )
            good = self.loudnorm_clip(raw, root / "good.mp4")
            result = run_qa(good)
            report = json.loads(result.stdout)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(report["pass"])
            names = {item["name"]: item for item in report["checks"]}
            self.assertEqual(names["frames"]["result"], "PASS")
            self.assertEqual(names["freeze"]["result"], "PASS")
            self.assertEqual(names["black"]["result"], "PASS")
            self.assertEqual(names["loudness"]["result"], "PASS")
            self.assertEqual(names["true peak"]["result"], "PASS")
            self.assertGreaterEqual(report["frames"], 59)

    def test_actual_fps_and_aspect_are_verified(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            clip = self.make_clip(root, "landscape.mp4",
                                  "testsrc=size=320x180:rate=24:duration=2", "volume=1.0")
            result = run_qa(clip, ["--expect-fps", "30", "--expect-aspect", "9:16"])
            report = json.loads(result.stdout)
            self.assertEqual(result.returncode, 1)
            self.assertAlmostEqual(report["fps"], 24)
            checks = {item["name"]: item["result"] for item in report["checks"]}
            self.assertEqual(checks["fps"], "FAIL")
            self.assertEqual(checks["aspect"], "FAIL")
            match = run_qa(clip, ["--expect-fps", "24", "--expect-aspect", "16:9"])
            checks = {item["name"]: item["result"] for item in json.loads(match.stdout)["checks"]}
            self.assertEqual(checks["fps"], "PASS")
            self.assertEqual(checks["aspect"], "PASS")

    def test_brief_hold_and_dark_beat_pass_reel_preset(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            hold = root / "hold.mp4"
            ffmpeg([
                "-f", "lavfi", "-i", "color=c=0x6688aa:s=180x320:d=0.4:r=30",
                "-f", "lavfi", "-i", "testsrc=size=180x320:rate=30:duration=1.6",
                "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=2",
                "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
                "-map", "[v]", "-map", "2:a",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                str(hold),
            ])
            good_hold = self.loudnorm_clip(hold, root / "hold_norm.mp4")
            hold_result = run_qa(good_hold)
            hold_report = json.loads(hold_result.stdout)
            freeze = next(item for item in hold_report["checks"] if item["name"] == "freeze")
            self.assertEqual(freeze["result"], "PASS", hold_result.stdout)
            self.assertLessEqual(hold_report["picture"]["longest_freeze_s"], 1.25)

            dark = root / "dark.mp4"
            ffmpeg([
                "-f", "lavfi", "-i", "testsrc=size=180x320:rate=30:duration=0.9",
                "-f", "lavfi", "-i", "color=c=black:s=180x320:d=0.1:r=30",
                "-f", "lavfi", "-i", "testsrc=size=180x320:rate=30:duration=1.0",
                "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=2",
                "-filter_complex", "[0:v][1:v][2:v]concat=n=3:v=1:a=0[v]",
                "-map", "[v]", "-map", "3:a",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                str(dark),
            ])
            good_dark = self.loudnorm_clip(dark, root / "dark_norm.mp4")
            dark_result = run_qa(good_dark)
            dark_report = json.loads(dark_result.stdout)
            black = next(item for item in dark_report["checks"] if item["name"] == "black")
            self.assertEqual(black["result"], "PASS", dark_result.stdout)
            self.assertLessEqual(dark_report["picture"]["longest_black_s"], 0.20)

    def test_freeze_black_and_loudness_fail(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            frozen = self.make_clip(
                root, "freeze.mp4",
                "color=c=gray:s=180x320:d=2:r=30",
                "volume=1.0",
            )
            frozen_norm = self.loudnorm_clip(frozen, root / "freeze_norm.mp4")
            freeze_result = run_qa(frozen_norm)
            freeze_report = json.loads(freeze_result.stdout)
            self.assertEqual(freeze_result.returncode, 1)
            freeze = next(item for item in freeze_report["checks"] if item["name"] == "freeze")
            self.assertEqual(freeze["result"], "FAIL")
            self.assertGreater(freeze_report["picture"]["longest_freeze_s"], 1.25)

            black = self.make_clip(
                root, "black.mp4",
                "color=c=black:s=180x320:d=2:r=30",
                "volume=1.0",
            )
            black_norm = self.loudnorm_clip(black, root / "black_norm.mp4")
            black_result = run_qa(black_norm)
            black_report = json.loads(black_result.stdout)
            self.assertEqual(black_result.returncode, 1)
            black_check = next(item for item in black_report["checks"] if item["name"] == "black")
            self.assertEqual(black_check["result"], "FAIL")

            quiet = self.make_clip(
                root, "quiet.mp4",
                "testsrc=size=180x320:rate=30:duration=2",
                "volume=0.05",
            )
            quiet_result = run_qa(quiet)
            quiet_report = json.loads(quiet_result.stdout)
            self.assertEqual(quiet_result.returncode, 1)
            loud = next(item for item in quiet_report["checks"] if item["name"] == "loudness")
            self.assertEqual(loud["result"], "FAIL")

            hot = self.make_clip(
                root, "hot.mp4",
                "testsrc=size=180x320:rate=30:duration=2",
                "volume=8.0",
            )
            hot_result = run_qa(hot)
            hot_report = json.loads(hot_result.stdout)
            self.assertEqual(hot_result.returncode, 1)
            peak = next(item for item in hot_report["checks"] if item["name"] == "true peak")
            loud_hot = next(item for item in hot_report["checks"] if item["name"] == "loudness")
            self.assertTrue(peak["result"] == "FAIL" or loud_hot["result"] == "FAIL", hot_result.stdout)


@unittest.skipIf(not FFMPEG or not FFPROBE, "requires ffmpeg and ffprobe")
@unittest.skipIf(Image is None, "requires Pillow")
class ReviewEvidenceTest(unittest.TestCase):
    def test_evidence_pack_and_optional_seam(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            clip = root / "clip.mp4"
            ffmpeg([
                "-f", "lavfi", "-i", "testsrc=size=180x320:rate=30:duration=2",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip),
            ])
            out = root / "pack"
            result = subprocess.run(
                [sys.executable, str(EVIDENCE), str(clip), "--out", str(out), "--seam"],
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            for name in ("sheet.jpg", "squint.jpg", "corners.jpg", "safe.jpg", "seam.jpg", "review.md"):
                self.assertTrue((out / name).is_file(), name)
            with Image.open(out / "squint.jpg") as squint:
                self.assertGreaterEqual(squint.width, 160)
            review = (out / "review.md").read_text(encoding="utf-8")
            self.assertIn("time | issue | measured number | owner", review)
            self.assertIn("Never write 'looks good' without a number", review)
            self.assertIn("Watermark", review)

            model = root / "model.png"
            render = root / "render.png"
            Image.new("RGB", (80, 120), "white").save(model)
            Image.new("RGB", (80, 120), "gray").save(render)
            outlined = subprocess.run(
                [sys.executable, str(EVIDENCE), str(clip), "--out", str(root / "pack2"),
                 "--model", str(model), "--render", str(render)],
                capture_output=True, text=True)
            self.assertEqual(outlined.returncode, 0, outlined.stderr)
            self.assertTrue((root / "pack2" / "outline.jpg").is_file())


if __name__ == "__main__":
    unittest.main()
