#!/usr/bin/env python3
"""Build a time-coded video prompt from a JSON shot spec, and check its beats.

    python3 beat_prompt.py spec.json [--json] [--min-beat 1.5] [--max-beats 4]

Checks: beats start at 0, end at the duration, don't overlap or leave gaps,
are at least --min-beat seconds, and there are no more than --max-beats.
Exits 1 and lists every problem if a check fails.
"""
import argparse
import json
import sys


def fmt(t):
    return f"{t:g}s"


def check(spec, min_beat, max_beats):
    problems = []
    duration = float(spec.get("duration", 0))
    beats = spec.get("beats", [])
    if duration <= 0:
        problems.append("duration must be a positive number of seconds")
    if not beats:
        problems.append("at least one beat is needed")
    if len(beats) > max_beats:
        problems.append(f"{len(beats)} beats; keep it to {max_beats} or fewer")
    reached = 0.0
    for i, b in enumerate(beats, 1):
        start, end = float(b["from"]), float(b["to"])
        if abs(start - reached) > 1e-6:
            kind = "overlaps the previous beat" if start < reached else "leaves a gap"
            problems.append(f"beat {i} starts at {fmt(start)} and {kind} (expected {fmt(reached)})")
        if end - start < min_beat:
            problems.append(f"beat {i} is {end - start:g}s; beats under {min_beat:g}s rarely register")
        if not b.get("camera"):
            problems.append(f"beat {i} has no camera move")
        reached = end
    if beats and abs(reached - duration) > 1e-6:
        problems.append(f"beats end at {fmt(reached)} but the shot is {fmt(duration)}")
    if not spec.get("locks"):
        problems.append("no locks: name what must not change")
    return problems


def build(spec):
    lines = [f"{spec.get('aspect', '16:9')}, {fmt(float(spec['duration']))}. {spec.get('frame', '')}".strip()]
    lines.append(spec["subject"])
    for b in spec["beats"]:
        parts = [f"Camera: {b['camera']}."]
        if b.get("action"):
            parts.append(f"{b['action'][0].upper()}{b['action'][1:]}.")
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
    with open(args.spec, encoding="utf-8") as f:
        spec = json.load(f)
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
