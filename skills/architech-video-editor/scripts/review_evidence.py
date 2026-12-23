#!/usr/bin/env python3
"""Build a compact visual-review evidence pack from a finished export.

Usage:
  python3 review_evidence.py INPUT.mp4 --out DIR
                             [--frames 24] [--cols 6] [--seam]
                             [--model STILL] [--render STILL]
                             [--squint 160]

Writes:
  DIR/sheet.jpg     evenly spaced contact sheet with a time under each tile
  DIR/squint.jpg    greyscale strip of the same frames at 160 px wide
  DIR/corners.jpg   four corner crops from the middle frame, for watermark checks
  DIR/safe.jpg      middle frame with caption and platform safe zones drawn
  DIR/seam.jpg      last frame, first frame, and a x8 difference (only with --seam)
  DIR/outline.jpg   model edges over the render (only with --model and --render)
  DIR/review.md     numbered-fix table: time | issue | measured number | owner

Needs ffmpeg, ffprobe and Pillow. The pack is evidence for a reviewer; it does
not replace watching the export.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageChops, ImageEnhance
except ImportError:
    sys.exit("Pillow is required: pip install pillow")


def need_tool(name):
    if not shutil.which(name):
        sys.exit("%s is required on PATH" % name)


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit("command failed: %s\n%s" % (" ".join(cmd), result.stderr.strip()))
    return result


def probe_video(path):
    result = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
        "-show_entries", "stream=avg_frame_rate,r_frame_rate,nb_read_frames,nb_frames,duration:format=duration",
        "-of", "json", path,
    ])
    data = json.loads(result.stdout)
    stream = data["streams"][0]
    rate = stream.get("avg_frame_rate") or stream.get("r_frame_rate") or "30/1"
    if "/" in rate:
        num, den = rate.split("/", 1)
        fps = float(num) / float(den) if float(den) else 30.0
    else:
        fps = float(rate)
    frames = stream.get("nb_read_frames") or stream.get("nb_frames")
    duration = stream.get("duration") or data.get("format", {}).get("duration")
    return {
        "fps": fps,
        "frames": int(frames) if frames not in (None, "N/A") else None,
        "duration": float(duration),
    }


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def extract_frame_index(src, index, dest):
    run([
        "ffmpeg", "-v", "error", "-y", "-i", src,
        "-vf", "select=eq(n\\,%d)" % index,
        "-frames:v", "1", "-update", "1", dest,
    ])
    if not os.path.isfile(dest) or os.path.getsize(dest) == 0:
        sys.exit("could not extract frame %d from %s" % (index, src))


def label_bar(img, text, fill=(0, 0, 0), ink=(255, 255, 255)):
    canvas = Image.new("RGB", (img.width, img.height + 22), fill)
    canvas.paste(img, (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.text((4, img.height + 4), text, fill=ink, font=font(12))
    return canvas


def contact_sheet(frames, cols, tile_w):
    tiles = []
    for path, stamp in frames:
        im = Image.open(path).convert("RGB")
        h = max(1, round(im.height * tile_w / im.width))
        tiles.append(label_bar(im.resize((tile_w, h), Image.LANCZOS), stamp))
    rows = (len(tiles) + cols - 1) // cols
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (cols * tw + 8, rows * th + 8), (24, 22, 20))
    for i, tile in enumerate(tiles):
        r, c = divmod(i, cols)
        sheet.paste(tile, (4 + c * tw, 4 + r * th))
    return sheet


def squint_strip(frames, width):
    tiles = []
    for path, stamp in frames:
        im = ImageOps.grayscale(Image.open(path).convert("RGB"))
        h = max(1, round(im.height * width / im.width))
        tiles.append(label_bar(im.convert("RGB").resize((width, h), Image.LANCZOS), stamp, fill=(40, 40, 40)))
    tw, th = tiles[0].size
    strip = Image.new("RGB", (len(tiles) * tw + 8, th + 8), (24, 22, 20))
    for i, tile in enumerate(tiles):
        strip.paste(tile, (4 + i * tw, 4))
    return strip


def corner_sheet(frame_path):
    im = Image.open(frame_path).convert("RGB")
    cw, ch = max(24, im.width // 6), max(24, im.height // 6)
    boxes = [
        (0, 0, cw, ch, "top-left"),
        (im.width - cw, 0, im.width, ch, "top-right"),
        (0, im.height - ch, cw, im.height, "bottom-left"),
        (im.width - cw, im.height - ch, im.width, im.height, "bottom-right"),
    ]
    tiles = []
    for box in boxes:
        crop = im.crop(box[:4]).resize((cw * 2, ch * 2), Image.NEAREST)
        tiles.append(label_bar(crop, box[4]))
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (2 * tw + 8, 2 * th + 8), (24, 22, 20))
    for i, tile in enumerate(tiles):
        r, c = divmod(i, 2)
        sheet.paste(tile, (4 + c * tw, 4 + r * th))
    return sheet


def safe_overlay(frame_path):
    im = Image.open(frame_path).convert("RGBA")
    overlay = im.copy()
    draw = ImageDraw.Draw(overlay, "RGBA")
    w, h = im.size
    # Typical vertical-reel keep-out: top UI, bottom captions/platform chrome, side edges.
    bands = [
        (0, 0, w, int(h * 0.12), (200, 40, 40, 70), "top UI"),
        (0, int(h * 0.78), w, h, (200, 40, 40, 70), "captions / UI"),
        (0, 0, int(w * 0.06), h, (200, 140, 40, 50), "left"),
        (int(w * 0.94), 0, w, h, (200, 140, 40, 50), "right"),
    ]
    for x0, y0, x1, y1, colour, name in bands:
        draw.rectangle((x0, y0, x1, y1), fill=colour)
        draw.text((x0 + 6, y0 + 6), name, fill=(255, 255, 255, 220), font=font(14))
    return overlay.convert("RGB")


def seam_image(first_path, last_path):
    first = Image.open(first_path).convert("RGB")
    last = Image.open(last_path).convert("RGB")
    if last.size != first.size:
        last = last.resize(first.size, Image.LANCZOS)
    diff = ImageChops.difference(last, first)
    boosted = ImageEnhance.Brightness(diff).enhance(8.0)
    tiles = [
        label_bar(last, "last"),
        label_bar(first, "first"),
        label_bar(boosted, "diff x8"),
    ]
    h = max(t.height for t in tiles)
    scaled = []
    for tile in tiles:
        w = max(1, round(tile.width * h / tile.height))
        scaled.append(tile.resize((w, h), Image.LANCZOS))
    sheet = Image.new("RGB", (sum(t.width for t in scaled) + 16, h + 8), (24, 22, 20))
    x = 4
    for tile in scaled:
        sheet.paste(tile, (x, 4))
        x += tile.width + 4
    hist = ImageOps.grayscale(diff).histogram()
    mean = sum(i * n for i, n in enumerate(hist)) / float(diff.width * diff.height)
    return sheet, mean


def outline_overlay(model_path, render_path):
    model = ImageOps.exif_transpose(Image.open(model_path)).convert("RGB")
    render = ImageOps.exif_transpose(Image.open(render_path)).convert("RGB")
    if model.size != render.size:
        if model.width * render.height != render.width * model.height:
            sys.exit("model and render aspect ratios differ; outline overlay skipped")
        render = render.resize(model.size, Image.LANCZOS)
    edges = ImageOps.grayscale(model).filter(ImageFilter.FIND_EDGES)
    edges = ImageOps.autocontrast(edges)
    base = ImageOps.grayscale(render).convert("RGB")
    red = Image.new("RGB", model.size, (220, 40, 40))
    overlay = Image.composite(red, base, edges.point(lambda p: 255 if p > 40 else 0))
    return overlay


def write_review(path, duration, files, seam_mean=None):
    lines = [
        "# Visual review",
        "",
        "Reviewer did not build this export. Open the evidence pack before the source.",
        "Never write 'looks good' without a number. Worst first, max 7 rows.",
        "",
        "Duration: %.3f s" % duration,
        "",
        "## Evidence",
        "",
    ]
    for name in files:
        lines.append("- `%s`" % name)
    lines += [
        "",
        "## Architecture and reel checks",
        "",
        "1. Model-versus-render outline: openings, floor lines and silhouette stay on the source edges.",
        "2. Watermark: inspect `corners.jpg`; replace a marked clip, do not paint the mark out.",
        "3. Caption and doodle collision: inspect `safe.jpg` and the contact sheet; marks stay clear of faces, captions and UI.",
        "4. Squint: on `squint.jpg` the hero still reads at 160 px wide in grey.",
        "",
        "## Numbered fixes",
        "",
        "| # | time | issue | measured number | owner |",
        "|---|---|---|---|---|",
        "| 1 |  |  |  |  |",
        "| 2 |  |  |  |  |",
        "| 3 |  |  |  |  |",
        "",
        "Could not check:",
        "",
    ]
    if seam_mean is not None:
        insert_at = lines.index("Could not check:")
        lines[insert_at:insert_at] = [
            "Loop-seam mean difference (0-255): %.2f" % seam_mean,
            "",
        ]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--out", required=True, help="output directory for the evidence pack")
    ap.add_argument("--frames", type=int, default=24)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--seam", action="store_true")
    ap.add_argument("--model", help="source model or drawing still")
    ap.add_argument("--render", help="matching render or film still")
    ap.add_argument("--squint", type=int, default=160, help="squint tile width in pixels")
    args = ap.parse_args()

    need_tool("ffmpeg")
    need_tool("ffprobe")
    if args.frames < 2:
        sys.exit("--frames must be at least 2")
    if (args.model is None) != (args.render is None):
        sys.exit("pass both --model and --render, or neither")

    os.makedirs(args.out, exist_ok=True)
    info = probe_video(args.src)
    duration = info["duration"]
    fps = info["fps"] or 30.0
    last_index = (info["frames"] - 1) if info["frames"] else max(0, int(round(duration * fps)) - 1)
    indices = []
    if args.frames == 1:
        indices = [0]
    else:
        indices = [int(round(last_index * i / (args.frames - 1))) for i in range(args.frames)]

    written = []
    with tempfile.TemporaryDirectory() as tmp:
        frames = []
        for i, index in enumerate(indices):
            dest = os.path.join(tmp, "f%02d.jpg" % i)
            extract_frame_index(args.src, index, dest)
            frames.append((dest, "%.2fs" % (index / fps)))
        sheet = contact_sheet(frames, args.cols, 160)
        sheet_path = os.path.join(args.out, "sheet.jpg")
        sheet.save(sheet_path, quality=85)
        written.append("sheet.jpg")

        squint = squint_strip(frames, args.squint)
        squint_path = os.path.join(args.out, "squint.jpg")
        squint.save(squint_path, quality=85)
        written.append("squint.jpg")

        mid = frames[len(frames) // 2][0]
        corners_path = os.path.join(args.out, "corners.jpg")
        corner_sheet(mid).save(corners_path, quality=85)
        written.append("corners.jpg")
        safe_path = os.path.join(args.out, "safe.jpg")
        safe_overlay(mid).save(safe_path, quality=85)
        written.append("safe.jpg")

        seam_mean = None
        if args.seam:
            first_path = os.path.join(tmp, "first.jpg")
            last_path = os.path.join(tmp, "last.jpg")
            extract_frame_index(args.src, 0, first_path)
            extract_frame_index(args.src, last_index, last_path)
            seam, seam_mean = seam_image(first_path, last_path)
            seam_path = os.path.join(args.out, "seam.jpg")
            seam.save(seam_path, quality=85)
            written.append("seam.jpg")

        if args.model and args.render:
            outline_path = os.path.join(args.out, "outline.jpg")
            outline_overlay(args.model, args.render).save(outline_path, quality=85)
            written.append("outline.jpg")

        review_path = os.path.join(args.out, "review.md")
        write_review(review_path, duration, written, seam_mean)
        written.append("review.md")

    print("wrote %s" % args.out)
    for name in written:
        print("  %s" % name)


if __name__ == "__main__":
    main()
