# Prompt framework

How to write or repair any render prompt. Templates are in [prompt-library.md](prompt-library.md).

## 1. The blocks

Write prompts as plain, ordered sentences under the same labelled blocks every time, so a series stays consistent and a fix touches one block. Capitals on the labels: models read them as weight. Leave out a block only when the job has nothing for it.

| Block | Job |
|---|---|
| Opening | An edit verb and the source: "Edit the attached source image." When framing keeps drifting: "This is an image edit, not a new image: the output must overlay the input pixel-for-pixel." Give format and size. |
| GEOMETRY LOCK (or FRAMING IS LOCKED when adding to a photo) | Massing, floor count, roof, every opening, mullion, column, railing, moulding and fixture with its count, plus camera position, lens, height, crop and aspect ratio. For a landmark or a proposal: "This is a specific model, not the real building; follow the attached image, not your memory." |
| SUBJECT and STYLE | What is shown, where, and the image character (photoreal photograph, watercolour presentation, line-and-tone axonometric) |
| CAPTURE | One camera, from section 6 |
| SURFACES (or MATERIALS) | Each finish with joints, edges, reveals, reflectance, texture scale and age |
| LIGHTING | One clear source, its direction and the shadow direction; only fixtures in the source lit |
| COLOUR and MOOD | White balance, grade, and atmosphere in a few words ("calm, lived-in, not a glossy brochure") |
| PEOPLE | "None", or count, activity, placement and the scale cues in section 5 |
| AVOID | The failures from section 7 that apply |
| KEEP | What the model is likely to touch and must not: real lanterns, an open sky, a chosen trim colour |
| FRAMING | Last line, every time: "overlay-exact. Do not zoom, shift, widen or extend the view: what touches each border of the input touches the same border at the same place in the output." Models weigh the last line heavily. |

Placement rule for anything added: trees, walls and neighbours go behind and beside the building, never over its outline; open sky stays open, with no branches or wires in front of the camera.

Before asking to "remove extra" anything, check the source: real lanterns, bollards or downpipes can look like AI additions in a relit image, and removing real design elements is as wrong as adding fake ones.

## 2. Edit, don't regenerate

With a source design, phrase the request as an edit of that image; edit models keep structure far better than text-to-image. Where a tool offers input fidelity, edge or depth control, or masks, favour strong adherence with moderate change and treat any slider value as a starting point to test. Settings differ by tool and version; check the current documentation rather than assuming.

## 3. Reference roles

- **Image 1 is always the original source** (model export or the approved render).
- **Image 2 onward** carry one named quality each, with what must not transfer: "use image 2 only for the warm dusk sky; do not copy its building or framing." A benchmark image is for quality only: "do not copy its architecture, cars or garden."
- Keep references consistent with each other (climate, time of day) unless contrast is the point, and use only images you have the right to use.

## 4. Iteration order

1. Base realism pass (materials and daylight), geometry locked.
2. Lighting study: golden hour, overcast, dusk, night.
3. Material or furniture options.
4. Weather or season.
5. People, vehicles, animals, styling.
6. Context or planting.

Keep the camera fixed through steps 2 to 5. A camera change is its own pass, and its output is a new view with its own QA. For a set of views, keep one aspect ratio, one grade and one style block so they read as one series.

## 5. People and scale

Treat people, vehicles and planting as indicators of scale and climate: few, candid, correctly sized, regionally plausible, naturally varied, never blocking the entrance or the facade rhythm.

Sizes to check against are in the human-scale table in the house rules (section 6).

- Tie size to a known element in the prompt: "an adult beside the entrance door is a little shorter than the door leaf".
- No giant foreground props, no miniature trees beside doors.
- Placeholders (grey dummies) only mark where someone stands and how tall they are; never copy their pose or clothes. Where there is no dummy there is nobody.
- Everyone different, nobody posing or looking at the camera, lit by the scene with contact shadows, five fingers, natural skin with pores and fine lines, ordinary current clothing for the place and season, no text on anything they hold or wear.

## 6. Capture, materials and ratios

| Capture preset | Line |
|---|---|
| Architectural (default) | Real architectural photograph, full-frame camera, 24mm tilt-shift lens, f/8, ISO 100, tripod at 1.6 m, verticals corrected |
| Interior | Full-frame camera, 16-20mm tilt-shift, f/8, ISO 200, tripod at 1.2-1.4 m, verticals stay vertical |
| Documentary interior | Unretouched documentary photograph, full-frame camera on a tripod, ISO 400 (or ISO 800 at 1/8 s), available light |
| Detail | 50-85mm, f/5.6, tripod; shallow focus only on the detail |
| Street | 35mm, 1/125 s, handheld at eye height, people caught mid-step |
| Aerial | Stabilised drone, 24mm equivalent, level horizon, deep focus |
| Lived-in snapshot | A phone photo by someone who lives there, slightly imperfect framing, natural indoor light |

Name one camera and modest settings; "8K, HDR, cinematic" pushes oversaturation. Deep focus for buildings.

Materials, described by texture and age:

- **Lime plaster:** warm ivory, fine aggregate, subtle tonal variation, faint rain streaks under sills and cornices.
- **Limestone:** cream-grey, block coursing, mortar joints, chipped arrises; soot in recesses when old, honed faces when new.
- **Granite:** fine speckled crystals, flat bush-hammered faces, thin joints.
- **Concrete:** pale, fine pores, formwork seams, faint water marks.
- **Brick:** colour varying brick to brick, recessed joints.
- **Timber:** open grain, worn where hands touch, oiled not glossy.
- **Metal:** dark bronze powder coat with slight specular; lead or copper with dull, uneven patina.
- **Glass:** reflects the actual sky and surroundings, some interior depth, never warped.
- **Paving:** honed stone with joints and gentle wear, dry and matte unless rain is asked for.
- **Planting:** uneven natural lawn, regional species at varied sizes, no cloned plants.
- **Age lines:** "well looked after, about fifteen years old: no grime, no cracks, no decay"; "centuries old: soot in recesses, rain streaks, moss in sheltered joints".

| Use | Ratio |
|---|---|
| Website hero | 16:9 or 3:2 |
| Project page image | 3:2 or 4:5 |
| Social post | 4:5 |
| Reel or story cover | 9:16 (layout rules in the video skill) |
| Detail or callout | 1:1 |

Keep the source ratio and framing unless a new crop is requested; ask for "no borders, no letterboxing". If the tool returns another size, resize for comparison only.

## 7. Avoid list

Pick what applies: extra floors, wings or roof forms; new, removed, resized or moved openings; added or removed fixtures, railings, columns or mouldings; warped, leaning or bowed verticals and bent mullions; floating elements; changed camera, crop or ratio; oversized or duplicated furniture; clutter and invented signage or text; AI, CGI or game look; HDR, glow, bloom, gloss; oversaturation and neon; over-sharpening, smudged or swimming textures; plastic or waxy surfaces; repeated tiles; fisheye or miniature look; branches in front of the camera; cranes or scaffolding unless asked; copied-looking people; cartoon pets; extra fingers; logos; watermark.

Positive phrasing often works better for scene content ("a quiet, empty street"); explicit negatives are still needed for design failures.

## 8. When the output drifts

| Symptom | Likely cause | Fix in the next prompt |
|---|---|---|
| New windows, extra sconces | Regenerated instead of edited, weak lock, an AI edit used as base | Edit the original source with the overlay line and an explicit fixture count |
| Zoomed, cropped or re-composed | Framing not locked hard enough | Open with the overlay line and repeat FRAMING last |
| Real fixtures gone | "Remove extra lights" without checking | Check the source; "keep all existing fixtures exactly as shown" |
| Copies another view | A different view attached as a reference | Use only the matching view as base; add mood references only |
| People giant, tiny or pasted in | No scale cue, odd camera height | Scale cues tied to doors and steps, contact shadows, lit by the scene |
| Plastic look | Clean CG input, even light | Real texture per material, one directional light, documentary capture, subtle grain |
| Orange or yellow cast | Warm light read as colour | "Neutral white balance; the stone is pale grey-beige, not orange" |
| A chosen colour reversed | Model "improving" the design | KEEP in capitals: "the trim stays DARK GREEN. Do not repaint it." |
| Materials change during upscale | Creative upscaling | Low-creativity upscale, then recheck |
| Invented roof or rear side | A view no source shows | Build it in 3D from the model, or label it speculative |

After two failed tries at the same fix, change approach (crop or mask the area, or fix it in the 3D scene) instead of rewording again. Ask for "reply with only the image" when the tool talks too much, and proofread every label when a board needs text.
