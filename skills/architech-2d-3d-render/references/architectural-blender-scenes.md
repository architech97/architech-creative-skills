# Architectural Blender scenes

Use this after the [Blender pipeline](blender-3d-pipeline.md) has a named source revision. The designed building stays locked. Surroundings, planting and street life may be illustrative, and they are labelled that way.

These notes are original writing. They take method ideas from public Blender skill packs and from a code-built city film, then rewrite them for architecture, interiors, fabrication and retail fixtures. No upstream skill text, scene file or media is copied here.

## Greybox before finish

Lock camera, lens, eye height and sun on grey boxes before materials or dressing. A wrong camera wastes every later hour. Check the same three moments on a moving shot: start, middle and end. A height guessed from one still is not a measurement.

Keep verticals vertical. Use camera shift for tall elevations. Interiors stay in the lens range already named in the pipeline. Depth of field stays off, or at a high f-stop, unless the brief asks for a detail shot.

## Collections and repeats

Name collections early: layout, architecture, fixtures, dressing, lights, cameras, references. Keep the world origin and north consistent with the authoritative model.

Instance repeated windows, mullions, retail bays, shelf uprights and fixture legs. Do not duplicate a unique mesh for every copy. Vary only the properties the drawings allow, such as a blind state, never the opening size.

Dress after the camera path is clear. Keep doors, aisles and the walk line free. Place a few props that explain use. Stop before every surface is filled. Do not block a window or a door without a reason from the brief.

## Look development

1. Clay or grey pass for form.
2. Neutral light to judge materials.
3. The shot light.
4. A screenshot after each pass.

Change one of material, light or camera per pass. If the form is wrong, fix the model. A roughness map does not repair a missing reveal.

Practical lamps need a visible fixture or a named source. Window light can use an area light in the opening. Keep one sun direction across a set. Calibrate shade against sun on the grey boxes before anyone judges brick or fabric.

Glass uses a plausible index of refraction. Do not oversaturate stone, timber or paint. No pure black or pure white albedo unless the brief is stylised.

## How small a part needs to be

Work out metres per pixel at the delivery width before adding bolts, joints or grain:

```
metres per pixel at distance D = D / ((lens_mm / 36) * output_width_px)
```

A part much smaller than about two pixels will not read, and it can flicker when the camera moves. Hero architecture still follows the drawings, even when a joint is small in frame. Distant context may drop unread detail. Never invent openings, storeys or fixture counts to fill a facade.

## Context city and procedural surroundings

A procedural street, roofscape or shop run is context, not the project. Label it illustrative. Storey heights, bay widths and roof types for the designed building come from the drawings, not from a generator default.

If a generator is used for background massing:

- Expose a seed so the same brief rebuilds the same street.
- Test the lowest and highest floor counts the brief allows.
- Instance window modules. Do not cut random holes that change a real elevation.
- Cap background triangle counts. Keep the project building at drawing accuracy.

Do not treat a generated city as a survey, a planning drawing or a fabrication model.

## Long stills and first-frame checks

Time one real frame on a quiet machine before promising an overnight still or sequence. The first GPU frame can be slower while shaders compile. Time the second frame.

Pack linked images into the `.blend`, or confirm every path, before a long render. A moved file can paint missing maps as flat colour and still finish. Open the first finished frame at full size. A shrunk preview hides missing textures, floating parts and unread joints.

If two test renders take the same time and look identical after a setting change, the setting did not arrive. Change something that must show, then measure again.

Keep a multilayer EXR or the needed passes when a later grade is planned. Fix exposure before a creative grade. Do not crush blacks to hide a lighting error. Keep glare off architectural plates unless the brief asks for it.

## Review

Judge the delivery pixels, not a small preview. Cut a large frame into tiles if it does not fit the screen at 100 percent. Record each fault with a location and a plain sentence. A vague note such as "the brick feels flat" is not a fix.

Required views for a still: the hero camera, one elevation or profile if proportion matters, and a clay of the same camera. Compare with the source model, not with an earlier pretty frame.

## Credits

Method ideas only, rewritten here: [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT, copyright 2026 blender-skills contributors), including its archviz, lighting, lookdev, scene assembly and set-dressing notes, and [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT, copyright 2026 the Cinematic City Blender contributors) for greybox-first camera and sun, pixel-size detail, packed textures and full-size review. No city mesh, texture, film frame or skill file from those repositories is included.
