#!/usr/bin/env python3
"""Build a house-style 16:9 PPTX from a JSON outline (python-pptx).

    python3 build_deck.py outline.json --out deck.pptx

Slide types: title, section, statement, image, two-up, numbers, quote, closing.
Each slide may carry "notes" (speaker notes). Images are fitted inside their box
without stretching; a missing image becomes a labelled placeholder.
"""
import argparse
import json
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Pt

W, H = Emu(12192000), Emu(6858000)  # 13.333 x 7.5 in (16:9)
M = Emu(609600)  # 0.667 in margin (about 96 px at 1920 wide)
THEMES = {
    "light": {"bg": "f3eee6", "ink": "2a2420", "muted": "6f5f57", "accent": "795333", "panel": "ebe4d8"},
    "dark": {"bg": "171311", "ink": "f3eee6", "muted": "cfc5b8", "accent": "b98d5c", "panel": "241e1a"},
}
HEAD_FONT, TEXT_FONT = "Cormorant Garamond", "Jost"


def rgb(hexstr):
    return RGBColor.from_string(hexstr)


def fill(slide, colour):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb(colour)


def add_text(slide, x, y, w, h, text, size, colour, font=TEXT_FONT, bold=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for i, line in enumerate(str(text).split("\n")):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        run = para.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.name = font
        run.font.bold = bold
        run.font.color.rgb = rgb(colour)
    return box


def rule(slide, x, y, w, colour):
    line = slide.shapes.add_shape(1, x, y, w, Emu(22860))
    line.fill.solid()
    line.fill.fore_color.rgb = rgb(colour)
    line.line.fill.background()


def headline(slide, t, text):
    add_text(slide, M, M, W - 2 * M, Emu(1100000), text, 36, t["ink"], HEAD_FONT)
    rule(slide, M, M + Emu(1150000), Emu(1200000), t["accent"])


def picture(slide, t, path, x, y, w, h, base):
    full = path if os.path.isabs(path) else os.path.join(base, path)
    if path and os.path.isfile(full):
        pic = slide.shapes.add_picture(full, x, y)
        scale = min(w / pic.width, h / pic.height)
        pic.width, pic.height = int(pic.width * scale), int(pic.height * scale)
        pic.left, pic.top = int(x + (w - pic.width) / 2), int(y + (h - pic.height) / 2)
        return True
    box = slide.shapes.add_shape(1, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = rgb(t["panel"])
    box.line.fill.background()
    add_text(slide, x, y, w, h, f"Image to come: {path or 'none'}", 16, t["muted"], align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE)
    return False


def build(outline, base):
    t = THEMES[outline.get("theme", "light")]
    dark = THEMES["dark"]
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    blank = prs.slide_layouts[6]
    missing = []
    body_top = M + Emu(1400000)
    body_h = H - body_top - M
    for s in outline["slides"]:
        kind = s["type"]
        slide = prs.slides.add_slide(blank)
        th = dark if kind in ("section", "closing") else t
        fill(slide, th["bg"])
        if kind == "title":
            add_text(slide, M, Emu(2200000), W - 2 * M, Emu(1500000), s["title"], 54, th["ink"], HEAD_FONT)
            rule(slide, M, Emu(3800000), Emu(1600000), th["accent"])
            add_text(slide, M, Emu(4000000), W - 2 * M, Emu(800000), s.get("subtitle", ""), 22, th["muted"])
        elif kind == "section":
            add_text(slide, M, Emu(2300000), Emu(2000000), Emu(800000), s.get("number", ""), 24, th["accent"])
            add_text(slide, M, Emu(2900000), W - 2 * M, Emu(1400000), s["title"], 48, th["ink"], HEAD_FONT)
        elif kind in ("statement", "closing"):
            add_text(slide, M * 2, M, W - 4 * M, H - 2 * M, s["title"], 44, th["ink"], HEAD_FONT,
                     anchor=MSO_ANCHOR.MIDDLE)
        elif kind == "image":
            headline(slide, th, s["title"])
            ok = picture(slide, th, s.get("image", ""), M, body_top, W - 2 * M, body_h - Emu(450000), base)
            if not ok:
                missing.append(s.get("image", ""))
            add_text(slide, M, H - M - Emu(380000), W - 2 * M, Emu(380000), s.get("caption", ""), 14, th["muted"])
        elif kind == "two-up":
            headline(slide, th, s["title"])
            half = (W - 2 * M - Emu(300000)) // 2
            for i, side in enumerate(("left", "right")):
                x = M + i * (half + Emu(300000))
                val = s.get(side, "")
                if isinstance(val, dict) and "image" in val:
                    if not picture(slide, th, val["image"], x, body_top, half, body_h - Emu(450000), base):
                        missing.append(val["image"])
                    add_text(slide, x, H - M - Emu(380000), half, Emu(380000), val.get("caption", ""), 14, th["muted"])
                else:
                    add_text(slide, x, body_top, half, body_h, val, 22, th["ink"])
        elif kind == "numbers":
            headline(slide, th, s["title"])
            items = s["items"][:3]
            colw = (W - 2 * M) // max(1, len(items))
            for i, (num, label) in enumerate(items):
                x = M + i * colw
                add_text(slide, x, body_top + Emu(400000), colw - Emu(200000), Emu(1300000), num, 60, th["accent"], HEAD_FONT)
                add_text(slide, x, body_top + Emu(1800000), colw - Emu(200000), Emu(900000), label, 20, th["ink"])
        elif kind == "quote":
            add_text(slide, M * 2, Emu(1600000), W - 4 * M, Emu(2800000), "\u201c" + s["title"] + "\u201d", 40, th["ink"], HEAD_FONT)
            add_text(slide, M * 2, Emu(4700000), W - 4 * M, Emu(600000), s.get("source", ""), 18, th["muted"])
        else:
            raise SystemExit(f"unknown slide type: {kind}")
        if s.get("notes"):
            slide.notes_slide.notes_text_frame.text = s["notes"]
    return prs, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outline")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    with open(args.outline, encoding="utf-8") as f:
        outline = json.load(f)
    prs, missing = build(outline, os.path.dirname(os.path.abspath(args.outline)))
    prs.save(args.out)
    print(f"wrote {args.out}: {len(outline['slides'])} slides")
    for m in missing:
        print(f"placeholder for missing image: {m}", file=sys.stderr)


if __name__ == "__main__":
    main()
