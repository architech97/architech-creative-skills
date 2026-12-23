# Interactive architectural web showcase

Use this when a visitor should enter a building in the browser: orbit the exterior, change the hour, pick a floor, inspect a room, then send an inquiry. The scene, camera and capture rules stay in [interactive-viewer.md](interactive-viewer.md). Page chrome, inquiry forms and phone layout belong to the UI/UX Design and Frontend Build skills.

Revit, CAD or the named model revision remains the source of truth. The showcase displays that model. It does not invent floors, rooms or openings.

## Visitor journey

Build the visit as one continuous place, not a stack of unrelated pages.

1. **Elevation preloader.** While assets load, draw the approved elevation as a line figure. No fake percentage. When the scene is ready, the drawing settles into the header mark without a flash.
2. **Exterior orbit.** The visitor turns the building, zooms, and sees real openings. A drag is never treated as a click.
3. **Four hours.** Morning, Afternoon, Dusk and Night are labelled lighting states. Sun, sky, shadows and interior glow follow one clock. Geometry stays fixed.
4. **Floor picker and cutaway.** Hover or focus lights a floor and shows its facts from the data file. Choosing a floor lifts the storeys above, then opens that floor. Close the current floor fully before opening another.
5. **Room or zone inspection.** Enter at eye height. A linked 2D plan highlights the same room. Looking round is 360 degrees, with a compass and a way back. Walking to the next room should feel like a move, not a slide change.
6. **Inquiry sheet.** Prefill the chosen floor or room. Validate kindly. Keep focus inside the sheet; Escape closes it. If nothing is sent to a server, say so under the button.

Decide early what must stay live 3D and what may be a prepared picture. Anything the visitor turns stays 3D. A room they stand in may be a 360 still if live lighting is too heavy, provided the eye point comes from the same measurement file as the model.

Warm the first floor and the first room behind the preloader so the opening click does not stutter. Draw at full sharpness when the camera is still. While the visitor is dragging or flying, a slightly lighter frame is acceptable. Redraw shadows only when the light or the geometry has moved.

## One store, one measurement file

Keep view, floor, room, hour and inquiry target in one store. Buttons, the plan, the keyboard and the menu only write to that store. Camera, cutaway and panels listen.

Every length, floor height and eye point comes from one data file in metres. The 3D scene, the plan, the 360 pictures and the labels all read it. That is what lets the camera land in a room without the furniture jumping.

Camera flights add the visitor's own turn during the move, not after landing. Panels wait until the camera has started, and leave before the next flight.

## Agent build method

Work in short, checkable steps.

1. Paste a master brief: the building, the journey, the four hours, phone and laptop, and that the model revision is locked.
2. Send one feature prompt at a time. Each prompt names the state it writes and the screenshot that proves it.
3. For a hard motion (cutaway order, camera hand-off, room walk), attach plain-English pseudocode: states, order, what must not jump.
4. After each step, capture laptop and phone screenshots of the same state. Fix from the picture, not from a longer paragraph.
5. Try rude orders on purpose: another floor while one is opening, the menu from inside a room, a drag during a flight. Nothing may stay open, empty or snapped.
6. Record a full visit and look for sudden frame jumps. Check reduced motion, keyboard use and a narrow phone.

A useful prompt is one sentence plus the screenshot. A site-wide rule is asked once.

## Public playbook, private source

When the client source must stay private, a public repository may still teach the method:

- ordered prompts
- plain-English pseudocode for state and motion
- build notes and the decisions that were reversed
- screenshots of each journey step, laptop and phone

Do not publish client meshes, keys, private paths or the production source. Label a concept as a concept. Credit every third-party model and sky. The playbook is not a substitute for the approved drawings.

## Checks before review

- Preloader, orbit, four hours, every floor on the picker, every room on the plan, inquiry sheet, laptop and phone.
- Plan highlight matches the 3D room.
- Upper floors return when the visitor leaves the cutaway.
- Poster still and text fallback if WebGL fails.
- No watermark, no invented room names, no measurement taken from a picture.

## Cutaway that can be read

A floor choice is not done when the storeys have moved. The open floor has to be readable in the screenshot.

- Cornices, ceiling slabs and roof lids that belong to the storey above must leave with that storey. A solid lid left on the chosen floor turns the cutaway into a blank plane, even when the room markers still project.
- Frame the open floor and the lifted stack in the same view. A camera parked straight above the slab hides the lift and fills the frame with one surface.
- Keep partitions and furniture darker than the floor so the rooms read at the cutaway distance. Pale fittings on a pale floor disappear.
- Set fog so its near distance sits beyond the farthest camera used on a phone. A wide mobile orbit otherwise washes the house into the sky.
- Let the lift and the camera finish on slow frames. A tight delta cap can leave the cutaway half open when a headless capture fires.
- On a phone, the plan and the room card sit above the dock. A panel that covers the dock, or a plan clipped by it, fails the visit.
- Hold the WebGL canvas until the elevation drawing has finished or been skipped. A headless screenshot can otherwise paint the canvas over the preloader even when the drawing is still on screen.
- Capture the open floor, one room, dusk or night, and the phone hero. A hero still alone does not prove the cutaway.
