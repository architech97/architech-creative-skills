#!/usr/bin/env python3
"""Measure a finished MP4 export and print PASS/FAIL checks with numbers.

Usage:
  python3 qa_export.py INPUT.mp4 [--preset reel|loop|strict] [--json]
                       [--max-freeze SEC] [--max-black SEC]
                       [--lufs TARGET] [--lufs-tol TOL] [--peak MAX]
                       [--expect-duration SEC] [--expect-fps FPS] [--expect-aspect W:H]
                       [--freeze-diff N] [--black-mean N] [--seam]
                       [--allow-silent]

Default preset is reel: narrated vertical cuts may hold a still for about a
second and may use a brief dark beat. Real freezes, blackouts, frame-count
slips, loudness misses and true-peak overs still fail.

Needs ffmpeg, ffprobe and numpy. Exit code 1 means at least one check failed.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys

try:
    import numpy as np
except ImportError:
    sys.exit("numpy is required: pip install numpy")


PRESETS = {
    "reel": {
        "max_freeze": 1.25,
        "max_black": 0.20,
        "lufs": -14.0,
        "lufs_tol": 1.0,
        "peak": -1.0,
        "freeze_diff": 3,
        "black_mean": 4.0,
        "seam": False,
        "require_audio": True,
    },
    "loop": {
        "max_freeze": 0.12,
        "max_black": 0.08,
        "lufs": -14.0,
        "lufs_tol": 0.7,
        "peak": -1.0,
        "freeze_diff": 3,
        "black_mean": 4.0,
        "seam": True,
        "require_audio": True,
    },
    "strict": {
        "max_freeze": 0.10,
        "max_black": 0.05,
        "lufs": -14.0,
        "lufs_tol": 0.7,
        "peak": -1.0,
        "freeze_diff": 3,
        "black_mean": 4.0,
        "seam": False,
        "require_audio": True,
    },
}


def need_tool(name):
    if not shutil.which(name):
        sys.exit("%s is required on PATH" % name)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_fps(value):
    if not value or value in ("0/0", "N/A"):
        return None
    if "/" in value:
        num, den = value.split("/", 1)
        den_f = float(den)
        if den_f == 0:
            return None
        return float(num) / den_f
    return float(value)


def probe(path):
    result = run([
        "ffprobe", "-v", "error", "-count_frames",
        "-show_entries",
        "stream=index,codec_type,width,height,avg_frame_rate,r_frame_rate,"
        "nb_read_frames,nb_frames,duration,sample_aspect_ratio:stream_side_data=rotation:format=duration",
        "-of", "json", path,
    ])
    if result.returncode != 0:
        sys.exit("ffprobe failed:\n%s" % (result.stderr.strip() or result.stdout.strip()))
    data = json.loads(result.stdout)
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    audio = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not video:
        sys.exit("no video stream in %s" % path)
    fps = parse_fps(video.get("avg_frame_rate")) or parse_fps(video.get("r_frame_rate"))
    frames = video.get("nb_read_frames") or video.get("nb_frames")
    duration = video.get("duration") or data.get("format", {}).get("duration")
    return {
        "width": int(video["width"]),
        "height": int(video["height"]),
        "fps": fps,
        "frames": int(frames) if frames not in (None, "N/A") else None,
        "duration": float(duration) if duration not in (None, "N/A") else None,
        "has_audio": audio is not None,
        "sar": video.get("sample_aspect_ratio") or "1:1",
        "rotation": next((x.get("rotation", 0) for x in video.get("side_data_list", []) if "rotation" in x), 0),
    }


def measure_picture(path, width, height, fps, freeze_diff, black_mean):
    frame_size = width * height * 3
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-xerror", "-noautorotate", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    prev = None
    decoded = 0
    freeze_run = 0
    longest_freeze_frames = 0
    black_run = 0
    longest_black_frames = 0
    darkest_mean = 255.0
    first = None
    last = None
    neighbour_diffs = []
    try:
        while True:
            buf = proc.stdout.read(frame_size)
            if not buf:
                break
            if len(buf) < frame_size:
                break
            frame = np.frombuffer(buf, dtype=np.uint8)
            decoded += 1
            mean = float(frame.mean())
            darkest_mean = min(darkest_mean, mean)
            if mean <= black_mean:
                black_run += 1
                longest_black_frames = max(longest_black_frames, black_run)
            else:
                black_run = 0
            if first is None:
                first = frame.copy()
            if prev is not None:
                delta = np.abs(frame.astype(np.int16) - prev.astype(np.int16))
                max_diff = int(delta.max())
                mean_diff = float(delta.mean())
                neighbour_diffs.append(mean_diff)
                if max_diff < freeze_diff:
                    freeze_run += 1
                    longest_freeze_frames = max(longest_freeze_frames, freeze_run + 1)
                else:
                    freeze_run = 0
            prev = frame
            last = frame
    finally:
        proc.stdout.close()
        err = proc.stderr.read().decode("utf-8", "replace")
        proc.wait()
    if proc.returncode != 0 or decoded == 0:
        sys.exit("ffmpeg could not decode %s:\n%s" % (path, err.strip()))
    if decoded and longest_freeze_frames == 0:
        longest_freeze_frames = 1
    seam = None
    if first is not None and last is not None and decoded >= 2:
        seam_diff = float(np.abs(last.astype(np.int16) - first.astype(np.int16)).mean())
        edge = neighbour_diffs[:3] + neighbour_diffs[-3:]
        neighbour = max(edge) if edge else 0.0
        seam = {"diff": seam_diff, "neighbour": neighbour}
    freeze_s = longest_freeze_frames / fps if fps else 0.0
    black_s = longest_black_frames / fps if fps else 0.0
    return {
        "decoded": decoded,
        "longest_freeze_s": freeze_s,
        "longest_freeze_frames": longest_freeze_frames,
        "longest_black_s": black_s,
        "longest_black_frames": longest_black_frames,
        "darkest_mean": darkest_mean,
        "seam": seam,
    }


def measure_loudness(path):
    result = run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", path,
        "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-",
    ])
    text = result.stderr
    summary = text[text.rfind("Summary:"):] if "Summary:" in text else text
    integrated = None
    peak = None
    match_i = re.search(r"I:\s+(-?inf|-?[0-9.]+)\s+LUFS", summary)
    if match_i and match_i.group(1) != "-inf":
        integrated = float(match_i.group(1))
    match_tp = re.search(r"True peak:\s+Peak:\s+(-?inf|-?[0-9.]+)\s+dB", summary, re.S)
    if not match_tp:
        match_tp = re.search(r"Peak:\s+(-?inf|-?[0-9.]+)\s+dB", summary)
    if match_tp and match_tp.group(1) != "-inf":
        peak = float(match_tp.group(1))
    if integrated is None and peak is None:
        sys.exit("could not read EBU R128 loudness from ffmpeg:\n%s" % text[-600:])
    return {"lufs": integrated, "peak": peak, "raw": summary.strip()}


def check(name, passed, measured, limit):
    return {
        "name": name,
        "result": "PASS" if passed else "FAIL",
        "measured": measured,
        "limit": limit,
        "pass": bool(passed),
    }


def fmt_num(value, digits=2, suffix=""):
    if value is None:
        return "n/a"
    if isinstance(value, float) and (math.isinf(value) or math.isnan(value)):
        return "n/a"
    return ("%." + str(digits) + "f%s") % (value, suffix)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--preset", choices=sorted(PRESETS), default="reel")
    ap.add_argument("--json", action="store_true", help="print a JSON report instead of the table")
    ap.add_argument("--max-freeze", type=float)
    ap.add_argument("--max-black", type=float)
    ap.add_argument("--lufs", type=float)
    ap.add_argument("--lufs-tol", type=float)
    ap.add_argument("--peak", type=float)
    ap.add_argument("--expect-duration", type=float)
    ap.add_argument("--expect-fps", type=float)
    ap.add_argument("--expect-aspect", help="required display ratio W:H; defaults to 9:16 for reel")
    ap.add_argument("--freeze-diff", type=int)
    ap.add_argument("--black-mean", type=float)
    ap.add_argument("--seam", action="store_true", help="also check the last-to-first loop seam")
    ap.add_argument("--allow-silent", action="store_true", help="skip loudness checks when the file has no audio")
    args = ap.parse_args()
    for name in ("expect_fps", "expect_duration"):
        value = getattr(args, name)
        if value is not None and (not math.isfinite(value) or value <= 0):
            ap.error(name.replace("_", "-") + " must be finite and positive")
    expected_aspect = args.expect_aspect or ("9:16" if args.preset == "reel" else None)
    ar = None
    if expected_aspect is not None:
        match = re.fullmatch(r"([1-9]\d*):([1-9]\d*)", expected_aspect)
        if not match:
            ap.error("--expect-aspect must be two positive integers W:H")
        ar = tuple(map(int, match.groups()))

    need_tool("ffmpeg")
    need_tool("ffprobe")

    cfg = dict(PRESETS[args.preset])
    if args.max_freeze is not None:
        cfg["max_freeze"] = args.max_freeze
    if args.max_black is not None:
        cfg["max_black"] = args.max_black
    if args.lufs is not None:
        cfg["lufs"] = args.lufs
    if args.lufs_tol is not None:
        cfg["lufs_tol"] = args.lufs_tol
    if args.peak is not None:
        cfg["peak"] = args.peak
    if args.freeze_diff is not None:
        cfg["freeze_diff"] = args.freeze_diff
    if args.black_mean is not None:
        cfg["black_mean"] = args.black_mean
    if args.seam:
        cfg["seam"] = True
    if args.allow_silent:
        cfg["require_audio"] = False

    info = probe(args.src)
    fps = info["fps"]
    if not fps:
        sys.exit("could not read frame rate from %s" % args.src)
    picture = measure_picture(
        args.src, info["width"], info["height"], fps, cfg["freeze_diff"], cfg["black_mean"]
    )
    frames = picture["decoded"]
    duration = info["duration"] if info["duration"] is not None else (frames / fps if fps else 0.0)
    expected_frames = int(round(duration * fps)) if duration is not None else None
    if args.expect_duration is not None:
        expected_frames = int(round(args.expect_duration * (args.expect_fps or fps)))
        duration_for_frames = args.expect_duration
    else:
        duration_for_frames = duration

    checks = []
    if args.expect_fps is not None:
        checks.append(check("fps", abs(fps - args.expect_fps) <= 0.01,
                            "%s fps" % fmt_num(fps, 3),
                            "%s fps ± 0.01" % fmt_num(args.expect_fps, 3)))
    if ar is not None:
        # Delivery masters use square pixels with upright pixels, not rotation metadata.
        aspect_ok = (info["width"] * ar[1] == info["height"] * ar[0]
                     and info["sar"] in ("1:1", "N/A", "0:1")
                     and info["rotation"] % 360 == 0)
        checks.append(check("aspect", aspect_ok,
                            "%dx%d; SAR %s; rotation %s" %
                            (info["width"], info["height"], info["sar"], info["rotation"]),
                            expected_aspect + "; upright square pixels"))
    frame_ok = (expected_frames is not None and abs(frames - expected_frames) <= 1
                and (info["frames"] is None or frames == info["frames"]))
    checks.append(check(
        "frames",
        frame_ok,
        "%d frames / %s s" % (frames, fmt_num(duration_for_frames, 3)),
        "expected %s ± 1" % (expected_frames if expected_frames is not None else "n/a"),
    ))
    if args.expect_duration is not None:
        dur_ok = duration is not None and abs(duration - args.expect_duration) <= (1.5 / fps)
        checks.append(check(
            "duration",
            dur_ok,
            "%s s" % fmt_num(duration, 3),
            "%s s ± 1.5 frames" % fmt_num(args.expect_duration, 3),
        ))
    freeze_ok = picture["longest_freeze_s"] <= cfg["max_freeze"] + 1e-6
    checks.append(check(
        "freeze",
        freeze_ok,
        "longest freeze %s s (%d frame%s)" % (
            fmt_num(picture["longest_freeze_s"], 2),
            picture["longest_freeze_frames"],
            "" if picture["longest_freeze_frames"] == 1 else "s",
        ),
        "<= %s s" % fmt_num(cfg["max_freeze"], 2),
    ))
    black_ok = picture["longest_black_s"] <= cfg["max_black"] + 1e-6
    checks.append(check(
        "black",
        black_ok,
        "longest black run %s s; darkest mean %s/255" % (
            fmt_num(picture["longest_black_s"], 2), fmt_num(picture["darkest_mean"], 1)
        ),
        "<= %s s at mean <= %s/255" % (fmt_num(cfg["max_black"], 2), fmt_num(cfg["black_mean"], 1)),
    ))

    loudness = None
    if info["has_audio"]:
        loudness = measure_loudness(args.src)
        lufs_ok = loudness["lufs"] is not None and abs(loudness["lufs"] - cfg["lufs"]) <= cfg["lufs_tol"] + 1e-6
        checks.append(check(
            "loudness",
            lufs_ok,
            "%s LUFS" % fmt_num(loudness["lufs"], 1),
            "%s ± %s LUFS" % (fmt_num(cfg["lufs"], 1), fmt_num(cfg["lufs_tol"], 1)),
        ))
        peak_ok = loudness["peak"] is not None and loudness["peak"] <= cfg["peak"] + 1e-6
        checks.append(check(
            "true peak",
            peak_ok,
            "%s dBTP" % fmt_num(loudness["peak"], 1),
            "<= %s dBTP" % fmt_num(cfg["peak"], 1),
        ))
    elif cfg["require_audio"]:
        checks.append(check("loudness", False, "no audio stream", "narrated export needs audio"))
        checks.append(check("true peak", False, "no audio stream", "<= %s dBTP" % fmt_num(cfg["peak"], 1)))
    else:
        checks.append(check("loudness", True, "skipped (silent allowed)", "audio optional"))
        checks.append(check("true peak", True, "skipped (silent allowed)", "audio optional"))

    if cfg["seam"] and picture["seam"]:
        seam = picture["seam"]
        limit = 1.5 * seam["neighbour"] if seam["neighbour"] > 0 else 1.5
        seam_ok = seam["diff"] <= limit + 1e-6
        checks.append(check(
            "loop seam",
            seam_ok,
            "last-to-first mean diff %s" % fmt_num(seam["diff"], 2),
            "<= 1.5 x neighbour %s" % fmt_num(seam["neighbour"], 2),
        ))

    passed = all(item["pass"] for item in checks)
    report = {
        "file": args.src,
        "preset": args.preset,
        "width": info["width"],
        "height": info["height"],
        "fps": fps,
        "expected_fps": args.expect_fps,
        "expected_aspect": expected_aspect,
        "frames": frames,
        "duration": duration,
        "pass": passed,
        "checks": checks,
        "picture": {
            "longest_freeze_s": picture["longest_freeze_s"],
            "longest_black_s": picture["longest_black_s"],
            "darkest_mean": picture["darkest_mean"],
        },
        "audio": loudness,
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        aspect = "%d:%d" % (info["width"], info["height"])
        print("Export QA  %s" % args.src)
        print("preset     %s" % args.preset)
        print("picture    %dx%d  %s fps  %s" % (info["width"], info["height"], fmt_num(fps, 3), aspect))
        print()
        print("%-12s %-6s %-62s %s" % ("CHECK", "RESULT", "MEASURED", "LIMIT"))
        for item in checks:
            print("%-12s %-6s %-62s %s" % (item["name"], item["result"], item["measured"], item["limit"]))
        print()
        print("QA %s" % ("PASS" if passed else "FAIL"))
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
