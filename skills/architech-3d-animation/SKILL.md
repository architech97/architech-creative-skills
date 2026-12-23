---
name: architech-3d-animation
description: ArchiTECH 3D Animation. Plan and produce 3D animation for architecture, products and spaces - camera fly-throughs, orbits and turntables, crane and dolly moves, exploded and assembly sequences, construction-phase builds, day-to-night and seasonal changes - in Blender, Twinmotion, Unreal, D5, Lumion or similar. Covers the shot list and timing, real camera language (lens, height, speed), eased keyframes, numeric motion specs, a tested pure-Python camera-path generator that writes keyframes as JSON and an SVG plan preview, a headless Blender turntable script, an optional interactive Three.js viewer with deterministic capture, render settings and sampling, frame-sequence output, and the edit and quality checks. Use it whenever someone wants a walkthrough, fly-through, turntable, 360 spin, animated section or exploded view, camera animation, interactive building viewer, web showcase, or "make this model move", even without saying 3D animation.
---

# ArchiTECH 3D Animation

A 3D animation is a short film with a camera that obeys physics. Plan the shots, move the camera like a person or a rig would, keep motion slow and eased, and render frames you can re-render. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md). For still renders use architech-2d-3d-render from the same pack.

## Rules

1. **Truthful model.** Animate the design as drawn; any change in materials, context or scale is labelled as illustrative.
2. **Real camera language.** Eye height about 1.6 m for walks, lenses 24-35 mm for interiors and 35-70 mm for exteriors, walking speed about 1.2 m/s, no barrel rolls.
3. **Ease everything.** Every move starts and ends with an ease; no sudden starts or stops, no speed change mid-shot without a reason.
4. **One idea per shot,** 4-8 seconds each, cut on motion or on a hold.
5. **Frames, not files.** Render numbered image sequences (PNG or EXR) so a crash costs frames, not the whole video; encode afterwards.
6. **Drafts for approval.** Low-sample previews first; full-quality renders only after the owner approves the moves.

## Workflow

1. **Brief.** What the animation must show, the length (15, 30 or 60 s), aspect ratio (16:9, 9:16, 1:1), the soundtrack or narration, and the delivery format. Use the house brief lock when a cited drawing or material requirement is missing.
2. **Shot list** using [camera-moves.md](references/camera-moves.md) and the numbers in [numeric-motion.md](references/numeric-motion.md): shot, move, lens, height, duration, what it reveals.
3. **Camera paths.** Generate eased keyframes with `scripts/camera_path.py` (orbit, walk along points, crane, dolly) and check the SVG plan preview against the site plan before opening the 3D tool.
4. **Blockout** in the 3D tool at low samples and low resolution; review timing with the soundtrack. Approve one still per beat and three labelled lighting options before a full sequence.
5. **Look.** Lighting, materials and post settings from [blender-animation-pipeline.md](references/blender-animation-pipeline.md) or the matching settings in your engine. For a browser viewer that can also export a reel, follow [interactive-viewer.md](references/interactive-viewer.md), including the twelve look passes applied one at a time. A full visitor journey (preloader, orbit, four hours, floor cutaway, room inspection, inquiry) is in [web-showcase-playbook.md](references/web-showcase-playbook.md). Locked-camera CPU stills of a GLB belong to architech-2d-3d-render from the same pack. For short films follow [cinematic-render-planning.md](references/cinematic-render-planning.md).
6. **Render** image sequences; for product or object spins use `scripts/turntable_blender.py` headless.
7. **Edit** with architech-video-editor: cut, grade, sound, titles; encode delivery and chat-sized copies.
8. **Check** for flicker, noise, popping geometry, scale against people and doors, motion sickness (too fast or too much rotation), then record what was verified. Translate vague pace feedback into a timed change before re-rendering. Keep technical findings and multi-angle visual notes apart, as in [blender-live-review.md](references/blender-live-review.md).

## Helpers

| Script | What it does |
|---|---|
| `scripts/camera_path.py` | Pure Python: eased camera keyframes for orbit, walk (through plan points at a set speed), crane and dolly moves; writes JSON (frame, position, target, lens) and an SVG plan preview |
| `scripts/turntable_blender.py` | Blender (bpy) script run headless: frames the selected or named object, adds a camera on an eased 360-degree orbit with a three-point light rig, and renders a PNG sequence |
