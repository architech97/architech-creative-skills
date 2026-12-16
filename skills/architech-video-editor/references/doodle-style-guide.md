# Doodle style guide: hand-drawn white-pen overlays

The ArchiTECH doodle look is a **stylish, relaxed, effortlessly casual white-pen diary**: as if someone sketched quick notes over the footage with a white gel pen. It adds warmth and points the eye, without competing with the content.

## Look
- **White pen**, single rough strokes with round caps. Slight wobble is good; perfect geometry is not.
- Stroke width about 6–9 px at 1080x1920. A soft drop shadow (≈28 % black, 3–4 px down, slight blur) keeps white strokes visible on light backgrounds.
- Notes in a casual handwriting font (e.g. **Caveat**, SIL Open Font License), weight 600, 64–90 px, rotated −3° to −7°.
- On very light backgrounds where white is still weak, move the doodle to a darker area, or switch to a dark ink pen for that shot only, keeping the same stroke style.

## Vocabulary
| Element | Use for | Notes |
|---|---|---|
| Rough outline / circle | circling the thing being talked about | ellipse drawn past its start point, like a real pen |
| Arrow | pointing from a note or to a detail | curved shaft; arrowhead draws after the shaft |
| Dotted line | connecting two things, a path or flow | round dots along a curve |
| Underline | stressing a label or number | slightly wavy |
| Handwritten note | a short reaction | 1–3 words, positive and sweet, diary-like |
| Sparkles | delight, speed, a reveal | 4-point stars, 1–3 per moment, small and varied sizes |
| Hearts | liking, "made for us" moments | outline hearts, small |
| Tiny faces | friendly reactions | simple circle, two dot eyes, smile |
| Steam / small motion lines | effort, heat, busyness | very sparse |

Example notes: "almost there…", "so snappy!", "a whole month!", "made for us", "tick… tock…", "there you are!", "nice shortcut". Keep them warm and positive; avoid sarcasm that undercuts the topic.

## Placement
- **Never over a face** or mouth. For a presenter, keep doodles beside or above the head, or on objects.
- **Never over captions** or important labels, buttons or numbers in a UI demo. Leave a clear gap (at least ~30 px) between an arrow tip and any label.
- Lots of **negative space**: doodles are accents, not decoration for every corner.
- At most **1–2 doodle elements per moment** besides captions (a note plus its arrow counts as one group).
- About one or two doodle moments per scene is enough.

## Timing and animation
- Start about **0.05 s before the key word** it refers to; use the word timestamps in `words.json`.
- **Draw on** over 0.3–0.6 s with ease-in-out, as if written by hand: strokes reveal along their length, notes reveal left to right, sparkles pop with a tiny overshoot and gentle twinkle.
- Arrowheads appear after the shaft (last ~15 % of the draw).
- Hold until the idea is finished, then fade out over ~0.25 s, or let the scene cut clear them.
- Optional sound: a soft pen scribble at low level (around −12 to −15 dB) as a note or arrow draws.

## Rendering with `scripts/doodle_overlay.py`
```json
{
  "width": 1080, "height": 1920, "fps": 30, "duration": 6.0,
  "color": "#FFFFFF", "stroke": 8,
  "font": "/path/to/Caveat-VariableFont_wght.ttf",
  "items": [
    {"kind": "circle", "x": 200, "y": 700, "w": 680, "h": 340, "at": 0.3},
    {"kind": "note",   "x": 540, "y": 1575, "text": "busy busy!", "size": 80, "rot": -6, "at": 1.0},
    {"kind": "arrow",  "x": 800, "y": 1500, "w": -120, "h": -200, "at": 0.8},
    {"kind": "spark",  "x": 900, "y": 520, "size": 34, "at": 2.2, "out": 4.0}
  ]
}
```
```bash
python3 scripts/doodle_overlay.py doodles.json doodle_out --preview cut.mp4
# doodle_out/doodles.mov = ProRes 4444 with alpha; doodle_out/preview.mp4 = cut + doodles
ffmpeg -i cut.mp4 -i doodle_out/doodles.mov -filter_complex "[0:v][1:v]overlay=0:0:format=auto" -c:a copy with_doodles.mp4
```
Kinds: `circle`, `arrow`, `underline`, `dots`, `note`, `spark`, `heart`, `face`. Coordinates are pixels on the 1080x1920 canvas. For arrows, `w`/`h` is the vector from the tail to the tip.

If you render in Remotion, the same shapes can be SVG paths animated with `pathLength={1}`, `strokeDasharray="1 1"` and `strokeDashoffset={1 - progress}`. A hand-drawn "boil" (slight frame-to-frame line wobble) is optional; see the cel-boil style in [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15). For reusable stroke components timed to word timestamps, and for Lottie doodle animations, see [animation-extensions.md](animation-extensions.md).
