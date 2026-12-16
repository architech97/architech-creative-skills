---
name: architech-motion-graphics
description: ArchiTECH Motion Graphics. Build code-made motion graphics that render identically on every run, for reels, explainers and walkthrough inserts. Covers choosing the tool, frame-driven timing and springs, self-drawing pen strokes cued to spoken words, Lottie overlays played frame by frame, scene transitions written in code, title, label and data cards, motion-design looks, transparent overlay exports and a frame-level QA pass, with Remotion as the main renderer and two tested helpers. Use it whenever someone wants animated graphics, a line that draws itself, an animated icon, a lower third, a transition or a motion-design look for a video, even if they only say "animate this".
---

# ArchiTECH Motion Graphics

Graphics that explain, timed to the voice and drawn by code, so the same frame number always gives the same picture. Shared rules on consent, truth, colour and the verification record are in [the house rules](../../shared/architech-house.md).

## Rules

1. **The frame is the only clock.** Every position, opacity and colour is computed from the current frame. No timers, `requestAnimationFrame`, CSS keyframes, `Date.now()` or libraries that run on their own clock. Seed any randomness.
2. **Picture follows the voice.** Lock the voiceover first, then cue graphics from its word timestamps, never from guessed seconds.
3. **One idea per graphic.** At most two graphic elements on screen besides captions, and one focal point per beat.
4. **Diagrams tell the truth.** A plan, section or massing shape drawn in a graphic follows the approved drawings, or carries a "Schematic" label.
5. **Licensed assets only.** Record the source and licence of every Lottie file, icon, font and sound before it goes into a render.
6. **Drafts only.** Renders are review copies until the owner says yes.

## Workflow

1. **Brief.** What the graphic must explain in one sentence, the house look (Monograph, Grid or the white-pen Doodle style), the output (full frame or a transparent overlay for another edit), and the frame rate and size of the edit it joins. Use the four-part look brief in [style-presets.md](references/style-presets.md) when a new look is needed.
2. **Pick the tool** from [credits-and-tools.md](references/credits-and-tools.md): Remotion for anything that ends as video, Lottie for designer-made vector loops, Manim (the explainer diagrams skill) for exact geometry, Blender (the render skill) for real 3D.
3. **Word cues.** Run `scripts/word_cues.py` on the voiceover's word timestamps with the cue words and graphic types. Fix every missing or too-close cue it reports before animating.
4. **Animate.** Build from the patterns in [frame-driven-animation.md](references/frame-driven-animation.md). Pen strokes use `scripts/StrokeWord.tsx` and [word-timed-strokes.md](references/word-timed-strokes.md); Lottie overlays use `scripts/LottieCue.tsx` and [lottie-overlays.md](references/lottie-overlays.md).
5. **Transitions.** Pick one from [scene-transitions.md](references/scene-transitions.md) per scene change, on a phrase boundary, and vary them.
6. **Render.** Full-frame H.264 for a finished insert; ProRes 4444 or WebM with alpha for an overlay. Render a still at every cue frame first; they are cheap and catch most mistakes.
7. **QA.** Check frames at 100% at the start, every cue, the middle and the end of each transition, and the last frame. Confirm each stroke starts within two frames of its word, nothing sits in the caption or platform safe zones, every number lands on its final value and holds long enough to read, and two renders of the same frame match.
8. **Hand off** with the verification record from the house rules, the cue table and the asset licence list.

## Quick reference

| Task | Pattern |
|---|---|
| Fade, slide, scale | `interpolate(frame, [a, b], [from, to], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })` |
| Natural settle | `spring({ frame: frame - start, fps, config: { damping: 200 } })` |
| Start something at a word | `<Sequence from={cueFrame}>` around the element |
| Line that draws itself | `evolvePath(progress, d)` from `@remotion/paths` |
| Lottie overlay | `<Lottie animationData={data} />` from `@remotion/lottie` inside a `Sequence` |
| Scene change | `TransitionSeries` from `@remotion/transitions`, or a clip-path wipe |
| Check a frame | `npx remotion still <entry> <id> out.png --frame=<n>` |

## Scope

This skill makes graphics. Cutting, captions, doodle style, sound and delivery belong to the Video Editor skill; geometry-exact diagrams to the explainer diagrams skill; README and demo GIFs to the README demos skill.
