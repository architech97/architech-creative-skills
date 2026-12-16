#!/usr/bin/env python3
"""Render hand-drawn "white-pen" doodle overlays from a JSON spec.

Usage:
  python3 doodle_overlay.py SPEC.json OUT_DIR [--preview VIDEO] [--scale 2]

SPEC.json:
{
  "width": 1080, "height": 1920, "fps": 30, "duration": 8.0,
  "color": "#FFFFFF", "stroke": 8, "font": "/path/to/Caveat-VariableFont_wght.ttf",
  "items": [
    {"kind": "circle",  "x": 200, "y": 700, "w": 680, "h": 340, "at": 0.5, "dur": 0.4, "out": 3.0},
    {"kind": "arrow",   "x": 800, "y": 1500, "w": -120, "h": -200, "at": 1.0},
    {"kind": "underline","x": 82, "y": 598, "w": 420, "at": 1.5},
    {"kind": "dots",    "x": 300, "y": 900, "w": 300, "h": 80, "at": 2.0},
    {"kind": "note",    "x": 540, "y": 1575, "text": "busy busy!", "size": 80, "rot": -6, "at": 2.2},
    {"kind": "spark",   "x": 660, "y": 1110, "size": 34, "at": 2.5},
    {"kind": "heart",   "x": 320, "y": 920, "size": 40, "at": 2.8},
    {"kind": "face",    "x": 900, "y": 600, "size": 40, "at": 3.0}
  ]
}
x, y = top-left of the shape (for notes: left baseline start). "at" = start time in seconds,
"dur" = draw-on time (default 0.45), "out" = optional time to start fading out (0.25 s fade).
Arrows use w/h as a vector from (x, y) to the tip, so negative values point left/up.

Writes OUT_DIR/doodles.mov (ProRes 4444 with alpha) for compositing:
  ffmpeg -i video.mp4 -i OUT_DIR/doodles.mov -filter_complex "[0][1]overlay=0:0:format=auto" ...
With --preview VIDEO it also writes OUT_DIR/preview.mp4 (video + doodles, original audio kept).
Needs: Python 3, Pillow, ffmpeg. Notes need a handwriting font (e.g. Caveat, SIL OFL).
"""
import json, math, os, random, subprocess, sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont


def ease(p):
    p = max(0.0, min(1.0, p))
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


def partial(pts, p):
    """First fraction p of a polyline by arc length."""
    if p >= 1:
        return pts
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    total = sum(seg) or 1
    want = total * p
    out = [pts[0]]
    for (a, b), L in zip(zip(pts, pts[1:]), seg):
        if want <= L:
            f = want / L if L else 0
            out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            return out
        out.append(b)
        want -= L
    return out


def bez(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]) for t in (i / n for i in range(n + 1))]


def rough_ellipse(cx, cy, rx, ry, seed):
    rnd = random.Random(seed)
    a0 = -0.5 + rnd.random() * 0.6
    pts = []
    n = 72
    for k in range(n + 1):
        th = a0 + (k / n) * (math.pi * 2 + 0.55)  # overshoot past the start, like a real pen
        wob = 1 + 0.035 * math.sin(3 * th + seed) + 0.07 * k / n
        pts.append((cx + math.cos(th) * rx * wob, cy + math.sin(th) * ry * wob))
    return pts


def draw_stroke(d, pts, color, width):
    if len(pts) >= 2:
        d.line(pts, fill=color, width=width, joint=None)
        r = width / 2
        for x, y in (pts[0], pts[-1]):  # round caps
            d.ellipse([x - r, y - r, x + r, y + r], fill=color)


def render_item(layer, it, t, spec, idx, S):
    at = it.get("at", 0)
    dur = it.get("dur", 0.45)
    if t < at:
        return
    p = ease((t - at) / dur) if dur > 0 else 1.0
    alpha = 1.0
    if "out" in it and t >= it["out"]:
        alpha = max(0.0, 1 - (t - it["out"]) / 0.25)
    if alpha <= 0:
        return
    col = spec.get("color", "#FFFFFF")
    rgb = tuple(int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    fill = rgb + (int(255 * alpha),)
    sw = max(1, int(round(it.get("stroke", spec.get("stroke", 8)) * S)))
    d = ImageDraw.Draw(layer)
    k = it["kind"]
    x, y = it.get("x", 0) * S, it.get("y", 0) * S
    w, h = it.get("w", 100) * S, it.get("h", 60) * S

    if k == "circle":
        draw_stroke(d, partial(rough_ellipse(x + w / 2, y + h / 2, w / 2, h / 2, idx + 3), p), fill, sw)
    elif k == "underline":
        pts = []
        n = 40
        for i in range(n + 1):
            u = i / n
            pts.append((x + w * u, y + math.sin(u * math.pi * 1.5) * 8 * S - 4 * S))
        draw_stroke(d, partial(pts, p), fill, max(2, int(sw - 1 * S)))
    elif k == "arrow":
        x2, y2 = x + w, y + h
        cx, cy = x + w * 0.15 - h * 0.35, y + h * 0.6 + w * 0.25
        draw_stroke(d, partial(bez((x, y), (cx, cy), (x2, y2)), p), fill, sw)
        hp = ease((t - at - dur * 0.85) / 0.12)
        if hp > 0:
            ang = math.atan2(y2 - cy, x2 - cx)
            hl = 36 * S
            for s in (-0.5, 0.5):
                hx, hy = x2 - hl * math.cos(ang + s), y2 - hl * math.sin(ang + s)
                draw_stroke(d, partial([(hx, hy), (x2, y2)], hp), fill, sw)
    elif k == "dots":
        pts = bez((x, y), (x + w / 2, y - it.get("h", 80) * S), (x + w, y), 200)
        vis = partial(pts, p)
        step = max(1, int(len(pts) / 14))
        r = sw * 0.55
        for px, py in vis[::step]:
            d.ellipse([px - r, py - r, px + r, py + r], fill=fill)
    elif k == "note":
        size = int(it.get("size", 72) * S)
        font = ImageFont.truetype(spec["font"], size)
        text = it.get("text", "")
        tw = int(d.textlength(text, font=font)) + 20
        th = int(size * 1.8)
        img = Image.new("RGBA", (tw + 40, th), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((20, size * 0.3), text, font=font, fill=fill)
        # left-to-right "written by hand" reveal
        mask = Image.new("L", img.size, 0)
        md = ImageDraw.Draw(mask)
        cut = 20 + (tw) * p
        md.rectangle([0, 0, cut, th], fill=255)
        if p < 1:
            for i in range(int(12 * S)):
                md.line([cut + i, 0, cut + i, th], fill=int(255 * (1 - i / (12 * S))))
        img.putalpha(Image.fromarray(__import__("numpy").minimum(
            __import__("numpy").array(img.getchannel("A")), __import__("numpy").array(mask))))
        img = img.rotate(it.get("rot", -4), resample=Image.BICUBIC, expand=False)
        layer.alpha_composite(img, (int(x - 20), int(y - size * 1.05)))
    elif k == "spark":
        s = it.get("size", 26) * S * ease(min(1, p * 1.3)) * (1 + 0.12 * math.sin((t - at) * 9))
        # 4-point sparkle: tips at N/E/S/W joined by curves pulled toward the centre
        tips = [(x, y - s), (x + s, y), (x, y + s), (x - s, y)]
        pts = []
        for k in range(4):
            a, b = tips[k], tips[(k + 1) % 4]
            c = (x + (a[0] + b[0] - 2 * x) * 0.12, y + (a[1] + b[1] - 2 * y) * 0.12)
            pts += bez(a, c, b, 16)[:-1]
        d.polygon(pts, fill=fill)
    elif k == "heart":
        pts = []
        for i in range(81):
            th = i / 80 * math.pi * 2
            hx = 16 * math.sin(th) ** 3
            hy = 13 * math.cos(th) - 5 * math.cos(2 * th) - 2 * math.cos(3 * th) - math.cos(4 * th)
            pts.append((x + hx * it.get("size", 36) * S / 16, y - hy * it.get("size", 36) * S / 16))
        draw_stroke(d, partial(pts, p), fill, max(2, int(sw * 0.65)))
    elif k == "face":
        s = it.get("size", 40) * S
        circ = rough_ellipse(x, y, s, s, idx + 7)
        draw_stroke(d, partial(circ, min(1, p * 1.5)), fill, max(2, int(sw * 0.6)))
        if p > 0.6:
            r = s * 0.09
            for ex in (-s * 0.35, s * 0.35):
                d.ellipse([x + ex - r, y - s * 0.25 - r, x + ex + r, y - s * 0.25 + r], fill=fill)
            smile = [((x - s * 0.45) + s * 0.9 * i / 20, (y + s * 0.15) + math.sin(i / 20 * math.pi) * s * 0.35) for i in range(21)]
            draw_stroke(d, partial(smile, (p - 0.6) / 0.4), fill, max(2, int(sw * 0.55)))
    else:
        raise SystemExit(f"unknown doodle kind: {k}")


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        raise SystemExit(__doc__)
    spec = json.load(open(args[0], encoding="utf-8"))
    out = args[1]
    preview = args[args.index("--preview") + 1] if "--preview" in args else None
    S = float(args[args.index("--scale") + 1]) if "--scale" in args else 2.0  # supersample for smooth strokes
    W, H = spec.get("width", 1080), spec.get("height", 1920)
    fps = spec.get("fps", 30)
    dur = spec["duration"]
    if any(i["kind"] == "note" for i in spec["items"]) and not spec.get("font"):
        raise SystemExit("notes need \"font\": path to a handwriting .ttf (e.g. Caveat)")
    frames = os.path.join(out, "frames")
    os.makedirs(frames, exist_ok=True)
    n = int(round(dur * fps))
    for f in range(n):
        t = f / fps
        big = Image.new("RGBA", (int(W * S), int(H * S)), (0, 0, 0, 0))
        for idx, it in enumerate(spec["items"]):
            render_item(big, it, t, spec, idx, S)
        img = big.resize((W, H), Image.LANCZOS)
        # soft shadow so white strokes read on light backgrounds
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        a = img.getchannel("A").filter(ImageFilter.GaussianBlur(4))
        sh.putalpha(a.point(lambda v: int(v * 0.28)))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shadow.paste(sh, (0, int(3 * S / 2)))
        shadow.alpha_composite(img)
        shadow.save(os.path.join(frames, f"{f:05d}.png"))
    mov = os.path.join(out, "doodles.mov")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", os.path.join(frames, "%05d.png"),
                    "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", mov], check=True)
    print(f"{n} frames -> {mov}")
    if preview:
        pv = os.path.join(out, "preview.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", preview, "-i", mov, "-filter_complex",
                        "[0:v][1:v]overlay=0:0:format=auto:shortest=1[v]", "-map", "[v]", "-map", "0:a?",
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", pv], check=True)
        print(f"preview -> {pv}")


if __name__ == "__main__":
    main()
