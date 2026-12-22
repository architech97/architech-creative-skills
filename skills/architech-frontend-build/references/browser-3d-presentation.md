# Browser 3D presentation

Use this when an approved architectural model, interior or fixture must appear on a page. Keep the project's existing stack. Three.js is optional. This pack does not add it as a dependency.

These notes are original writing for web presentation of architecture. They take loading, lighting and fallback ideas from public three.js skill notes, and a short caution from a public WebGPU splat engine. Game loops, scoring and combat cameras are out of scope. No upstream skill text or engine code is copied here.

## What the page must still do

- Show a poster still and a short text description if the canvas cannot run.
- Offer named view buttons, not only drag.
- Keep keyboard access, visible focus, reduced motion and a still path.
- Label the view as a visualisation when a visitor could take it for a photograph.
- Check one known dimension, such as a door, a storey or a fixture height, after load.

## Load the model

Prefer `.glb` in metres, Y-up, with the names the drawings use. After load, log the bounding box. A model that is 100 times too small was often exported in centimetres. Fix the export. Do not hide a unit error with a camera zoom.

Keep named parts if the page must isolate a door, a shelf or a fixture. A default mesh optimiser can flatten names, join parts and instance copies. If the page looks up `part_` or `hs_` names, turn those flatten, join and instance steps off, then validate the file.

If the file uses Draco, Meshopt or KTX2, attach the matching decoder from the same Three.js release the page already uses. A 404 on a decoder file is a missing asset, not a lighting bug.

One loaded root has one parent. Clone a fixture when the page needs two copies. Do not add the same object twice and expect two positions.

## Light and materials

Prove the mesh with an unlit or normal material first. A black canvas is often a camera inside the model, or a lit material with no light.

Default to a physically based material that matches glTF. Colour maps are sRGB. Normal, roughness and metalness maps stay linear. Loaders that read glTF usually tag this already. Maps you load yourself need the colour space set.

Use an environment map or a hemisphere fill, plus one key light. Older tutorials often use intensities that now look too dark. Fit any shadow camera to the room or the fixture, not to a huge empty volume. Turn shadows on in the renderer, the light and the meshes that should cast or receive them.

Pick one tone-mapping curve and keep it. If a post-processing chain is added, finish it so the canvas still receives tone mapping and the display colour space.

## WebGL first, WebGPU only when needed

Stay on a WebGL renderer unless the project already needs WebGPU features. A WebGPU renderer may fall back to WebGL 2, but custom GLSL materials and some post passes do not carry over. Test the actual target browsers. Do not promise WebGPU on a phone.

Cap the pixel ratio. A ratio of 2 on a 2x screen draws four times the pixels of 1. Start lower on a narrow frame and measure on the target device.

## Gaussian splat worlds

A splat scene draws many small oriented blobs instead of a triangle mesh. That can suit a captured site scan or an experimental landscape. It is visualisation. It is not a measured architectural model, a BIM extract or a fabrication file. Do not take dimensions from it.

One public engine, [mote](https://github.com/3merillon/mote), builds splat worlds from a density field in the browser. Its published requirement is desktop Chrome or Edge with WebGPU. Firefox, Safari and phones cannot run that engine yet. If a brief asks for that route:

- Say the browser limit in the handoff.
- Keep a poster and text fallback for every other visitor.
- Do not replace a drawing-accurate `.glb` of the project with a splat landscape.
- Treat captured or generated splats as illustrative context unless a survey source is named.

Do not vendor that engine into this pack.

## Check before hand-off

- Bounding box matches a known drawing dimension.
- Named parts the page needs still exist after any optimisation.
- Poster, text and named views work with the canvas closed.
- Reduced motion does not auto-orbit.
- Console is clean on the browsers the brief named.
- Anything not opened on a target device is marked not verified.

## Credits

Rewritten presentation notes. three.js loading, lighting and WebGL or WebGPU cautions were informed by [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0, copyright 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors). The wording, the architectural checks and the fallbacks here are modified for this pack. Game mechanics from that repository are not used. The splat-world caution is informed by [3merillon/mote](https://github.com/3merillon/mote) (MIT, copyright 2026 3merillon). No mote source, shader or media is included.
