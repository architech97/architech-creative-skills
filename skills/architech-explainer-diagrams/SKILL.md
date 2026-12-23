---
name: architech-explainer-diagrams
description: Build evidence-linked architecture and technical diagrams as editorial SVG, offline interactive HTML, or timed Manim clips and overlays. Use for workflows, project relationships, plans/sections, dimension builds and narrated how-it-works figures.
---

# ArchiTECH Explainer Diagrams

Diagrams that build on screen while the voice explains them, drawn from numbers rather than by eye, so what the viewer sees is what the drawing says. Shared rules on consent, truth, colour and the verification record are in [the house rules](references/architech-house.md).

## Choose the output

For a document or review, choose [editorial SVG or offline interactive HTML](references/editorial-diagrams.md). Add interaction only if it answers a distinct question; retain the full static explanation. For narration or overlays, follow the timed Manim workflow below.

## Rules for timed diagrams

1. **Numbers come from the source.** Dimensions, areas, angles and counts come from the drawings or the brief, are stored once at the top of the scene, and every label is computed from them. Never type a result into a label.
2. **Schematic means labelled.** A simplified plan or section says "Schematic" or "Not to scale" on screen, unless it is drawn to scale from the drawings.
3. **One beat, one idea.** A beat is 2-6 seconds of one build: draw, transform, highlight, settle.
4. **Voice leads.** Beats are timed to the locked voiceover's word timestamps.
5. **House look.** Monograph or Grid colours from the house rules, one accent, readable type at phone size.
6. **Drafts only.** Clips are review copies until the owner says yes.

## Workflow

1. **Brief.** The sentence each beat explains, the numbers it shows and their source, the look, and whether the clip is full frame or an overlay. When a number or its source is missing, send the house brief lock and do not draw a stand-in figure.
2. **Pick beats** from [beat-catalogue.md](references/beat-catalogue.md). Most explainers need two to four.
3. **Set up** the scene from `scripts/explainer_beats.py`: vertical frame, colours, fonts and the source numbers at the top. Setup, timing and rendering are in [manim-render-and-timing.md](references/manim-render-and-timing.md).
4. **Time** each beat's `run_time` and `wait` from the word cues, so each build lands as its word is spoken.
5. **Render** a low-quality preview, check it, then render at full quality (`-qh` for 1080x1920 at 30 fps once the config is set). Use `--transparent` with a MOV for overlays.
6. **QA.** At 100%: every label matches its computed value, text is at least 40 px tall at 1080 wide, nothing touches the caption or platform safe zones, lines are crisp, the last frame holds at least a second, and the clip's length matches the narration it covers. Coded clips use the Motion Graphics preview grid, and a note changes only the named beat. For the offline interactive HTML, record default, hover, selected and exploded, whichever of those states exist, and patch only the state named.
7. **Hand off** the clip, the source of every number, and the verification record to the Video Editor skill.

## Scope

The Video Editor also ships `scripts/manim_explainer.py` with three generic beats (plan to 3D, version timeline, diagram build) and their compositing commands. Use those for a quick insert; use this skill when the diagram carries project numbers, which its scenes compute from the source.


Exact 2D and simple 3D geometry. Photoreal or lit 3D belongs to the 2D/3D Render skill; kinetic type, pen strokes and Lottie overlays to the Motion Graphics skill; cutting and captions to the Video Editor skill.
