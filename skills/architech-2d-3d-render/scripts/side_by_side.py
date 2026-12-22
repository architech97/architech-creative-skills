#!/usr/bin/env python3
"""Build QA comparison images for a source drawing/model view and an AI render.

Creates (overlays only for equal aspect ratios):
  <out>_side_by_side.jpg  source and result side by side, scaled to the same height, labelled
  <out>_overlay.jpg       50% blend of source and result at the source size (shows drift)
  <out>_edges.jpg         source edges (red) over the result (greyscale), to spot moved openings

Usage:
  python3 side_by_side.py SOURCE RESULT [--out PREFIX] [--height 900]

Requires Pillow (pip install pillow). The comparison is visual only; equal aspect does not establish a shared crop or camera.
"""
import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
except ImportError:
    sys.exit("Pillow is required: pip install pillow")


def load(path):
    img = ImageOps.exif_transpose(Image.open(path))
    return img.convert("RGB")


def label(img, text):
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.load_default(size=22)
    except TypeError:  # older Pillow
        font = ImageFont.load_default()
    pad = 8
    box = d.textbbox((pad, pad), text, font=font)
    d.rectangle((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad), fill=(0, 0, 0))
    d.text((pad, pad), text, fill=(255, 255, 255), font=font)
    return img


def fit_h(img, h):
    w = max(1, round(img.width * h / img.height))
    return img.resize((w, h), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("result")
    ap.add_argument("--out", default=None, help="output prefix (default: result file name + _qa)")
    ap.add_argument("--height", type=int, default=900)
    a = ap.parse_args()

    src, res = load(a.source), load(a.result)
    prefix = a.out or os.path.splitext(a.result)[0] + "_qa"

    src_ar, res_ar = src.width / src.height, res.width / res.height
    same_aspect = src.width * res.height == res.width * src.height
    overlay_paths = [prefix + suffix for suffix in ("_overlay.jpg", "_edges.jpg")]
    if not same_aspect and any(os.path.lexists(path) for path in overlay_paths):
        ap.error("Aspect mismatch and existing overlay output at this prefix; use a fresh --out prefix.")

    # side by side
    s1, s2 = label(fit_h(src, a.height), "SOURCE"), label(fit_h(res, a.height), "RESULT")
    gap = 12
    sheet = Image.new("RGB", (s1.width + s2.width + gap, a.height), (255, 255, 255))
    sheet.paste(s1, (0, 0))
    sheet.paste(s2, (s1.width + gap, 0))
    sheet.save(prefix + "_side_by_side.jpg", quality=90)

    print(f"source {src.width}x{src.height} (AR {src_ar:.3f}); result {res.width}x{res.height} (AR {res_ar:.3f})")
    print("wrote", prefix + "_side_by_side.jpg")
    if not same_aspect:
        print("Aspect mismatch: skipped overlays; not comparable geometrically.")
        return

    # Proportional raster rescale; common crop/camera still requires review.
    res_fit = res.resize(src.size, Image.LANCZOS)
    Image.blend(src, res_fit, 0.5).save(prefix + "_overlay.jpg", quality=90)

    # edges of the source in red over the greyscale result
    edges = ImageOps.grayscale(src).filter(ImageFilter.FIND_EDGES)
    edges = edges.point(lambda v: 255 if v > 40 else 0)
    base = ImageOps.grayscale(res_fit).convert("RGB")
    red = Image.new("RGB", src.size, (255, 0, 0))
    Image.composite(red, base, edges).save(prefix + "_edges.jpg", quality=90)

    for path in overlay_paths:
        print("wrote", path)


if __name__ == "__main__":
    main()
