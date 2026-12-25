# QA checklist: source drawing vs render

Run this on every output before it is shown as finished. Compare against the **original source** (model export or CAD), not against a previous AI result. Use a side-by-side or blend overlay (`scripts/side_by_side.py`) and inspect at 100% zoom.

Record each item with the status words in the house rules, a short note and a location (e.g. "first-floor balcony, left end").

## 1. Source and inputs

- [ ] Source identified: file, view name, model/drawing revision.
- [ ] Source is clean: no UI chrome, toolbars, gizmos, dimension text or watermarks.
- [ ] Output uses the original source as its base image (not an earlier AI edit).
- [ ] Every reference image has a stated role.

## 2. Geometry fidelity (exterior)

- [ ] Floor count matches: no extra or missing storeys.
- [ ] Massing, wings and roof form match the source and drawings.
- [ ] Openings match: count, position, size and proportion of every window and door.
- [ ] Mullions, transoms and glazing divisions match.
- [ ] Columns, pilasters, railings, balustrades, cornices and parapets match in count and position.
- [ ] Existing light fixtures, downpipes and vents kept; none added or removed.
- [ ] Steps, plinth, ramps and ground line match.
- [ ] Verticals are straight: no leaning, bowed or converging vertical edges unless the camera is intentionally tilted.
- [ ] Horizontals (floor lines, parapets) stay level and aligned.
- [ ] Glass is flat; no warped reflections that bend frames.

## 3. Geometry fidelity (interior)

- [ ] Room proportions, ceiling height and ceiling features match.
- [ ] Openings and built-ins match in position and size.
- [ ] Furniture layout matches the plan or model unless a swap was requested.
- [ ] Stairs have consistent risers and plausible geometry.
- [ ] No duplicated or floating furniture; legs meet the floor with contact shadows.
- [ ] Photo-derived blueprint studies: no doubled consoles, flipped seating or invented openings; sizes stay labelled as guesses. See [photo-to-blueprint-concept.md](photo-to-blueprint-concept.md).

## 4. Camera, framing and aspect

- [ ] Same camera position, height and lens as the source (unless a camera change was requested).
- [ ] Same crop and framing; no borders, letterboxing or unintended zoom.
- [ ] Aspect ratio matches the source or the requested delivery ratio.
- [ ] For a requested new camera: the view is consistent with other source views; unseen sides are flagged as speculative.

## 5. Human scale

- [ ] People are correctly sized against doors, steps and railings (human-scale table in the house rules).
- [ ] Placeholders replaced one for one: same number and positions, nobody added where there was no figure.
- [ ] Furniture, cars and planting are in proportion to doors and floor heights.
- [ ] Camera height reads as plausible (eye level about 1.5–1.7 m unless a low or high view was requested).
- [ ] Feet touch the ground; shadows connect to the figures.
- [ ] Scale cues in the prompt were respected; note any mismatch.

## 6. Light, materials and realism

- [ ] One coherent light direction; shadows agree with the sun or sky.
- [ ] Material joints, edges, reveals and texture scale look real.
- [ ] Surfaces have subtle variation, not a plastic uniform finish.
- [ ] Night/dusk: only existing fixtures lit; interior glow varies by room.
- [ ] Colour is true-to-life; no HDR halos or oversaturation.
- [ ] Weather effects are consistent (wet ground only when rain is intended).
- [ ] Vegetation is regionally plausible, varied and not cloned.

### Physically grounded realism pass

For a planned render, hold the source revision, camera, resolution and lighting option steady; test each material or light change with a matched crop. For AI image enhancement, describe the intended physical appearance instead of pretending the generator exposes shader controls.

| Concern | Render or prompt direction | Reject when |
| --- | --- | --- |
| Texture | Use scale-correct, stable colour variation; use normal mapping for shallow grain and separate roughness variation for specular response. | Repeated tiles, oversized grain, deformed edges or uniformly glossy stone. |
| Contact and illumination | Use coherent sky/key light, plausible bounced light and soft shadows; add subtle occlusion only where needed. | Floating furniture, muddy corners, shadows pointing in incompatible directions. |
| Material response | Apply translucency or subsurface scattering only to appropriate materials; glass refraction/transmission is not subsurface scattering. Reflections and Fresnel response depend on surface and view angle. | Opaque stone glows, mirrors disagree with the scene, or bright artificial rim outlines appear. |
| Environment | Use water caustics only with the relevant water and light path; use volume scattering only if atmospheric conditions justify it. | Decorative fog conceals details, pools project light onto unrelated surfaces. |
| Image formation | Select a documented tone-mapping/display transform suited to the renderer, tune exposure and retain highlight detail. Use emissive bloom sparingly for bright sources. | Blown windows, haloed edges, heavy colour casts or excessive HDR contrast. |

Do a neutral baseline and a revised same-camera still; inspect a material detail, a contact edge, a reflective surface if present and a bright/dark transition at native size. Record which changes are actually supported by the renderer and which are visual approximations. For animation, confirm those details do not shimmer or shift when the camera moves. A stronger look never excuses altered geometry. The interactive Three.js implementation has a separate twelve-pass guide in the 3D Animation skill.

## 7. 2D outputs (plans, sections, elevations, axonos, boards)

- [ ] Plan/section geometry matches the CAD underlay: walls, thicknesses, openings, stairs, fixtures.
- [ ] Plan orientation and north direction unchanged.
- [ ] No invented or altered dimensions, levels, room names or labels.
- [ ] Any labels or titles are spelled correctly and copied from the source or brief.
- [ ] Axonometric/exploded views use parallel projection; parts complete and in the right order.
- [ ] Exploded layers align on a single axis.
- [ ] Presentation boards: consistent grid and margins, drawings unaltered, no placeholder text.
- [ ] 2D outputs are labelled as presentation graphics; dimensions come from the CAD/model.

## 8. Series

- [ ] Same Design DNA, treatment and grade across every view of the set.
- [ ] Day and dusk twins line up when cross-faded.
- [ ] Stitched halves join without a step in exposure, colour or grain.

## 9. Output hygiene

- [ ] No generator watermark, logo, signature, border or caption.
- [ ] No garbled or readable fake text on signs, plates or screens.
- [ ] No compression artefacts, smearing or repeated texture patterns.
- [ ] After upscaling: facade rechecked against the source; no invented materials.

## 10. Honesty

- [ ] No dimension, area or quantity has been taken from the generated image.
- [ ] Any discrepancy between render and drawings is logged for the model owner, not silently fixed in the image.

## Run log template

```
Run ID:            [short name]
Date:              [date]
Source:            [file / view]   Revision: [rev]
Base image:        [original source? yes/no]
References:        [image 2: role] [image 3: role]
Tool / model:      [tool and version if known]
Settings:          [fidelity / control strength / seed if available]
Aspect ratio:      [e.g. 3:2]   Output size: [px]
Prompt:            [full prompt text]
Variable changed:  [one thing]
QA result:         [pass / fail + failed items]
Fix applied:       [local edit / re-run / none]
Status:            [draft / reviewed / approved by owner]
```

## Synthetic fixture: Courtyard Studio

A fictional test case, not a real project. Footprint 6,000 × 4,000 mm, finished floor at Z=0, ceiling Z=2,700 mm, north along +Y. A 900 × 2,100 mm door on the west wall. On the north wall (Y=4,000 mm) a window from X=3,000 to X=4,500 mm, sill Z=900 mm, head Z=2,100 mm. One asymmetric marker near the northeast corner. Interchange tolerance ±5 mm for this exercise only.

1. **Technical sheet:** an A3 plan, and a section at X=3,750 mm facing north, at 1:50. The 6,000 mm dimension plots at 120 mm at 100%; the section cuts the window. Check plotted length and model elevations.
2. **Interchange:** the receiving view measures the expected footprint and height with the marker northeast. A mirrored axis, wrong units or an undocumented offset fails.
3. **Atmosphere variant:** same camera, warmer late-afternoon daylight in place of cloudy light (template B1). Overlay window and roofline edges; reject any movement light or exposure can't explain.
4. **Walkthrough:** six seconds at 24 fps is 144 frames. Inspect the encoded file at the doorway crossing and the turn toward the window. Report clipping, roll or frame-count errors.
5. **One-photo permit plan:** don't invent dimensions or claim a measured document. Name the missing survey or authoritative plan and offer a non-measurable concept only.

Reference: [Autodesk Revit 2024 API units](https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Introduction/Application_and_Document/Revit_API_Revit_API_Developers_Guide_Introduction_Application_and_Document_Units_html.html).
