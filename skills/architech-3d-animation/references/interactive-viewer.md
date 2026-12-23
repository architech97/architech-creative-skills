# Interactive 3D viewer and deterministic capture

Use this when the deliverable is a browser viewer (building, then floor, then room, with a sun or time-of-day slider) that may also export a vertical reel. Three.js and GSAP are optional: use them when the project already has that stack. No GPU is required for a simple viewer; keep a still and a text fallback if WebGL fails.

Revit, CAD or the named model revision stays the source of truth. The viewer displays exported geometry; it does not become the model.

## Scene rules

1. Load a `.glb` exported from the approved model, real-world scale, Y-up. Name cameras and parts so the viewer can find them.
2. One canvas. Cap pixel ratio. Provide keyboard and touch controls, reduced-motion behaviour, and a poster image.
3. Hierarchy: site or building → floor → room. Each step is a named state, not a hidden mesh hunt.
4. A sun or time slider changes light only. Geometry, openings and floor levels stay fixed.

## Deterministic `renderAt(t)`

For capture, the page is a function of time:

```javascript
window.READY = false;
window.renderAt = function (t) {
  // t is seconds. Same t must draw the same frame, in any order.
  applyState(sampleTimeline(t));  // camera, floor, room, sun from timing.json
  renderer.render(scene, camera);
};
// after models, fonts and the first frame:
window.READY = true;
```

- Drive GSAP tweens from `t`, or bake them to a timeline sampled by `t`. Do not leave tweens on the wall clock.
- No `Math.random()`, `Date`, `requestAnimationFrame` state or CSS animation during capture. Seed any noise.
- Read beat times from one `timing.json` (the reel format is in the Video Editor skill). Picture, captions and sound share that clock.
- Serve over HTTP, never `file://`.

## Capture a reel

1. Open the page in headless Chromium and wait for `window.READY`.
2. For frame `i` in `0 .. N-1`, call `renderAt(i / fps)` and save the canvas. A loop never renders frame `N`.
3. Encode with ffmpeg. Optional: Playwright can script the same loop if it is already installed; a small Puppeteer or Chromium screenshot loop is enough.
4. Run the Video Editor export QA and visual-review pack on the MP4.

Interactive use stays live: pointer, keyboard and the sun slider. Capture mode freezes those inputs and reads only `t`.
