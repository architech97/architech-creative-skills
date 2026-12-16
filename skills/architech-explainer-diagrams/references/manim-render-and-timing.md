# Manim setup, timing and rendering

## Vertical frame

Set the frame before the scene class, so every quality setting renders portrait:

```python
from manim import config
config.pixel_width, config.pixel_height = 1080, 1920
config.frame_rate = 30
config.frame_height = 16.0
config.frame_width = 9.0
```

With a 9-unit-wide frame, one unit is 120 px at full quality. A 40 px label is `font_size` of about 32 in Manim's default units; check on a rendered still rather than trusting the number.

## Colours and type

Put the house palette in constants (`PAPER`, `INK`, `NIGHT`, `ACCENT`) and set `self.camera.background_color`. Pass `font=` to every `Text` explicitly; without it Pango falls back to a default face that may not match the edit. For overlays, leave the background out and render transparent.

## Timing to the voice

1. Get word cues (the Motion Graphics skill's `word_cues.py` writes them; any list of word start times works).
2. For each beat, the build starts on its cue word and its `run_time` ends before the next cue.
3. Fill the gap to the next cue with `self.wait(...)`, computed from the cue times rather than typed.

The scene template keeps a list of beat start times in seconds and a `hold_until(t)` helper that waits for exactly the time left, so a re-timed voiceover means editing one list.

## Rendering

| Purpose | Command |
|---|---|
| Fast preview | `manim render -ql explainer_beats.py RoomArea` |
| Final, full frame | `manim render -qh explainer_beats.py RoomArea` |
| Overlay with alpha | `manim render -qh --transparent --format mov explainer_beats.py RoomArea` |
| One still to check | `manim render -qh -s explainer_beats.py RoomArea` (last frame) |

Quality flags normally change the resolution, but the portrait config in the file wins, so even a preview renders 1080x1920; the preview flag still saves time on caching and encoding. Check the output with ffprobe after the first render. Transparent output is a QuickTime Animation (qtrle) MOV with an alpha channel; keep it at the edit's size and frame rate, and transcode to ProRes 4444 only if the editor asks for it.

## QA on the clip

- `ffprobe` shows 1080x1920, 30 fps, and the expected duration.
- A contact sheet of the start, each cue and the end shows every label at its computed value.
- Labels never overlap lines or each other; dimension text sits above or outside its line.
- Overlays: the alpha channel is present and the edges of thin lines are clean on both dark and light backgrounds.
