#!/usr/bin/env python3
"""Check colour contrast (WCAG 2.x) for named pairs, and print a modular type scale.

    python3 palette_check.py --pair ink=#2a2420:paper=#f3eee6 [--pair ...] [--json]
    python3 palette_check.py --scale 16 1.333 [--steps 6]

A pair is FG_NAME=#hex:BG_NAME=#hex. For each pair the ratio is printed with
AA / AAA results for normal and large text, and for failing pairs the nearest
shade of the foreground (same hue, lighter or darker) that reaches 4.5:1.
Exit code 1 if any pair fails AA for normal text.
"""
import argparse
import colorsys
import json
import sys


def parse_hex(value):
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6:
        raise ValueError(f"not a hex colour: {value}")
    return tuple(int(v[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{round(c * 255):02x}" for c in rgb)


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def nearest_passing(fg, bg, target=4.5):
    """Walk the foreground's lightness away from the background until it passes."""
    h, l, s = colorsys.rgb_to_hls(*fg)
    darker = luminance(bg) > 0.18
    for step in range(1, 101):
        nl = max(0.0, l - step / 100) if darker else min(1.0, l + step / 100)
        cand = colorsys.hls_to_rgb(h, nl, s)
        if ratio(cand, bg) >= target:
            return cand
    return None


def check(pair):
    fg_part, _, bg_part = pair.partition(":")
    fg_name, _, fg_hex = fg_part.partition("=")
    bg_name, _, bg_hex = bg_part.partition("=")
    fg, bg = parse_hex(fg_hex), parse_hex(bg_hex)
    r = ratio(fg, bg)
    result = {
        "pair": f"{fg_name} on {bg_name}", "fg": to_hex(fg), "bg": to_hex(bg), "ratio": round(r, 2),
        "AA_text": r >= 4.5, "AA_large": r >= 3.0, "AAA_text": r >= 7.0, "AAA_large": r >= 4.5,
    }
    if r < 4.5:
        fix = nearest_passing(fg, bg)
        result["suggest"] = to_hex(fix) if fix else None
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", action="append", default=[])
    ap.add_argument("--scale", nargs=2, type=float, metavar=("BASE", "RATIO"))
    ap.add_argument("--steps", type=int, default=6)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if not args.pair and not args.scale:
        ap.error("give --pair and/or --scale")

    results = [check(p) for p in args.pair]
    scale = []
    if args.scale:
        base, step = args.scale
        scale = [round(base * step ** i, 1) for i in range(-1, args.steps)]
    if args.json:
        json.dump({"pairs": results, "scale": scale}, sys.stdout, indent=1)
        print()
    else:
        for r in results:
            mark = "PASS" if r["AA_text"] else ("LARGE ONLY" if r["AA_large"] else "FAIL")
            extra = f"  try {r['suggest']}" if r.get("suggest") else ""
            print(f"{mark:10} {r['ratio']:>5}:1  {r['pair']} ({r['fg']} on {r['bg']}){extra}")
        if scale:
            print("type scale (px): " + ", ".join(str(s) for s in scale))
    sys.exit(0 if all(r["AA_text"] for r in results) else 1)


if __name__ == "__main__":
    main()
