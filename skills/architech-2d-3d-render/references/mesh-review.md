# Separate visual review from technical review

A mesh can pass every script and still look wrong. A handsome still can hide a non-manifold joint. Keep three reports apart: technical audit, visual review, and the owner's decision. None of them replaces the others.

Adapted in English from the dual review method in [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT). Character likeness, facial performance and costume critique are out of scope.

## Technical pass

Run the checks in [mesh-audit.md](mesh-audit.md) on a saved copy. Record `pass`, `fail` or `degraded`, the report path, and anything the scripts cannot see. Do not convert a technical pass into a claim that the building, interior or fixture looks right.

## Visual pass

Lock camera, light, exposure and subdivision before comparing rounds. A moved camera is a new view, not proof that the form improved.

Look at more than a front and a side:

- Front, three-quarter, opposite three-quarter, side, rear, top and a low angle.
- Clay or matte under a directional light with real shadow, so dents and pinched highlights show.
- A glossy preview on curved metal, glass or lacquer.
- A silhouette, and a small thumbnail, to test whether the mass still reads.
- Close views of the joints, reveals and fixture ends that just changed.

Orthographic views are for matching drawings. They are a poor final check of bulk. Use a 50 to 85 mm perspective for the way a person would see a room or a printed model, and a longer lens when you need to judge proportion without wide-angle swell.

Read the surface, not only the outline. A smooth silhouette can still hide a twisted highlight, a collapsed cove or a hard step where two finishes meet.

## How to write the review

List every visual problem you can see, then sort by cause: camera, proportion, volume, topology, a later modifier, or a material. Fix the earliest cause. After each fix, repeat the multi-angle set. Do not stop after one corrected screenshot.

Stop and hand back when the remaining choices are matters of taste the brief did not lock, such as a slightly warmer stone or a softer bevel. Do not keep iterating those without the owner.

House rules still apply: the approved design stays fixed, visualisation is labelled, and nothing is treated as finished until the owner says yes.
