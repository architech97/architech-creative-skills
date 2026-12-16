#!/usr/bin/env python3
"""Turn word timestamps into a cue table for motion graphics.

Input: a JSON file with words, either a flat list of {"word", "start", "end"}
or a transcript with segments that each hold a "words" list (faster-whisper,
WhisperX and similar tools write one of these shapes).

Each --cue is WORD:KIND or WORD:KIND=ASSET. Add #N to the word for its Nth
occurrence, for example light#2:stroke.

Output (stdout): a JSON list of cues sorted by frame, with the frame to start
on (a few frames before the word, see --lead) and the word's end frame.
Exits 1 if a cue word is missing; warns on stderr when cues are too close.
"""
import argparse
import json
import re
import sys


def load_words(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("segments", data.get("words", []))
    words = []
    for item in data:
        if isinstance(item, dict) and "words" in item:
            words.extend(item["words"])
        else:
            words.append(item)
    return [w for w in words if "start" in w and "end" in w]


def clean(text):
    return re.sub(r"[^a-z0-9']", "", text.lower())


def parse_cue(spec):
    word, sep, rest = spec.partition(":")
    if not sep or not word or not rest:
        raise SystemExit(f"Bad --cue {spec!r}; use WORD:KIND or WORD:KIND=ASSET")
    occurrence = 1
    if "#" in word:
        word, n = word.split("#", 1)
        occurrence = int(n)
    kind, _, asset = rest.partition("=")
    return clean(word), occurrence, kind, asset or None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("words")
    ap.add_argument("--cue", action="append", required=True)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--lead", type=int, default=2, help="frames before the word")
    ap.add_argument("--min-gap", type=float, default=1.0, help="seconds between cues")
    args = ap.parse_args()

    words = load_words(args.words)
    cues, missing = [], []
    for spec in args.cue:
        target, occurrence, kind, asset = parse_cue(spec)
        hits = [w for w in words if clean(w["word"]) == target]
        if len(hits) < occurrence:
            missing.append(spec)
            continue
        w = hits[occurrence - 1]
        cues.append({
            "word": w["word"].strip(),
            "kind": kind,
            "asset": asset,
            "time": round(float(w["start"]), 3),
            "frame": max(0, round(float(w["start"]) * args.fps) - args.lead),
            "endFrame": round(float(w["end"]) * args.fps),
        })
    if missing:
        sys.exit("Cue word not found: " + ", ".join(missing))
    cues.sort(key=lambda c: c["frame"])
    for a, b in zip(cues, cues[1:]):
        if b["time"] - a["time"] < args.min_gap:
            print(f"warning: {a['word']!r} and {b['word']!r} are "
                  f"{b['time'] - a['time']:.2f}s apart (min {args.min_gap}s)", file=sys.stderr)
    json.dump(cues, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
