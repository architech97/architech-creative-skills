# Animation extensions: Lottie doodles, self-drawing strokes, Manim beats, README GIFs

These helpers belong to the edit: doodles and strokes in the white-pen style, timed in seconds from the word list. The Motion Graphics skill has general-purpose stroke and Lottie components placed by frame from a cue table; the Explainer Diagrams skill has diagram beats that compute their numbers from the source; the README Demos skill has a GIF encoder and a media checker. Use one component per job, never two versions of the same doodle in one project.

Four optional additions to the edit. They follow the same rules as the rest of the skill: time graphics to the word timestamps, keep doodles in the white-pen style of [doodle-style-guide.md](doodle-style-guide.md), keep frames sharp, and check the export on a contact sheet. All four use free local tools; none of them spends generation credits.

| Capability | Tool | Output | Use for |
|---|---|---|---|
| Lottie doodle layer | Remotion + `@remotion/lottie` (lottie-web underneath) | frames inside the Remotion render | ready-made doodle animations: sparkles, hearts, arrows, underlines, circles |
| Self-drawing pen strokes | Remotion SVG, `stroke-dashoffset` from `useCurrentFrame()` | frames inside the Remotion render | rough outlines, arrows and dotted lines that trace themselves on a key word |
| Manim explainer beats | Manim Community (Python) | alpha `.mov` (qtrle, argb) | diagrams that build up, version timelines, plan-to-3D steps |
| README demo GIFs | gifenc (Node) or ffmpeg `palettegen` | `.gif` under about 5 MB | short previews of a skill or repo on a GitHub README |

## Frame-based, not clock-based

Remotion renders each frame by number: a component asks for `useCurrentFrame()` and draws exactly that moment. Rendering the same composition twice gives identical frames, and frames can be rendered in any order or in parallel.

Anime.js, Shifty, TweenJS and Ola are **not used**. They advance animations from the clock (elapsed real time, `requestAnimationFrame` or timers). In a headless render the wall clock does not match the frame number, so the same frame can come out differently between runs or machines, and motion can stutter or drift. Anything they do can be written as a function of `useCurrentFrame()` with `interpolate()` and `Easing`.

Motion Canvas is **not used** either: it is a separate code-animation framework that does the same job as Remotion, so adding it would mean a second toolchain for no gain.

CSS animations and transitions, and Lottie's own autoplay, are clock-based too. Use Lottie only through `@remotion/lottie`, which seeks it to the Remotion frame (`goToAndStop`) and waits for it before capturing.

## 1. Lottie doodle layer

Setup in a Remotion project (keep the Remotion packages on the same version):
```bash
npm i remotion @remotion/cli @remotion/lottie react react-dom
```

Make our own white-pen doodles as Lottie JSON, so there is no third-party licence to check:
```bash
python3 scripts/lottie_doodles.py lottie --fps 30 --draw 0.45 --hold 1.2
# writes lottie/doodle-arrow.json, doodle-sparkle.json, doodle-heart.json, doodle-underline.json, doodle-circle.json
```
Each file is one stroked shape layer on a 400x400 canvas, white, round caps and joins, with a slight hand-drawn wobble. Arrows, underlines and circles draw on with a Trim Paths modifier (ease-in-out); the arrowhead draws after the shaft. Sparkles and hearts pop in with a small overshoot. All hold, then fade out over 0.25 s. The script uses only the Python standard library and fixed seeds, so the same command always writes the same files.

Use them in a composition with `scripts/remotion/LottieDoodle.tsx`:
```tsx
import sparkle from './lottie/doodle-sparkle.json';
import {LottieDoodle} from './LottieDoodle';

<LottieDoodle data={sparkle} x={770} y={330} size={380} start={strokeStart(words.words, 'quick')} />
```
`x`/`y` is the centre in pixels, `start` is seconds on the timeline. The component mounts the animation in a `<Sequence>` from that time, so it starts on its own frame 0.

Notes:
- Keep the doodle rules: at most 1-2 elements per moment, never over a face or captions, plenty of negative space.
- Render Lottie with the default SVG renderer for crisp strokes at any size.
- If a hand-written Lottie file shows nothing, check its keyframes: lottie-web drops an animated segment when the keyframe that starts it has no easing handles (`o` and `i`). `lottie_doodles.py` writes them on every keyframe except the last.
- To change a doodle, edit the point lists in `lottie_doodles.py`, or draw the shape in a vector editor that exports Lottie and keep only stroked paths.

### Using Lottie files from elsewhere
Prefer our own JSON. If a downloaded animation is really needed, check its licence before use:
- Record the source URL, author and licence for every file.
- **LottieFiles**: each animation has its own licence shown on its page. The LottieFiles terms allow some files for commercial use and restrict others; "free" on the page does not by itself mean free to reuse. Don't use files marked personal use only, editorial only, or with no licence stated.
- **Icon libraries that export Lottie** (for example Lordicon or Icons8) have their own terms, often requiring attribution or a paid plan for some uses. Check the current terms.
- Avoid animations that contain logos, characters or brand marks, even under an open licence.
- A GitHub repository's code licence does not automatically cover the animation files inside it.
- Recolour to white and check the stroke style matches the doodle guide; reject glossy, filled or multi-colour animations.

## 2. Self-drawing pen strokes

`scripts/remotion/DrawOnStroke.tsx` is a small reusable component. Copy it into the Remotion project's `src/`.
```tsx
import {DrawOnStroke, StrokeLayer, strokeStart} from './DrawOnStroke';
import words from './words.json';

const circleAt = strokeStart(words, 'snappy');   // key word start minus 0.05 s
<StrokeLayer>
  <DrawOnStroke d="M 392 562 C 560 556, 652 620, 640 725 ..." start={circleAt} duration={0.5} strokeWidth={8} />
  <DrawOnStroke d="M 600 880 C 650 960, 600 1020, 520 1070" start={strokeStart(words, 'connects')} dotted dotGap={28} />
</StrokeLayer>
```
- `wordStart(words, 'text')` reads `words_qa.py` output (`{"words":[{"text","start","end"}]}`), raw Whisper words (`word`), or Whisper segments. Add the occurrence index for repeated words. It throws if the word is missing, so a wrong cue is caught instead of silently skipped.
- Solid strokes use `pathLength={1}`, `strokeDasharray="1 1"` and `strokeDashoffset={1 - progress}`, with progress from `interpolate()` and an ease-in-out curve.
- Dotted lines keep their round dots (`strokeDasharray="0.01 <gap>"`, round caps) and are revealed by a moving mask, because a dash offset on the dotted line itself would slide the dots instead of revealing them.
- Defaults follow the doodle guide: white, 8 px stroke, soft drop shadow, draw-on 0.45 s (use 0.3-0.6 s), optional fade-out from `out`.
- For an arrow, draw the shaft, then the arrowhead with `ArrowHead` starting in the last ~15 % of the shaft draw.
- two.js (https://github.com/jonobr1/two.js) and Konva (https://github.com/konvajs/konva) can draw the same strokes, but they are optional alternatives only. If used, drive them from `useCurrentFrame()` as well, never from their own tickers. Remotion SVG is the default.

## 3. Manim explainer beats

Install Manim Community in a virtual environment (not in dist, build or cache folders):
```bash
sudo apt-get install -y python3-dev libpango1.0-dev libcairo2-dev pkg-config   # needed to build manimpango on Linux
uv venv .venv-manim --python 3.13                       # or: python3 -m venv .venv-manim
uv pip install --python .venv-manim/bin/python manim
manim --version
```

Render a template scene from `scripts/manim_explainer.py` at 1080x1920, 30 fps, with a transparent background:
```bash
manim -qh -r 1080,1920 --fps 30 -t --format mov -o plan_to_3d scripts/manim_explainer.py PlanTo3D
# -> media/videos/manim_explainer/1920p30/plan_to_3d.mov  (qtrle, argb alpha)
ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height -of compact media/videos/manim_explainer/1920p30/plan_to_3d.mov
```
Scenes: `PlanTo3D` (a flat plan draws on, then lifts into a block), `VersionTimeline` (versions appear along a line), `DiagramBuild` (boxes and arrows step by step). The template sets `frame_height = 16` and `frame_width = 9` so the vertical frame is not stretched.

Composite the alpha clip over the cut at the beat's start time (here 5.0 s, from the word timestamps):
```bash
ffmpeg -i cut.mp4 -i plan_to_3d.mov -filter_complex "[1:v]setpts=PTS-STARTPTS+5.0/TB[m];[0:v][m]overlay=0:0:eof_action=pass:format=auto,format=yuv420p" -c:v libx264 -crf 17 -c:a copy with_beat.mp4
```
To place or scale the beat, add `crop` and `scale` before `setpts`, and set the `overlay` x:y.

If alpha output fails, render on pure green (drop `-t`, set the background to `#00FF00`) and key it with `colorkey=0x00FF00:0.25:0.08`. Keying leaves soft or green edges on thin lines, so prefer the alpha `.mov`.

Keep Manim text inside the safe area (away from the top ~220 px and bottom ~420 px of a 9:16 reel) and away from doodles and captions. Label diagrams honestly, for example as illustrative, when they are not measured data.

## 4. README demo GIFs

gifenc (https://github.com/mattdesl/gifenc), in a Node project:
```bash
npm i gifenc pngjs
node scripts/make_demo_gif.mjs demo_source.mp4 demo.gif --width 480 --fps 12
# options: --start S --duration S --colors 256 --dither 0.8 --max-mb 5
```
The script builds one palette shared by all frames, so held frames do not shimmer, and applies a Floyd-Steinberg dither because gifenc has none; without it, gradients show bands. If the result is over `--max-mb`, it lowers fps, then colours, then width and tries again. Dithering makes GIFs larger, so a gradient-heavy clip may come out at 8 fps.

ffmpeg fallback (palettegen/paletteuse):
```bash
ffmpeg -i demo_source.mp4 -filter_complex "fps=12,scale=480:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 demo.gif
```
`stats_mode=full` with `dither=none` suits flat graphics and UI; use `dither=bayer:bayer_scale=4` for gradients or footage. `diff_mode=rectangle` stores only changed areas, which keeps the file small.

Keep README GIFs short (about 5-12 s), under about 5 MB, and check them at full size for banding, colour shifts and readability of text.

Related skills: [Motion Graphics](../../architech-motion-graphics/SKILL.md), [Explainer Diagrams](../../architech-explainer-diagrams/SKILL.md), [README Demos](../../architech-readme-demos/SKILL.md).

## Checking animated graphics
- Render a PNG sequence (`npx remotion render src/Root.tsx ID out_dir --sequence --image-format=png`) when you need to compare frames exactly. Consecutive frames of an H.264 export differ slightly even on held frames because of encoding; compare lossless frames before calling that flicker.
- On the contact sheet, check that each doodle or stroke starts about 0.05 s before its key word, draws on over 0.3-0.6 s, stays crisp, and never covers a face or captions.
