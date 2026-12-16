# Lottie overlays

**Scope.** This page and `scripts/LottieCue.tsx` cover any Lottie overlay in a motion-graphic insert, placed by cue frame at a top-left position for a set number of frames. For white-pen Lottie doodles inside a reel, use the Video Editor's `scripts/lottie_doodles.py`, which writes original doodle JSON, and `scripts/remotion/LottieDoodle.tsx`, which places a doodle by its centre from a start time in seconds and sizes its sequence to the animation. The sourcing and house rules below apply to both.

Lottie files are vector animations stored as JSON: icons, loaders, sparkles, small diagrams. `@remotion/lottie` plays them frame by frame inside a render, so they stay in sync with the edit and render the same every time.

## Use

`scripts/LottieCue.tsx` places one animation at a cue frame:

```tsx
import ring from "./ring.json";
<LottieCue animationData={ring} startFrame={cues[1].frame} x={600} y={600} size={400} />
```

- Import small files directly as JSON. For large files, fetch `staticFile("name.json")` behind `delayRender`, and parse it once.
- `loop={false}` for marks that should finish and hold; `playbackRate` to fit a beat without re-authoring; `direction="backward"` to undraw.
- Match frame rates. A 60 fps Lottie in a 30 fps edit plays correctly, but the file's own frame numbers no longer match edit frames; reason in seconds.

## Sourcing

1. **Make it.** A trim-path stroke in a vector animation tool, exported as Lottie JSON, gives a clean self-drawing mark in the house pen style.
2. **Write it.** Simple marks (a ring, a tick, an underline) are a few dozen lines of JSON: one shape layer with an ellipse or path, a stroke, and a trim-paths end value keyframed from 0 to 100.
3. **Reuse it.** Only files whose licence allows use in your videos, with the source and licence recorded in the asset list. Free marketplace files often carry their own terms; read them.

## House rules for Lottie

- White or the single accent colour only; recolour the file's stroke and fill values before use rather than keeping a stock palette.
- No more than one Lottie on screen at a time besides captions.
- Text inside a Lottie does not follow your fonts; keep text in Remotion and use Lottie for shapes.
- Check the first, middle and last frame of each Lottie at 100%: thin strokes can vanish when scaled down, so keep strokes at least 4 px at the final size.

## Common faults

| Fault | Fix |
|---|---|
| Blank frame | The JSON uses expressions or effects the web player doesn't support; bake them into keyframes |
| Plays once then disappears | The `Sequence` is shorter than the animation; lengthen it or set `loop={false}` and hold |
| Soft or jagged edges | Scale the container, not the animation's own transform |
| Wrong timing after an edit | Cue it from the cue table again; never nudge by eye |
