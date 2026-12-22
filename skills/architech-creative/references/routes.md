# Route by the deliverable, not the tool

| The work needs | Lead specialist | Hand off or verify |
| --- | --- | --- |
| Faithful still, clay render or rendered drawing | ArchiTECH 2D/3D Render | Source revision, camera, material/geometry locks and a checked image pair |
| Governed camera motion, orbit, exploded or build sequence | ArchiTECH 3D Animation | Scale, path, clipping checks, frame rate and review clip |
| Generated shot that must match a model or person | ArchiTECH Shot Direction | Approved control image, identity locks, time-coded beats, provenance and failed-shot notes |
| Final cut, captions and mix | ArchiTECH Video Editor | Approved footage, timed narration, captions, audio/visual checks and a named review export |
| Animated titles, line reveals or overlays | ArchiTECH Motion Graphics | Cues, safe areas, alpha or integration instructions |
| Editorial workflow, dimension, section or mechanism | ArchiTECH Explainer Diagrams | Source-linked SVG or offline HTML, or timed clip; disclose schematic views |
| Poster, cover, graphic identity or carousel | ArchiTECH Graphic Design | Legibility, intended format and editable source |
| Chart or decision figure built from data | ArchiTECH Data Visualisation | Source, units, sample or denominator, rounding and meaningful labels |
| Editable deck, browser deck or in-person talk | ArchiTECH Presentations | Decision or thesis, editable slides or offline HTML, speaker cues and target playback check |
| Mobile workflow or app screen spec | ArchiTECH App Design | Complete flow with empty, loading, error and recovery states |
| Website, layout, design system or read-only visual review | ArchiTECH UI/UX Design | Current DESIGN.md, affected route and task, evidence and scoped decisions |
| Implement a defined design | ArchiTECH Frontend Build | Approved behavior, current stack, responsive implementation and tested states |
| Maintainable README demo | ArchiTECH README Demos | Verified feature recording or labeled schematic, alt text, poster and compressed asset |

For editorial reports, books, spec sheets or print PDFs, use the entry skill’s [document workflow](production-handoff.md#reports-booklets-and-print) directly. Presentations is for talks, not a required document tool.

For a playable walkthrough, use 3D Animation for the camera/model stage and Frontend Build for an authorized interactive wrapper. Verify real controls in the destination viewer; a video of a walkthrough is not an interactive walkthrough. For an audio-only review or a caption/transcript deliverable, use the Video Editor's speech and sound checks without forcing a video export.

## Three common chains

- **Model → render → film → case study:** use a persistent camera or documented viewpoint. Approve identity and landmarks before cutting; carry labels and the source record into the site. Use a diagram only to explain something the render cannot show.
- **Audit → draft implementation:** reproduce one broken task on the real surface; note shared components that must stay untouched. Use UI/UX for diagnosis and Frontend Build for implementation. Leave unrelated audit findings as proposals.
- **Workflow → deck or README:** use a real example with representative sample data. Verify the result shown, distinguish a prototype from production, and keep a readable still for anyone who cannot play the motion.

At every handoff name the owner of the next decision. A still, an animation and a mock-up do not turn a reference model into fabrication documentation or prove a live product exists.

## Five model-led 3D workflows

These are optional production recipes, not new skills or bundled tools. Route by the deliverable.

| Deliverable | Lead → handoff | Minimum useful proof |
| --- | --- | --- |
| Complex cinematic shot | Shot Direction → 3D Animation for blocking → Video Editor | One clear action and one purposeful reveal. Block the shot in 3D before a generative finish; compare subject identity, geometry and motion with the approved reference. |
| Photoreal walkthrough film | 3D Animation → 2D/3D Render → Video Editor | One continuous eye-level camera move with a known start and end on the plan. Check openings, columns, proportions and parallax at both ends and the midpoint. |
| Interactive diorama | UI/UX Design → Frontend Build | A rotatable, zoomable scene with four labeled hotspots, each with a keyboard-reachable text equivalent, a source-linked fact and optional narration. |
| Browser game or guided tour | App Design → Frontend Build | One playable loop with desktop and touch controls, pause/reset and a clear end state. Add scoring only if it teaches something; offer a non-game route for portfolio visitors. |
| Interactive exploded explainer | 3D Animation → Frontend Build | Model parts keyed to source IDs. Check assembled, intermediate and exploded states, keyboard scrubbing, part isolation and reset. Label schematic travel separately from real assembly order. |

The Frontend Build note `interactive-3d-web` is the build spec for the diorama and the exploded explainer. The Shot Direction note `motion-reference` is the clay blockout passed to a photoreal model, with the slow-rotation limit kept.

**Original pilot.** Pick a model cleared for use and lock its revision. Mark an interior viewpoint on the actual plan. Render the camera pass in Blender and check the finished pass against it with matching camera, crop and timing. Reuse the same model and waypoint in the interactive viewer. A different camera angle is a new view, not before/after proof. Don't use effects that hide the architectural detail the shot is meant to show.

**Model choice.** Keep the deterministic render as the geometry record. For a generative finish, prefer the newest suitable model available in the approved account and intended interface. Use Seedance 2.6 when available and compatible with the approved inputs, credit quote and output settings; a web listing does not establish MCP or account availability. Verify rights and the live quote before submitting an asset. Try one short approved shot first; reject geometry drift and fall back to the clean render. Explain an older model choice rather than silently falling back or charging for a retry.

**Interactive delivery.** Use the existing stack; Three.js is optional and not a dependency of this pack. Check keyboard, touch, reduced motion and a still/text fallback for a failed 3D load. Keep narration opt-in with a transcript. If using ElevenCreative MCP, treat it as an optional media provider, not the engine for the controls. Keep required provenance and distinguish model-derived evidence from AI-enhanced output.

Attribution: [ElevenLabs' five workflow examples](https://www.instagram.com/p/DhOWmk0iAOf/) informed the concepts; the instructions here are original. [Seedance 2.6 listing](https://elevenlabs.io/video/seedance-26) is a provider reference, not an account or generation test.
