# Interactive 3D viewer and deterministic capture

Use this when the deliverable is a browser viewer (building, then floor, then room, with a sun or time-of-day slider) that may also export a vertical reel. Three.js and GSAP are optional: use them when the project already has that stack. No GPU is required for a simple viewer; keep a still and a text fallback if WebGL fails.

Revit, CAD or the named model revision stays the source of truth. The viewer displays exported geometry; it does not become the model.

Keep the helper small. Reuse the project's existing canvas, controls and token file. Do not add a second viewer framework, a state library or a capture stack the brief did not ask for. Validation, keyboard access and the still fallback stay in, even when the rest of the code is cut.

## Scene rules

1. Load a `.glb` exported from the approved model, real-world scale, Y-up. Name cameras and parts so the viewer can find them.
2. One canvas. Cap pixel ratio. Provide keyboard and touch controls, reduced-motion behaviour, and a poster image.
3. Hierarchy: site or building → floor → room. Each step is a named state, not a hidden mesh hunt.
4. A sun or time slider changes light only. Geometry, openings and floor levels stay fixed.
5. For the full visitor journey, ordered prompts and the public-playbook pattern, follow [web-showcase-playbook.md](web-showcase-playbook.md).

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

## Twelve look passes for a lit architectural scene

A default MeshStandardMaterial under one light reads as plastic. Build the look in this order. Change **one** pass, render the same camera, and inspect that still before the next pass. Do not stack all twelve in one prompt.

Baseline passes to evaluate for architecture: 01–05 and 12; skip redundant occlusion when the lighting solution already accounts for contact. Passes 06–11 depend on materials, reflections, atmosphere and genuinely bright sources. A matte dry room needs neither a pool effect nor a decorative glow.

These passes do not change massing, openings or floor levels. If a look pass hides a modelling error, fix the model.

### Materials (01-03)

| Pass | What to add | Architecture use | Inspect |
|---|---|---|---|
| 01 Procedural noise | World-space value noise or fbm on albedo, no image maps required | Flat wood, plaster and stone that otherwise read as a single swatch | Grain scale against a door or tile joint; no swimming when the camera moves |
| 02 Normal mapping | `normalMap`, or a height-derived perturbation of shading normals (not actual geometry) | Plank gaps, timber grain, stone arrises, tile joints | Light rakes across the grooves; openings and wall planes stay flat |
| 03 Roughness map | `roughnessMap` so one surface can be glossy in places and matte in others | Honed versus polished stone, worn timber, dry versus damp paving | Specular breakup follows the material, not a uniform plastic shine |

### Light and contact (04-06)

| Pass | What to add | Architecture use | Inspect |
|---|---|---|---|
| 04 Ambient occlusion | `GTAOPass` from the Three.js examples, kept subtle | Dark contact under counters, furniture, skirtings and wall junctions | Creases sit in the joints; large wall faces do not go muddy |
| 05 Soft directional shadows | `DirectionalLight.castShadow`, `PCFShadowMap`, 2048 map, raise `shadow.radius` | Sun or a single key so chairs, people and the building meet the ground | No floating feet or furniture; shadow edges are soft, not jagged |
| 06 Subsurface scattering | Use a scattering-capable shader if available; transmission or an emissive approximation is a different effect and must be identified as such | Paper lampshades, curtains, translucent screens (situational) | The fixture glows from within; nearby walls pick up a little colour |

### Water and edges (07-09)

| Pass | What to add | Architecture use | Inspect |
|---|---|---|---|
| 07 Planar reflection | `Reflector`, or a mirrored camera rendered to a texture | Pools, reflecting basins, polished stone floors | The reflection matches the camera; ripple is slight; geometry is not mirrored twice |
| 08 Water caustics | Animated caustic projection on surfaces below the waterline | Pool floors and wet steps (situational) | Caustics stay under the waterline and follow `t` during capture |
| 09 Fresnel rim | Prefer the material's physical Fresnel reflectance; an artistic grazing-edge approximation is optional | Separate a dark facade or a figure from a night background (situational) | The rim is a hairline, not a neon outline |

### Camera and post (10-12)

| Pass | What to add | Architecture use | Inspect |
|---|---|---|---|
| 10 Volumetric fog | True volumetric scattering if supported; `FogExp2` approximates distance attenuation only | Distance haze and faint lamp halos on a night exterior (situational) | Near rooms stay clear; fog does not hide openings the shot is meant to show |
| 11 Emissive bloom | `UnrealBloomPass` with a high threshold, emissive fixtures only | Downlights, cove lighting, a lit sign that belongs to the design | Only lamps bloom; plaster and sky stay clean |
| 12 ACES filmic tone mapping | `renderer.toneMapping = THREE.ACESFilmicToneMapping`, then tune exposure | Every lit scene, after the earlier passes | Lamp cores keep detail; whites do not clip; the approved light option still reads |

For real-time rendering, record renderer version, working colour space, texture colour-space settings (colour maps versus data maps), exposure and display transform. Match the same camera and inspect baseline versus each enabled pass; named shader effects are not proof of implementation. On a weak device, drop 04, 08, 10 and 11 first and keep a poster still. Capture mode must sample any animated noise, caustic or fog from `t`, never from the wall clock.

Inspiration only: the twelve-pass order was informed by the public note [12 names that take a 3D scene from plastic to lit (Three.js)](https://gist.github.com/vk8242428/d8465ebaa9b65f905c9fd278484e10d2). A related visual demonstration is [Ali's realism reel](https://www.instagram.com/reel/DhVKMwOzeMP/). The architectural application, conditional effects and verification checks are original guidance.
