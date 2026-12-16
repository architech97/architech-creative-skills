#!/usr/bin/env python3
"""Build kinetic captions (ASS) from words.json made by words_qa.py.

Usage:
  python3 captions_ass.py words.json captions.ass [--per 3] [--y 1400] [--size 64]
                          [--font "Montserrat ExtraBold"] [--accent "#FFD23F"]
                          [--emphasis word1,word2] [--highlight karaoke|none]
                          [--look clean|monograph|monograph-paper|grid] [--band]

Groups the script words into phrases of up to --per words (breaking early at . ? ! ,),
places them centred at height --y on a 1080x1920 canvas, and highlights the word being
spoken in the accent colour. Caption text comes from the locked script (words.json "words"),
so ASR spelling mistakes never reach the screen.

--look sets text and accent colours from the house looks (clean = white with a yellow accent,
the default); --accent and --font still override it. --band draws an opaque box behind each
caption group instead of an outline, in the look's band colour.

Burn in:
  ffmpeg -i video.mp4 -vf "ass=captions.ass" -c:a copy out.mp4
"""
import json, sys

args = sys.argv[1:]
if len(args) < 2:
    raise SystemExit(__doc__)
opt = lambda k, d: args[args.index(k) + 1] if k in args else d
per = int(opt("--per", 3)); Y = int(opt("--y", 1400)); size = int(opt("--size", 64))
LOOKS = {  # text, accent, band (ASS alpha 00 = opaque)
    "clean": ("#FFFFFF", "#FFD23F", "#101010"),
    "monograph": ("#F3EEE6", "#B98D5C", "#171311"),
    "monograph-paper": ("#2A2420", "#795333", "#F3EEE6"),
    "grid": ("#F5F7F4", "#5FE3B0", "#0E1412"),
}
look = opt("--look", "clean")
if look not in LOOKS:
    raise SystemExit(f"--look must be one of {', '.join(LOOKS)}")
text_hex, accent_hex, band_hex = LOOKS[look]
band = "--band" in args
font = opt("--font", "Montserrat ExtraBold"); accent = opt("--accent", accent_hex)
emph = {w.strip().lower() for w in opt("--emphasis", "").split(",") if w.strip()}
highlight = opt("--highlight", "karaoke")

def ass_color(hexs):  # ASS is &HAABBGGRR
    h = hexs.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}".upper()

def ts(t):
    t = max(0.0, t); cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"

words = json.load(open(args[0], encoding="utf-8"))["words"]
groups, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) >= per or w["text"].rstrip("\"')").endswith((".", "?", "!", ",", ":", ";")):
        groups.append(cur); cur = []
if cur:
    groups.append(cur)

ACC = ass_color(accent); WHITE = ass_color(text_hex)
# BorderStyle 3 = opaque box in OutlineColour; 1 = outline + shadow
style_border = f"{ass_color(band_hex)},&H00000000,-1,0,0,0,100,100,0,0,3,12,0" if band else "&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,5,2"
lines = [
    "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    f"Style: Cap,{font},{size},{WHITE},{WHITE},{style_border},5,80,80,0,1", "",
    "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for gi, g in enumerate(groups):
    start = g[0]["start"] - 0.05
    end = groups[gi + 1][0]["start"] - 0.05 if gi + 1 < len(groups) else g[-1]["end"] + 0.4
    for wi, w in enumerate(g):
        s = start if wi == 0 else w["start"]
        e = g[wi + 1]["start"] if wi + 1 < len(g) else end
        if e <= s:
            continue
        parts = []
        for wj, x in enumerate(g):
            txt = x["text"].replace("{", "(").replace("}", ")")
            active = highlight == "karaoke" and wj == wi
            key = x["text"].strip(".,?!\"':;").lower() in emph
            col = ACC if (active or key) else WHITE
            parts.append("{\\c" + col + "}" + txt)
        pop = "{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}" if wi == 0 else ""
        lines.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\an5\\pos(540,{Y})}}{pop}" + " ".join(parts))
open(args[1], "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"{len(groups)} caption groups, {len(lines) - 10} events -> {args[1]}")
