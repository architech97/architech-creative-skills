#!/usr/bin/env python3
"""Lint a JSON screen spec for app design basics.

    python3 screen_spec_check.py spec.json [--json]

Checks per screen: required states (default, loading, empty, error; offline if
"syncs" is not false), touch targets of interactive elements (44 pt iOS, 48 dp
Android, 44 px web), body text size (17 pt / 16 sp / 16 px) for text, inputs and
buttons, contrast of fg/bg pairs (4.5:1, or 3:1 at 24+), one primary action at
most, and accessible labels on icon-only buttons. Exit 1 on any failure.
"""
import argparse
import json
import sys

TARGET = {"ios": 44, "android": 48, "web": 44}
BODY = {"ios": 17, "android": 16, "web": 16}
SMALLEST = {"ios": 11, "android": 12, "web": 12}
INTERACTIVE = {"button", "link", "input", "toggle", "tab", "checkbox", "icon-button"}
REQUIRED = ["default", "loading", "empty", "error"]


def lum(hexstr):
    h = hexstr.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def check(spec):
    platform = spec.get("platform", "ios")
    if platform not in TARGET:
        return [f"unknown platform {platform!r}"]
    fails = []
    for screen in spec.get("screens", []):
        name = screen.get("name", "?")
        states = set(screen.get("states", []))
        need = REQUIRED + ([] if screen.get("syncs") is False else ["offline"])
        for st in need:
            if st not in states:
                fails.append(f"{name}: missing '{st}' state")
        primaries = [e.get("id") for e in screen.get("elements", []) if e.get("primary")]
        if len(primaries) > 1:
            fails.append(f"{name}: {len(primaries)} primary actions ({', '.join(map(str, primaries))}); keep one")
        for e in screen.get("elements", []):
            eid, role = e.get("id", "?"), e.get("role", "")
            if role in INTERACTIVE:
                w, h = e.get("width"), e.get("height")
                if w is None or h is None:
                    fails.append(f"{name}/{eid}: interactive element has no width/height")
                elif min(w, h) < TARGET[platform]:
                    fails.append(f"{name}/{eid}: target {w}x{h} is under {TARGET[platform]}x{TARGET[platform]}")
                if role in ("button", "icon-button") and not (e.get("text") or e.get("label")) and e.get("text_size") is None:
                    fails.append(f"{name}/{eid}: icon-only button needs an accessible label")
            size = e.get("text_size")
            if size is not None:
                if role in ("text", "caption", "label") and size < SMALLEST[platform]:
                    fails.append(f"{name}/{eid}: text {size} is under the smallest readable {SMALLEST[platform]}")
                if role in ("body", "input", "button") and size < BODY[platform]:
                    fails.append(f"{name}/{eid}: {role} text {size} is under body size {BODY[platform]}")
            if e.get("fg") and e.get("bg"):
                need_ratio = 3.0 if (size or 0) >= 24 else 4.5
                r = contrast(e["fg"], e["bg"])
                if r < need_ratio:
                    fails.append(f"{name}/{eid}: contrast {r:.2f}:1 is under {need_ratio}:1")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    with open(args.spec, encoding="utf-8") as f:
        spec = json.load(f)
    fails = check(spec)
    if args.json:
        json.dump({"pass": not fails, "failures": fails}, sys.stdout, indent=1)
        print()
    else:
        print("\n".join("FAIL " + x for x in fails) if fails else
              f"PASS: {len(spec.get('screens', []))} screen(s) on {spec.get('platform', 'ios')}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
