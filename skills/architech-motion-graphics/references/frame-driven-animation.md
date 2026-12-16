# Frame-driven animation

Remotion renders each frame separately, often in parallel and out of order. Anything that depends on elapsed time, a running timer or the previous frame breaks. Write every visual value as a pure function of the frame number.

## The two building blocks

- **`interpolate`** maps a frame range to a value range. Always clamp both ends unless you want the value to keep moving past the range.
- **`spring`** returns a 0-to-1 settle curve driven by physics. `damping: 200` settles with no overshoot (house default for architecture); lower damping adds bounce for playful pops only. Use `durationInFrames` when the spring must finish by a known frame.

Combine them: drive a 0-to-1 progress with a spring, then `interpolate` that progress into pixels, degrees or colour stops.

```tsx
const frame = useCurrentFrame();
const { fps } = useVideoConfig();
const enter = spring({ frame: frame - 6, fps, config: { damping: 200 }, durationInFrames: 18 });
const y = interpolate(enter, [0, 1], [40, 0]);
return <h1 style={{ opacity: enter, transform: `translateY(${y}px)` }}>Ground floor</h1>;
```

## Timing numbers (30 fps)

| Element | Frames | Notes |
|---|---|---|
| Small label pop | 3-5 | ease out |
| Card or lower third in | 6-10 | ease out, settle with a spring |
| Exit | about 70% of the entrance | ease in |
| Scene reveal | 12-18 | |
| Stagger between siblings | 2-3 | keep the whole stagger under 15 frames |
| Hold after a number lands | 20 or more | long enough to read twice |

Ease out on the way in, ease in on the way out, never linear on movement through space. Linear is fine for rotation, progress lines and counters.

## Structure

- One `Composition` per deliverable, sized to the edit it joins (1080x1920 at 30 fps for reels).
- One `Sequence` per beat, placed at its cue frame. Inside a sequence the frame counts from zero, so a component never needs to know where it sits in the film.
- `Series` for back-to-back scenes; `TransitionSeries` when scenes overlap through a transition.
- Pass every timing and every word cue in as props or from a JSON file, so a re-timed voiceover means editing data, not animation code.

## Determinism checklist

- Randomness comes from `random(seed)` in `remotion`, never `Math.random()`.
- Fonts load before the first frame (`@remotion/google-fonts` or `loadFont` with a local file); a font swap mid-render changes line breaks.
- Images and video use Remotion's `Img`, `OffthreadVideo` and `staticFile`, which wait until the media is ready.
- Anything fetched waits behind `delayRender` and `continueRender`.
- No CSS `transition`, `animation` or `@keyframes`; they run on the browser's clock and the renderer will not see them.

## Layers

Strong inserts carry three or four layers: a calm background (paper, night or the grid), a mid layer with depth (a tilted plan, a soft parallax shift), the hero element, and labels or pen marks. Keep the hero sharp; blur only a deliberate background layer.

## Exports

| Use | Settings |
|---|---|
| Finished insert | H.264, `--crf=18`, yuv420p |
| Overlay for another edit | `--codec=prores --prores-profile=4444 --pixel-format=yuva444p10le`, or VP9 WebM with alpha |
| Frame check | `npx remotion still` at each cue and transition midpoint |

Keep overlays at the edit's exact size and frame rate so nothing is rescaled or re-timed later.
