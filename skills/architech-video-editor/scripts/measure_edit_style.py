#!/usr/bin/env python3
"""Summarize manually annotated approved edits; never analyze or generate media."""
import argparse
import json
import math
from pathlib import Path
from statistics import median


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label}: finite number required")
    return value


def summarize(data):
    if not isinstance(data, dict) or not isinstance(data.get("clips"), list) or not data["clips"]:
        raise ValueError("clips: non-empty list required")
    modes = {}
    seen = set()
    excluded = 0
    for clip in data["clips"]:
        if not isinstance(clip, dict):
            raise ValueError("clip must be an object")
        cid, fmt, status = (clip.get(k) for k in ("id", "format", "status"))
        if not all(isinstance(v, str) and v.strip() for v in (cid, fmt, status)) or cid in seen:
            raise ValueError("clip IDs must be distinct; format and status are required")
        seen.add(cid)
        if status not in {"approved", "reference", "rejected"}:
            raise ValueError(f"{cid}: invalid status")
        if status != "approved":
            excluded += 1
            continue
        length = number(clip.get("duration_s"), f"{cid} duration")
        fps = number(clip.get("fps"), f"{cid} fps")
        beats = clip.get("beats")
        if length <= 0 or fps <= 0 or not isinstance(beats, list) or not beats:
            raise ValueError(f"{cid}: positive duration/fps and beats required")
        group = modes.setdefault(fmt, {"clips": 0, "lengths": [], "captions": [], "unknown": 0, "motion": {}})
        group["clips"] += 1
        end = 0.0
        for beat in beats:
            if not isinstance(beat, dict):
                raise ValueError(f"{cid}: beat must be an object")
            start = number(beat.get("start_s"), f"{cid} start")
            stop = number(beat.get("end_s"), f"{cid} end")
            # Permit decimal rounding, not entire missing frames.
            if start < 0 or abs(start - end) > 0.5/fps or stop <= start or stop > length + 0.5/fps:
                raise ValueError(f"{cid}: invalid, overlapping or discontinuous beat")
            end = stop
            group["lengths"].append(stop - start)
            words = beat.get("caption_words")
            if words is None:
                group["unknown"] += 1
            elif isinstance(words, bool) or not isinstance(words, int) or words < 0:
                raise ValueError(f"{cid}: caption_words must be non-negative integer or null")
            else:
                group["captions"].append(words)
            motion = beat.get("motion", "unknown")
            if not isinstance(motion, str) or not motion.strip():
                raise ValueError(f"{cid}: invalid motion category")
            group["motion"][motion] = group["motion"].get(motion, 0) + 1
        if abs(end - length) > 0.5/fps:
            raise ValueError(f"{cid}: beats do not cover the annotated duration")
    if not modes:
        raise ValueError("no approved samples; no profile can be measured")
    result = {}
    for fmt, g in sorted(modes.items()):
        spans = g["lengths"]
        result[fmt] = {"approved_clips": g["clips"], "beats": len(spans),
                       "min_beat_s": round(min(spans), 3), "median_beat_s": round(median(spans), 3),
                       "max_beat_s": round(max(spans), 3), "caption_beats_observed": len(g["captions"]),
                       "caption_beats_unknown": g["unknown"],
                       "median_caption_words": median(g["captions"]) if g["captions"] else None,
                       "motion_counts": g["motion"]}
    return {"interpretation": "annotation statistics only; no media inspection or quality claim",
            "excluded_nonapproved_clips": excluded, "formats": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        result = summarize(json.loads(args.observations.read_text(encoding="utf-8")))
    except (OSError, ValueError) as err:
        parser.exit(1, f"Invalid annotations: {err}\n")
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
