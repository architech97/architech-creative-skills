#!/usr/bin/env python3
"""Build a time-coded video prompt from a JSON shot spec, and check its beats.

    python3 beat_prompt.py spec.json [--json] [--min-beat 1.5] [--max-beats 4]

Checks: beats start at 0, end at the duration, don't overlap or leave gaps,
are at least --min-beat seconds, and there are no more than --max-beats.
Exits 1 and lists every problem if a check fails.
"""
import argparse
import json
import math
import sys


def fmt(t):
    return f"{t:g}s"


def number(value):
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value))


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def text_list(value):
    return isinstance(value, list) and all(nonempty(v) for v in value)


def check(spec, min_beat, max_beats):
    problems = []
    if not number(min_beat) or min_beat <= 0 or max_beats < 1:
        return ["min-beat and max-beats must be positive and finite"]
    if not isinstance(spec, dict):
        return ["shot spec must be a JSON object"]
    duration = spec.get("duration")
    beats = spec.get("beats")
    if not number(duration) or duration <= 0:
        problems.append("duration must be a finite positive number of seconds")
    if not nonempty(spec.get("subject")):
        problems.append("subject must be nonempty text")
    for key in ("aspect", "frame", "light"):
        if key in spec and not nonempty(spec[key]):
            problems.append(f"{key} must be nonempty text when supplied")
    if not text_list(spec.get("locks")) or not spec["locks"]:
        problems.append("locks must be a nonempty list of text entries")
    if "avoid" in spec and not text_list(spec["avoid"]):
        problems.append("avoid must be a list of text entries")
    if not isinstance(beats, list) or not beats:
        return problems + ["beats must be a nonempty list"]
    if len(beats) > max_beats:
        problems.append(f"{len(beats)} beats; keep it to {max_beats} or fewer")
    reached = 0.0
    for i, b in enumerate(beats, 1):
        if not isinstance(b, dict):
            problems.append(f"beat {i} must be an object")
            continue
        for key in ("camera", "action", "sound", "light"):
            if (key == "camera" or key in b) and not nonempty(b.get(key)):
                problems.append(f"beat {i}: {key} must be nonempty text")
        start, end = b.get("from"), b.get("to")
        if not number(start) or not number(end):
            problems.append(f"beat {i}: from/to must be finite numbers")
            continue
        if start < 0 or end <= start:
            problems.append(f"beat {i}: expected 0 <= from < to")
        if abs(start - reached) > 1e-6:
            kind = "overlaps the previous beat" if start < reached else "leaves a gap"
            problems.append(f"beat {i} starts at {fmt(start)} and {kind} (expected {fmt(reached)})")
        if end - start < min_beat:
            problems.append(f"beat {i} is {end - start:g}s; beats under {min_beat:g}s rarely register")
        reached = end
    if number(duration) and abs(reached - duration) > 1e-6:
        problems.append(f"beats end at {fmt(reached)} but the shot is {fmt(duration)}")
    return problems


def build(spec):
    lines = [f"{spec.get('aspect', '16:9')}, {fmt(float(spec['duration']))}. {spec.get('frame', '')}".strip()]
    lines.append(spec["subject"])
    for b in spec["beats"]:
        parts = [f"Camera: {b['camera']}."]
        if b.get("action"):
            parts.append(f"{b['action'][0].upper()}{b['action'][1:]}.")
        if b.get("light"):
            parts.append(f"Light: {b['light']}.")
        if b.get("sound"):
            parts.append(f"Sound: {b['sound']}.")
        lines.append(f"[{fmt(float(b['from']))}-{fmt(float(b['to']))}] " + " ".join(parts))
    if spec.get("light"):
        lines.append(f"Light: {spec['light']}.")
    lines.append("Keep exactly as in the reference: " + "; ".join(spec["locks"]) + ".")
    if spec.get("avoid"):
        lines.append("Avoid: " + ", ".join(spec["avoid"]) + ".")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-beat", type=float, default=1.5)
    ap.add_argument("--max-beats", type=int, default=4)
    args = ap.parse_args()
    try:
        with open(args.spec, encoding="utf-8") as f:
            spec = json.load(f)
    except (OSError, ValueError) as err:
        ap.exit(1, f"Invalid shot spec: {err}\n")
    problems = check(spec, args.min_beat, args.max_beats)
    if problems:
        print("\n".join("FAIL " + p for p in problems), file=sys.stderr)
        sys.exit(1)
    prompt = build(spec)
    if args.json:
        json.dump({"prompt": prompt, "checks": "pass", "beats": len(spec["beats"])}, sys.stdout, indent=1)
        print()
    else:
        print(prompt)


if __name__ == "__main__":
    main()
