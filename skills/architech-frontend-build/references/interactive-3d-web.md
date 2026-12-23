# Interactive 3D on the web

Two single-file viewers for a `.glb` that already came out of the 2D/3D Render export: metres, Y-up, modifiers applied, cameras off, baked colour, roughness and normal. One Three.js canvas. Cap the pixel ratio. Show a poster first. Marker text and part names come from the drawings or the brief. When a name or a sentence is missing, leave that marker out and list it in the house brief lock. The close-up move defaults to about 0.7 s when the brief is silent; write that default into the lock.

These notes are original. A public creative-studio guide from [@ElevenCreative](https://x.com/ElevenCreative) suggested a marker tour and an assembly explainer. The limits and the wording here are ours, and no step needs that studio, a named model or a connector.

## Shared build

- One HTML file. Three.js is the viewer these templates assume, from a pinned local copy or a CDN the owner has already accepted. If the project already has another WebGL viewer, keep it and apply the same controls. No framework for a single canvas.
- The canvas is the picture. The title, the buttons and the cards are HTML, with visible names.
- Pixel ratio: at most 1.5 when the frame is under 700 px wide, at most 2 otherwise.

```js
const narrow = canvas.clientWidth < 700;
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, narrow ? 1.5 : 2));
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
```

- Drag rotates, and the wheel or a pinch zooms, with limits so the model stays in frame. Buttons do the same jobs: turn left, turn right, zoom in, zoom out, reset, full screen. Escape clears a selection.
- Poster: a still of the opening view, the same aspect as the frame, with alt text that calls it a visualisation. The button reads "Open the model". If WebGL fails, the still and a short description stay on the page.
- Reduced motion: camera changes cut. Nothing orbits on its own. The slider and the buttons still work.
- Lights: the rig named in the brief. A second rig only when the brief supplies one. Reset returns the camera, the selection, the explode amount and the lights to the opening state.
- Sound stays off until the owner accepts a quoted cost for a new narration or effect. A file they already provided gets controls and does not play on load.
- Say "Visualisation" on the page when a visitor could take the model for a photograph.

## Template A. Project model or diorama

Use this for a site, a massing model or a small project the visitor turns and inspects.

1. Load the `.glb`. Check one known dimension, such as a door or a storey, against the drawings before showing it.
2. Opening camera: the three-quarter view named in the brief, at a height a person could stand.
3. Markers come from the export's `hs_` empties, or from a supplied list. Each marker has an id, a name and at most two sentences, copied from the supplied `assets.json` or the brief. Use four hotspots only when the brief already contains four facts. A missing fact stays on the gap list.

```json
{ "id": "entry", "name": "from the drawing", "sentences": ["from the brief"], "position": [0, 1.6, 4] }
```

4. Choosing a marker moves the camera to its close-up. The card shows the supplied name and sentences. Closing the card returns to the wide view.
5. Buttons: lights, only if two rigs were supplied; reset; full screen.
6. Narration or a short effect is a separate yes. The words on screen are the supplied script. Highlight a word only from supplied timings. With no timings, show the script as a transcript and mark sync as not verified.

Review shots: opening view, one marker chosen, the close-up, after reset, reduced motion, and the poster with the canvas closed.

## Template B. Exploded-view explainer

Use this when the `.glb` already has separate objects for the parts the drawings name. The page opens assembled.

1. A slider runs from 0 (assembled) to 1 (exploded). Parts travel on the axes in the brief: floors along Y, layers outward. Gaps are the distances in the drawings. When a gap was not given, propose it in the brief lock (one storey taken from the drawings, or 1.0 m when that height is also missing) and wait.
2. Rotate and zoom work at every slider value. A keyboard user can move the slider and reach every part button.
3. The part list is buttons. Names are copied from the drawings, in the order the brief gives. Choosing a part isolates it: the others dim, the camera frames it, and a short seating motion plays only when the brief describes that motion. Escape returns to the whole assembly.
4. Poster of the assembled view. Reduced motion keeps the slider and skips the seating motion.
5. A documentary voiceover uses the supplied script and the supplied part names. Highlight the phrase that matches the supplied timing. Every fact and every part name comes from the drawings or the brief. Paid speech waits for a yes. With no timings, the script sits under the viewer as a transcript.

```json
{ "id": "roof", "name": "from the drawing", "axis": "y", "gapMetres": 1.0 }
```

Review shots: assembled, halfway, fully exploded, one part isolated, keyboard focus on the part list, reduced motion, and the poster.

## After a note

A comment on one state (the slider at a given value, the entry card, the close-up) changes that state. Other camera positions, copy and part offsets stay. Save the labelled shots again for the state you changed.

## Check before hand-off

- One canvas, pixel ratio capped, no console errors.
- A door or a storey matches the drawing.
- Every marker and part name traces to a source line.
- The keyboard path reaches open, rotate, zoom, markers or parts, reset and full screen, with a visible focus ring.
- Reduced motion cuts the camera move. Sound does not start by itself.
- The poster and the text remain when JavaScript or WebGL is unavailable.
- Verification record: what was opened, which states, and anything left as not verified.
