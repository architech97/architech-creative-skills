# Prompt template library

67 templates in 13 groups. Every template has a **Preserve** clause and a **No** clause. Replace each [PLACEHOLDER] with project facts; never leave one unfilled. Attach the original source as image 1 unless the template says otherwise. Outputs are visualisations only and must never be used to take dimensions.

**Shared lock** (paste at the start of any source-locked edit; it is the GEOMETRY LOCK block in [prompt-framework.md](prompt-framework.md), and every locked template also ends with that file's FRAMING line):

> Edit the attached source image. Keep the building or room geometry, proportions, floor count, roof form, every opening, mullion, column, railing, moulding and existing fixture with its count, plus the camera position, lens, height, crop and aspect ratio, exactly as in the source. Only surfaces, light and air change.

**Shared finish** (optional, paste before the No clause): a capture preset from prompt-framework.md, then "natural exposure, true-to-life colour, fine grain".

---

## A. Base photoreal passes

### A1. Model screenshot to photoreal exterior
[Shared lock] Turn this [SOFTWARE] view of the [BUILDING TYPE] into a photoreal exterior photograph. Materials: [FACADE MATERIAL] with real joints and slight weathering, [FRAME MATERIAL] frames, [ROOF MATERIAL] roof. Lighting: [TIME OF DAY], sun from [DIRECTION], [SKY]. Setting: [SITE CONTEXT]. [Shared finish] Preserve the silhouette, floor lines, opening positions and entrance. No extra storeys, no new windows, no plastic surfaces, no text or watermark.

### A2. White massing model to materials
[Shared lock] This is a white massing model. Give each plain surface its finish from [MATERIAL PALETTE] while every edge, void and roof line stays exactly where the model draws it. Soft daylight from [DIRECTION], clear contact shadows on the ground. [Shared finish] Keep the volumes and the camera. No new openings, no rounded corners, no details that alter the form.

### A3. Basic render to photoreal upgrade
[Shared lock] Upgrade this basic render of the [BUILDING TYPE] to photographic realism: natural sky, believable reflections in glass, surfaces with light weathering, varied planting. Keep the existing materials and colours. [Shared finish] Preserve all materials, colours and fixtures as designed. No restyling, no HDR look, no oversaturation.

### A4. Perspective sketch to render
[Shared lock] Treat this hand-drawn perspective of the [BUILDING TYPE] as the outline to follow: each drawn line marks an edge, opening, roof or step. Make it read as a photograph with [MATERIAL PALETTE] under [TIME OF DAY] light from [DIRECTION]. Keep the drawn viewpoint and proportions. No reshaped form, no extra storeys or windows, no pencil lines left in the image.

### A5. Drawn elevation to rendered elevation
[Shared lock] Render this front elevation of the [BUILDING TYPE] flat-on, as a measured drawing would show it, in even light: [MATERIAL] with visible joints, a plain neutral ground and sky. Keep every bay, sill and head height and the roof profile from the drawing. No perspective, no openings the drawing lacks, no shadows that obscure the facade.

### A6. Interior model view to photoreal interior
[Shared lock] Turn this [SOFTWARE] interior view of the [ROOM TYPE] into a photoreal interior photograph. Materials: [FLOOR], [WALL FINISH], [JOINERY] with real texture, seams and slight wear. Light: daylight from the existing [WINDOWS / SKYLIGHT], soft bounce, existing lamps as designed. Keep furniture where the model places it. [Shared finish, 24–35 mm] Preserve room proportions, ceiling height, openings and furniture layout. No added windows, no moved walls, no clutter, no furniture that is too large for the room.

### A7. Room sketch to a photographed interior
[Shared lock] Turn this sketch of the [ROOM TYPE] into a photograph of a room people use: [MATERIAL PALETTE], a few pieces of furniture that fit the drawn plan, [TIME OF DAY] daylight. Keep the sketched walls, ceiling line, openings and viewpoint. No rearranged room, no windows beyond the sketch, no decorative clutter.

### A8. Photo of an existing space to proposed design
Edit the attached photo of the existing [ROOM / BUILDING]. Keep the camera, the structural shell, window and door positions and ceiling height. Apply the proposed design: [DESIGN CHANGES], materials [MATERIAL PALETTE], lighting [LIGHTING]. Preserve the existing structure and openings unless a change is listed. No moved structural walls, no changed window sizes, no invented views outside the photo.

---

## B. Lighting and time of day

### B1. Golden hour
[Shared lock] Relight only: late golden hour, low warm sun from [DIRECTION] raking across the facade, long soft shadows toward [OPPOSITE DIRECTION], sky [SKY DESCRIPTION] with warm haze at the horizon. Existing exterior lights off. Preserve all fixtures and the facade colour underneath the warm light. No orange filter look, no added lights, no blown highlights.

### B2. Day to blue hour / dusk
[Shared lock] Relight only: blue hour, deep blue sky fading to a faint warm band at the horizon. Only existing exterior fixtures switched on, warm [2700–3000] K with soft falloff. Interior light varies room by room, some rooms dim or dark, curtains and furniture faintly visible. Ground dry unless rain is intended. Preserve every existing fixture; keep them lit, not multiplied. No new sconces or uplights, no uniform glow in every window, no neon.

### B3. Night
[Shared lock] Relight only: night, dark sky with slight gradient, warm interior light through windows, uneven between rooms, existing exterior lights on, soft pools of light on the ground, faint reflections in glass. Preserve the silhouette and all openings, readable in the dark. No added light sources, no windows burnt out to pure white, no pure black facade.

### B4. Night to day
[Shared lock] Relight only: change this night view to [MORNING / MIDDAY] daylight, sun from [DIRECTION], natural sky, exterior lights off, glass reflecting the daytime sky. Preserve the building colours as they appear in daylight and all fixtures. No leftover night glow, no dusk tint.

### B5. Overcast material check
[Shared lock] Relight only: bright, even overcast sky, soft shadows, finishes shown in their true colour and grain, glass reflecting a pale sky. Keep the rhythm of the facade and every material tone. No patches of sun, no strong shadows, no tint.

### B7. Light through coloured glass
[Shared lock] Relight only: low sun through the [STAINED / COLOURED] glass, coloured pools on the floor and [COLUMNS / WALLS], deep but readable shadows; expose for the stone so the glass glows without clipping to white. Preserve tracery, glass divisions and every fixture. No added haze unless asked, no glow around the windows.

**Twin rule (B1-B4):** when a day and a dusk view must match for a cross-fade or wipe, make both from the same source and say "reuse exactly the same trees, wall, planters, lawn edges and neighbours, in the same positions and sizes".

### B6. Interior mood lighting
[Shared lock] Change only the lighting mood of this interior to [EVENING LAMPLIGHT / WARM AFTERNOON / COOL MORNING]: [DESCRIBE SOURCES], soft layered shadows, natural falloff. Preserve furniture, finishes and layout. No new lamps, no coloured light effects unless requested, no changed materials.

---

## C. Materials, furniture and style

### C1. Exterior material swap by description
[Shared lock] Replace only the [TARGET SURFACE] material with [NEW MATERIAL], showing realistic [JOINT / PANEL] size, edges, reveals and reflectance; keep all other materials. Preserve the surface boundaries, openings and details. No change to geometry, no material bleeding onto frames or trim, no glossy finish unless specified.

### C2. Material swap from a reference sample
[Shared lock] Image 2 is a material sample only. Apply the material in image 2 to [TARGET SURFACE] at a realistic texture scale, with correct joints and edges. Preserve the design and all other surfaces. No copying of objects, lighting or composition from the sample image, no stretched or tiled-looking texture.

### C3. Interior finish swap
[Shared lock] Change only the [FLOOR / WALL / JOINERY] finish to [NEW FINISH], with correct grain or pattern direction, seams and sheen. Preserve furniture, layout, lighting and camera. No changed furniture, no pattern at the wrong scale.

### C4. Furniture swap by description
[Shared lock] Replace only the [FURNITURE ITEM] with a [STYLE] [FURNITURE ITEM] in [COLOUR / MATERIAL], same position and footprint, true scale to the room and to the [DOOR / COUNTER] nearby. Preserve everything else. No extra furniture, no resized room, no floating legs.

### C5. Furniture swap from a reference
[Shared lock] Image 2 shows the replacement [FURNITURE ITEM]. Put that exact piece in place of the existing one, same position, correct scale and perspective, lit by the room's light with a contact shadow. Preserve the room and all other furniture. No copying of the reference background, no duplicated pieces.

### C6. Interior style change
[Shared lock] Restyle this interior to [TARGET STYLE] by changing finishes, furniture and decor only: [STYLE CUES]. Keep the architecture. Preserve walls, openings, ceiling, built-in positions and camera. No structural changes, no moved windows, no clutter.

### C7. Apply a moodboard's materials
[Shared lock] Image 2 is a moodboard. Take only its material and colour palette and apply it to the existing surfaces of image 1, matching each surface to the closest suitable swatch. Preserve geometry, layout and camera. No added objects from the moodboard, no layout changes.

### C8. Surface imperfections pass
[Shared lock] Add subtle real-world imperfections only: faint streaks under sills, slight tonal variation, dust at junctions, minor wear on edges, small variations in paving. Preserve all design elements and colours. No heavy dirt, no damage, no stains that look like defects, no geometry change.

---

## D. Weather, season and atmosphere

### D1. Rain
[Shared lock] Add light rain: fine visible rain, damp [PAVING] with soft reflections, slightly darker wet surfaces, grey sky, people with umbrellas only if requested. Preserve geometry and material colours. No dramatic storm effects, no ground that reflects like a mirror, no changed lighting direction on the building beyond the overcast condition.

### D2. Fog or mist
[Shared lock] Add a thin early fog: near objects clear, the building gently softened, the distance dissolving in pale layers. Keep the massing and the entrance easy to read. No heavy, theatrical mist, nothing that hides the way in.

### D3. Snow or winter
[Shared lock] Add [LIGHT / MODERATE] snow lying on ledges, roofs and other flat surfaces, trees bare or lightly dusted, soft cold daylight. Keep roof lines, openings and paths. No blizzard, no snow clinging to vertical walls.

### D4. After rain in a monsoon climate
[Shared lock] Show the scene just after rain in [REGION]: wet paving drying in patches, fresh greens, clearing sky with broken clouds, soft light. Preserve geometry, planting positions and fixtures. No flooding unless requested, no dramatic storm clouds.

---

## E. Context, site and aerial

### E1. Place the model in a site context
[Shared lock] Place this [BUILDING TYPE] in [CONTEXT TYPE, e.g. quiet residential street / tropical garden / business district] in [REGION], with neighbouring buildings or landscape at believable scale, regional vegetation and a matching sky. Preserve the building exactly, including its base and ground line. No building that floats alone without surroundings, no invented landmarks, no neighbours out of scale with the context.

### E2. Landscape and planting design
[Shared lock] Add the designed landscape: [PLANTING TYPES], [PAVING], [BOUNDARY], arranged as in [LANDSCAPE PLAN / DESCRIPTION]. Preserve the building and site boundaries. No unrequested planting, no plants blocking the entrance, no repeated cloned trees.

### E3. Streetscape at eye level
[Shared lock] Show the [BUILDING TYPE] from the street at eye level within its [STREET TYPE], a few pedestrians at true scale, parked cars only if plausible, neighbouring facades aligned to the street. Preserve the outline of the building and where the entrance sits. No wide-angle bending at the frame edges, no invented signage.

### E4. Oblique aerial of site
Using the site plan and available model views as references, create an oblique aerial visualisation of the [PROJECT TYPE] on its site, showing roofscape, access, paths and neighbours. Preserve the footprint, orientation and site boundary from the plan. No invented roof forms that contradict the drawings, no map labels or annotations, no roofs with bent or warped planes. Label as visualisation.

### E5. Topography and slope
Using the model or site views as references, visualise the [PROJECT TYPE] on its sloping site with terraces, retaining walls and the access route as designed. Preserve levels and slope from the site drawings. No flattened ground, no unsupported cantilevers. Label as visualisation.

---

## F. Camera and composition

### F1. New camera angle
Image 1 is the approved design. Create a new view of the same building from [NEW VIEWPOINT], at [CAMERA HEIGHT] with a [LENS] mm lens, same materials, lighting and context. Use any other attached views to keep unseen sides consistent. Preserve the design, proportions and materials from image 1. No redesigned facades, no added elements. If the new side is not shown in any source, mark the result as speculative visualisation.

### F2. Arrival view at eye level
[Shared lock] Show the walk up to the entrance from standing height, about 1.6 m: the path in front, the building filling the middle of the frame, the background calm, [LENS] mm with verticals kept straight. Keep the entrance where the design puts it. No wide-angle bending, no oversized objects near the lens.

### F3. Detail close-up
Using the source view, create a close-up of [DETAIL: entrance / window reveal / railing / material junction] with the same materials and light, showing joints, fixings and edges as built. Preserve the detail's design and proportions. No invented hardware, no decorative props, no warped glass.

### F4. Centred view along an axis
[Shared lock] Look straight down [AXIS] through the [ROOM], with the aligned openings framing [DESTINATION] at the far end, [LENS] mm, everything symmetrical about the centre line. Keep the openings where they are. No stretching at the edges, no shifted doorways.

### F5. Long-lens context view
Image 1 is the approved design. From further away with an [85] mm lens, stack foreground planting, the facade and the distant [CONTEXT] into layers under hazy [TIME OF DAY] light. Keep the facade and the relative sizes true. The building stays sharp; no flattened or distorted geometry.

### F6. Raised view into a courtyard
Image 1 is the approved design. Look down into the [COURTYARD / ROOFSCAPE] from [HEIGHT] so the roofs, the open space and the paths read together, [LENS] mm, soft morning light. Keep the footprint, the courtyard's shape and every roof plane as the drawings show them. No fisheye bending, no roofs the drawings lack. Label as visualisation.

---

## G. People, vehicles and life

### G1. Add people at true scale
[Shared lock] Add [NUMBER] candid people: [ACTIVITY AND PLACEMENT], natural clothing and skin, lit by the same light with matching contact shadows. Scale them to the architecture: an adult beside the [DOOR] is slightly shorter than the door leaf. Preserve all architecture. No posed catalogue look, no giant or miniature people, no people blocking the entrance.

### G2. Add vehicles
[Shared lock] Add [NUMBER] [VEHICLE TYPE] at [PLACEMENT], correct scale against the garage or porch, natural reflections, blank or unreadable plates. Preserve the architecture. No extra vehicles, no readable text, no vehicles intersecting walls.

### G3. Add animals or birds
[Shared lock] Add [ANIMAL] [ACTIVITY] at [PLACEMENT], true scale, and/or [NUMBER] small birds at [PLACEMENT]. Preserve the architecture. No oversized animals, no repeated cloned birds.

### G4. Foreground motion blur
[Shared lock] Add a softly motion-blurred [PERSON / VEHICLE] passing in the foreground at [PLACEMENT], keeping the building sharp. Preserve the architecture and exposure. No blur on the building, no smeared background.

---

## H. Construction stages and states

### H1. Finished building to under construction
[Shared lock] Show this building at the [STAGE: structure / envelope / finishing] stage: exposed [RCC FRAME / STEEL / MASONRY], scaffolding at [LOCATIONS], [FORMWORK / PROPS], site fencing, stacked materials, a few workers in safety gear at true scale. Keep the designed structural grid and floor levels. Preserve the overall massing, floor count and opening positions of the final design. No extra floors, no changed structure, no readable signage or logos.

### H2. Bare shell interior
[Shared lock] Show this interior as a bare developer shell: unfinished [PLASTER / BLOCK] walls, bare screed floor, exposed ceiling slab with services, openings as designed. Preserve walls, openings and ceiling height. No furniture, no finishes, no moved walls.

### H3. Developer finish interior
[Shared lock] Show this interior with basic developer finishes: plain painted walls, simple [FLOOR] flooring, basic light points, empty of furniture. Preserve layout, openings and ceiling. No decor, no furniture, no design changes.

### H4. Aged or abandoned state
[Shared lock] Show this building [YEARS] after abandonment: weathered surfaces, peeling paint, broken glass in some windows, vegetation growing at edges, dust. Preserve the structure, openings and massing. No collapse unless requested, no changed design.

---

## I. 2D outputs: plans

### I1. Rendered floor plan from CAD
Use the attached CAD floor plan as the exact underlay. Create a top-down rendered floor plan: walls as solid [WALL COLOUR] with the CAD thickness, floors in [FLOOR FINISH] per room, furniture and sanitary fittings as simple top views in the positions shown, soft ambient shading. Keep the plan orientation. Preserve all walls, openings, door swings, stairs and room boundaries exactly as drawn. No moved or added walls, no extra rooms, no added or altered dimensions or labels. Room names only if requested, copied exactly from the CAD.

### I2. Minimalist floor plan from CAD
Use the attached CAD floor plan as the exact underlay. Create a minimalist plan: thin clean line work in black or grey, walls as a single solid tone, no textures, simple furniture outlines, white background. Preserve every wall, opening, stair and fixture position from the CAD. No decorative textures, no added rooms, no invented labels or dimensions.

### I3. Coloured zoning plan
Use the attached CAD plan as the exact underlay. Fill each zone with a flat colour by use: [ZONE = COLOUR LIST], walls in dark grey, legend at [POSITION] using the zone names given. Preserve the plan geometry exactly. No recoloured walls, no changed room boundaries, no invented zones.

### I4. Site plan render
Use the attached CAD site plan as the exact underlay. Render it top-down: building footprints as drawn, paving, lawn, planting as simple top-view symbols, trees with soft shadows toward [DIRECTION]. Preserve boundaries, footprints and paths. No moved buildings, no added structures, no altered setbacks.

---

## J. 2D outputs: sections, axonometrics and exploded views

### J1. Rendered section
Use the attached section drawing as the exact underlay. Render it as a 2D section: cut walls and slabs as solid tone, materials shown beyond the cut with light shading, people at true scale for reference if requested. Preserve floor levels, slab thicknesses, roof profile and openings as drawn. No changed levels, no added floors, no invented structure.

### J2. Section perspective
Using the model views and the section drawing, show a perspective cut through [CUT LOCATION] that reveals how the rooms stack and connect across levels, in [MATERIAL PALETTE] with daylight from [DIRECTION]. Keep levels, room order and structure as drawn. No added storeys, no stairs that couldn't be built. Label as visualisation.

### J3. Axonometric view
Create an axonometric view of the [BUILDING / ROOM / ASSEMBLY] from [DIRECTION], parallel projection with no perspective convergence, clean materials [MATERIAL PALETTE], soft shadows, plain background. Preserve proportions and the arrangement from the model or drawings. No perspective distortion, no added parts.

### J4. Exploded axonometric
Create an exploded axonometric of the [BUILDING / ASSEMBLY] with layers separated vertically: [LAYER LIST, e.g. roof, upper floor, structure, ground floor, site], each layer aligned on one vertical axis, thin dashed alignment lines if requested, plain background. Preserve the parts and their order from the model. No missing or invented parts, no reordered layers.

---

## K. Sketches, diagrams and concept images

### K1. Render to pencil sketch
Turn the attached image into a hand-drawn pencil sketch: confident line work, light hatching for shadow, white paper, same view and composition. Preserve the geometry, openings and proportions of the source. No added elements, no colour unless requested, no text.

### K2. Physical model mock-up
Turn the attached image into a photo of a physical architectural model in [MODEL MATERIAL: white card / timber / 3D-printed resin], on a [BASE], studio lighting, same viewpoint. Preserve massing and openings. No photographic real-world landscape, no text.

### K3. Concept diagram: circulation or zoning
Create a clean concept diagram for [TOPIC: circulation / zoning / daylight / ventilation] over the [PLAN / AXONOMETRIC] underlay, using [COLOUR] arrows and simple shapes, and a minimal legend with only these labels: [LABELS]. Preserve the underlay geometry. No invented labels, no clutter, no changed plan.

---

## L. Moodboards and presentation boards

### L1. Material moodboard from a render
From the attached render, create a material moodboard: [NUMBER] swatches cropped from the visible finishes ([LIST FINISHES]), arranged on a [BACKGROUND] with generous spacing and small captions using only these names: [MATERIAL NAMES]. Preserve the actual colours and textures from the render. No new materials, no invented brand names, no misspelled captions.

### L2. Furniture and decor moodboard
Create a moodboard for the [ROOM TYPE] in [STYLE]: [FURNITURE PIECES], [LIGHTING FIXTURES], [TEXTILES], [ACCESSORIES], arranged on a neutral background with balanced spacing. Preserve the palette [PALETTE]. No brand logos, no text unless requested, no cluttered collage.

### L3. Editorial presentation board
Create a presentation board for the [PROJECT TYPE] on [BOARD SIZE / ORIENTATION]: the hero render largest, [NUMBER] supporting views, the plan and one section from the attached drawings, a material strip, title "[TITLE]" and short captions [CAPTIONS]. Use a clear grid, consistent margins and [TYPE STYLE]. Preserve all views and drawings as supplied. No altered drawings, no invented dimensions, no placeholder text.

### L4. Storytelling board
Create a visual storytelling board explaining [DESIGN INTENT] for the [PROJECT TYPE]: a sequence of [NUMBER] panels from [START: site / concept] to [END: finished view], with sketches, diagrams and renders in order, captions [CAPTIONS]. Preserve the design across panels. No inconsistent designs between panels, no invented text.

---

## M. Locked series and repairs

### M1. Locked cut-out: new ground and sky
Photorealistic background edit of this architectural render. The [BUILDING, PORCH, STEPS, PAVING] are a LOCKED cut-out of an exact design: keep them pixel-identical; do not redraw, restyle, move, resize, recolour or relight them. Change ONLY the [FLAT GROUND] and the [PLAIN SKY]. Ground: [REAL LAWN WITH NATURAL VARIATION], contact shadows that agree with the existing sun from [DIRECTION], [HEDGES, PLANTERS]. Behind and beside the building, never in front of or overlapping it: [REGIONAL TREES], [BOUNDARY WALL ABOUT 1.8 M], [NEIGHBOURS SOFTLY OUT OF FOCUS]. Sky: [LATE-AFTERNOON BLUE, LIGHT HAZE, THIN HIGH CLOUDS]. Keep the exact camera, framing, perspective and size. No people, cars, text or watermark.

### M2. Grey placeholders to people
Edit this image, same size. The grey 3D figures are placeholders: turn each into a real [VISITOR / RESIDENT] exactly where it stands, at the same size, direction and height in the frame, following the people rules in prompt-framework.md. [MIX THAT FITS THE PLACE], ordinary [SEASON] clothes, faces mostly turned away or in profile. Add no person where there is no figure, remove none. GEOMETRY LOCK: everything else stays pixel for pixel as it is.

### M3. People added to an approved photo
ADD [NUMBER] people to this exact photograph and change nothing else, same format, highest resolution. FRAMING IS LOCKED: same camera, same moment; the [FURNITURE, RUG, WINDOWS, LAMPS, ART] stay at the same pixel positions and sizes, so the result can be laid over the original. People ([TIME], [ROOM]): [PERSON 1: AGE, EVERYDAY CLOTHES, ACTION, PLACE]; [PERSON 2]. Real proportions for this room ([DOOR 2.1 M]). Preserve every object. No redrawn furniture or fabric.

### M4. New view of a locked design, with a Design DNA
The uploaded image is the locked master design. Keep the building exactly the same: no change to massing, floors, columns, railings, windows, the [ROUGHLY N WALL LIGHTS] or materials; only the camera position changes. View: [VIEWPOINT, TIME OF DAY]. DESIGN DNA (identical for every view of this series): [ONE PARAGRAPH: WALLS, MOULDINGS, COLUMNS, RAILINGS, FRAMES, DOORS, PAVING, LIGHT FITTINGS AS MODELLED, LANDSCAPE]. Capture: [PRESET]. Preserve the DNA word for word across the series. No redesigned facades; mark any side no source shows as speculative.

Write the Design DNA once and paste it unchanged; fix a wrong view on its own and never edit the DNA mid-series.

### M5. Tall view stitched from two halves
Render both halves from the scene with about 15% overlap and make the lower half with A1 or A6. Then, in the same chat: This is the upper part of the very same photograph, taken at the same moment; its bottom strip shows the same things as the top strip of the picture you just made. Give it exactly the same exposure, white balance, colour, sharpness and grain so the two join without a step. [SAME ELEMENT LIST AND SURFACES.] No people. Preserve every element where the render has it. No HDR, no glow, no haze.

### M6. Documentary interior
[Shared lock] Turn this 3D render of the [LARGE INTERIOR] into an unretouched documentary photograph, using the documentary capture preset. MATERIALS are the point of this picture: keep and sharpen the real surface of each material as the render shows it: [EACH STONE, METAL, WOOD AND GLASS BY NAME WITH TEXTURE]. Well looked after, about [N] years old. Lamps and windows may burn out a little; deep shade where the render is dark. Neutral white balance. Preserve every column, vault cell, window, lamp and glass division with its count. No HDR, no glow, no haze, no painted noise, no repeated pattern.

---

## Index by task

| Task | Templates |
|---|---|
| First photoreal pass from model, clay, sketch, elevation, interior or photo | A1–A8 |
| Day, golden hour, dusk, night, overcast, interior mood, coloured glass | B1–B7 |
| Materials, furniture, style, moodboard-driven finishes | C1–C8 |
| Rain, fog, snow, after rain | D1–D4 |
| Context placement, landscape, street, aerial, slope | E1–E5 |
| Camera change, approach, detail, axis, long lens, courtyard | F1–F6 |
| People, vehicles, animals, motion | G1–G4 |
| Under construction, shell, developer finish, aged | H1–H4 |
| Rendered, minimalist, zoning and site plans | I1–I4 |
| Sections, axonometric, exploded | J1–J4 |
| Sketch, model mock-up, diagrams | K1–K3 |
| Moodboards and presentation boards | L1–L4 |
| Locked cut-out, placeholders to people, Design DNA series, stitched halves, documentary interiors | M1–M6 |
