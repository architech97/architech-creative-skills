#!/usr/bin/env python3
"""Check README media: GIF budgets, SVG safety and motion, and image alt text.

    python3 check_readme_media.py [ROOT] [--gif-mb 3] [--gif-seconds 8] [--svg-kb 300]

Fails (exit 1) on: a GIF over the size or length budget, an SVG with a script,
an event handler or an external reference, an animated SVG without a
reduced-motion rule, and Markdown or HTML images with no alt text.
"""
import argparse
import re
import sys
from pathlib import Path

SKIP = {".git", "node_modules", "dist", "__pycache__"}


def files(root, suffixes):
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in suffixes and not SKIP & set(path.parts):
            yield path


def gif_info(path):
    from PIL import Image
    with Image.open(path) as im:
        frames, total = 0, 0
        try:
            while True:
                frames += 1
                total += im.info.get("duration", 100)
                im.seek(im.tell() + 1)
        except EOFError:
            pass
        return frames, total / 1000.0, im.size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--gif-mb", type=float, default=3.0)
    ap.add_argument("--gif-seconds", type=float, default=8.0)
    ap.add_argument("--svg-kb", type=float, default=300.0)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    issues, notes = [], []

    for gif in files(root, {".gif"}):
        rel = gif.relative_to(root)
        mb = gif.stat().st_size / 1e6
        frames, seconds, size = gif_info(gif)
        notes.append(f"{rel}: {size[0]}x{size[1]}, {frames} frames, {seconds:.1f}s, {mb:.2f} MB")
        if mb > args.gif_mb:
            issues.append(f"{rel}: {mb:.2f} MB is over {args.gif_mb} MB")
        if seconds > args.gif_seconds:
            issues.append(f"{rel}: {seconds:.1f}s is longer than {args.gif_seconds}s")

    for svg in files(root, {".svg"}):
        rel = svg.relative_to(root)
        text = svg.read_text(encoding="utf-8", errors="replace")
        kb = svg.stat().st_size / 1000
        if kb > args.svg_kb:
            issues.append(f"{rel}: {kb:.0f} KB is over {args.svg_kb:.0f} KB")
        if re.search(r"<script\b", text, re.I):
            issues.append(f"{rel}: contains <script>")
        if re.search(r"\son[a-z]+\s*=", text, re.I):
            issues.append(f"{rel}: contains an event handler attribute")
        if re.search(r"(?:xlink:)?href\s*=\s*[\"']https?://", text, re.I) or re.search(r"url\(\s*[\"']?https?://", text, re.I):
            issues.append(f"{rel}: references an external resource")
        animated = re.search(r"@keyframes|<animate|<animateTransform|<animateMotion|<set\b", text)
        if animated and "prefers-reduced-motion" not in text:
            issues.append(f"{rel}: animated but has no prefers-reduced-motion rule")

    for md in files(root, {".md"}):
        rel = md.relative_to(root)
        text = md.read_text(encoding="utf-8")
        text = re.sub(r"(?s)```.*?```", "", text)
        text = re.sub(r"`[^`\n]+`", "", text)  # inline code is not an image
        for m in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)", text):
            if not m.group(1).strip():
                issues.append(f"{rel}: image without alt text: {m.group(2)}")
        for m in re.finditer(r"<img\b[^>]*>", text, re.I):
            alt = re.search(r"\balt\s*=\s*([\"'])(.*?)\1", m.group(0), re.S)
            if not alt or not alt.group(2).strip():
                issues.append(f"{rel}: <img> without alt text")

    for note in notes:
        print(note)
    if issues:
        print("\n".join("FAIL " + i for i in issues))
        sys.exit(1)
    print(f"PASS: README media checks under {root.name}")


if __name__ == "__main__":
    main()
