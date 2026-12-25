# Route by the deliverable, not the tool

| The work needs | Lead specialist | Hand off or verify |
| --- | --- | --- |
| Measured-scene study from permitted phone footage | ArchiTECH 2D/3D Render | Camera solve, source ledger, independent lengths and unresolved geometry; no survey or BIM claim |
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

## Hybrid architectural spatial experiences

Use this route when a visitor needs to explore an architectural or retail space, rather than simply watch a film. Lead with 3D Animation for source coordinates and camera paths, then Frontend Build for the interface and device testing. 2D/3D Render owns visual fidelity.

| Representation | Use it for | Do not claim |
| --- | --- | --- |
| Live 3D geometry | Orbiting a building, selecting a floor, isolating components, inspecting a section | Measurement accuracy unless checked against the authoritative model |
| Rendered 360-degree panorama | Looking around from a fixed, accurately located viewpoint; photoreal lighting at lower interactive cost | Free walking or a fully editable room |
| Navigable 3D environment | Free movement, collision, accessible routes and object interaction | A functioning walkthrough until controls and clearances are tested |
| Poster and annotated plan | Immediate overview, keyboard navigation or a no-WebGL alternative | A working live viewer |

### Build an original spatial experience

1. Begin with a source-derived overview and an accessible location list. Every location record needs an ID, label, plan coordinate, camera pose, source revision and fallback image. Keep the authoritative dimensions, coordinate convention and asset units consistent across representations.
2. Make the overview selectable: floor, room, feature or component. Selecting a destination highlights its location in both plan and model. Keep one clear way back and a reset that restores the original camera and selection.
3. For a floor reveal, isolate or move only identified storeys or parts. Use a stable assembled view, an intermediate preview and a final isolated state. Illustrative removal is not a construction or demolition sequence.
4. Move to a verified eye-level viewpoint using an eased path. When changing from real geometry to a panorama, match position, orientation and lighting at the handoff. If the views cannot be aligned, use an explicit cut rather than a misleading continuous transition.
5. Offer day/dusk or material variants only when supported by the approved model; use shared camera settings and consistent geometry. For an AI-enhanced still, label it and keep the unaltered base available. A changed aperture or camera is a different view, not comparison evidence.
6. Use the existing site stack, theme and design specification. Keep the main content usable before the scene loads; provide clickable/tappable location lists, visible progress, retry and a still/plan alternative. Never require scroll hijacking, hover, audio or a high-end GPU to find essential information.

### Device and delivery gates

- Load the poster before heavy geometry. Fetch only needed assets, test first-interaction stalls, reuse repeated meshes/materials, reclaim GPU resources when leaving the scene and render continuously only while the scene actually changes.
- Choose quality from measured frame times and available device capabilities. Reduce optional shadows, effects or resolution before compromising meaningful geometry. Measure cold load and responsiveness on throttled mobile and desktop profiles; separate emulated tests from actual phone results.
- Verify each location's source mapping, every selection/reset, and the beginning, middle and end of each camera move, including interrupted moves. Test keyboard focus, non-drag pointer input, touch/scroll, reduced-motion jump or fade, failed assets and unavailable WebGL. Confirm the fallback stays meaningful.
- Record browser version, resolution, scene and asset revisions, measured frame times, screenshots and untested devices. Semantic browser checks can confirm controls and text, but real graphical rendering is required for lighting, clipping, visual layout and camera continuity.

### Reference credits

These original workflow notes are informed by publicly documented design methods: [Premier Real Estate](https://github.com/alagappan567/resort-3d-website-showcase/blob/main/how-we-made.md) (hybrid models and panoramas), [The Wok](https://github.com/alagappan567/3d-table-booking/blob/main/docs/how-we-made-it.md) (poster-first loading and spatial selection), [Vinara Infra](https://github.com/alagappan567/vinara-website-build-story) (site-plan navigation) and [Matchday Arena](https://github.com/alagappan567/matchday-arena-showcase/blob/main/HOW-WE-MADE.md) (staged navigation and device-specific quality). These are showcases, not included implementations. No source code, private assets, prompts or distinctive designs are reproduced. Author-reported performance is not an independently verified result.
