# From floor plan to editable model and film

An image of a plan is an interpretation input. It does not identify the construction dimensions, levels, wall buildup or structural scheme by itself. Accept a measured CAD/BIM file when available instead of tracing a raster image.

## Source ledger before geometry

Record scale or known anchor length, units, origin, story elevations, wall thicknesses, doors/windows and their offsets, room identifiers, and every unknown. Verify two independent dimensions against the controlling drawing; a single calibration cannot establish that a scanned plan is undistorted. Separate the evidence ledger from assumptions. If dimensions are missing, issue a concept model with named uncertainties, not a working drawing.

## Native model first

- Trace boundary and partitions against the dimensioned plan. Preserve stable IDs for rooms and openings. Check the wall intersections, door swings, outward-facing elevations and conflicting annotations before adding furniture.
- Verify an editable deliverable by reopening the native file in its target tool, changing one known non-destructive parameter in a copy, and reading it back. A browser mesh or a static image is not native CAD or BIM. A SketchUp file is not a Revit family; native categories and parameters require a separate checked BIM route.
- The [SketchUp connector for Claude](https://help.sketchup.com/en/sketchup-claude-connector) documents generating editable SKP files from prompts/images and producing a new file for each iteration, rather than modifying an existing SKP in place. Treat it as an optional concept route, not a replacement for measured geometry. Confirm the live entitlement, data destinations and rights before any use.

## Model-to-view handoff

Hand the verified model to the animation specialist for eye-level waypoints, a camera-height and clearance check, and a plan-located exterior/interior sequence. Keep one revision in the plan overlay, editable model, render and viewer export. Render same-camera clay and finished frames; compare two fixed landmarks and occlusion at each transition. Any unseen elevation or finish is a named assumption. Furniture may be a separate concept layer only.

If an approved generative service is available, send a locked clean camera view rather than a rough plan. A generated video may be a useful illustration but its apparent movement does not prove a real camera path or a walkable model. Keep the unaltered model render as the fallback. Use an explicit cut when viewpoints are unmatched.

The worked sequence is a conceptual process, not an automated plan-recognition algorithm or a verified connector trial. Record file format, approvals and remaining uncertainties on delivery. The original model, not the photoreal finish, is the source for measurements.
