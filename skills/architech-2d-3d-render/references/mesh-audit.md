# Technical mesh audit

Use this when a Blender model must survive rendering, interchange, hard-surface assembly or 3D printing. A clean clay still is not a mesh audit. Report technical findings separately from the visual review in [mesh-review.md](mesh-review.md).

The four helpers below are adapted from [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT, Copyright 2026 OpenVibeModel Contributors). They read a saved file. They do not rewrite the design.

## Before you run a check

1. Work on a copy of the approved model. Leave the source file untouched.
2. Switch the target objects out of Edit Mode, then save. Edit Mode saves can hide an unflushed cage.
3. Write down the intended openings. A door reveal, a window rebate and a planned construction joint are allowed boundaries. An accidental crack is not. Counting every open edge without that list mixes design with damage.
4. Prefer `--out` and then read the JSON. Blender's startup banner can pollute a piped stdout capture.

Exit code 0 without `--require-pass` or `--strict-exit` means the script finished measuring. It does not mean the mesh passed.

## What the checks look for

| Signal | Why it matters on a building, interior or fixture |
| --- | --- |
| Non-manifold edges and vertices | Three or more faces on one edge, or a bow-tie vertex, break booleans, bevels and print slices |
| Boundary edges | Open shells leak in renders and fail watertight print checks unless the opening is intentional |
| Flipped or inconsistent normals | Facades shade inside-out; glass and metal pick up the wrong highlight |
| N-gons and triangles | Fine on many hard-surface boolean results; a problem when a later subdivision or deformation needs quads |
| Self-intersection | Same-island fold-through is a real defect. Cross-island overlap can be a legal nested part |
| Negative scale | Common after a mirrored import; apply scale, then recalculate outward normals |
| Print readiness | Millimetre units, watertight shells, wall thickness, overhangs and bed contact |

Open shells can be fully inverted with no local winding error. After the script, turn on Face Orientation in the viewport and inspect cladding, linings and single-sided panels by eye.

A Solidify modifier can close a crack in the evaluated mesh while the cage still has the hole. Read both the cage and the evaluated counts.

## Commands

Replace `model.blend` with the saved working copy. Always pass `--factory-startup` on background runs.

```bash
# Quad or mixed architectural mesh. Add --strict-closed for a sealed volume.
blender -b --factory-startup --disable-autoexec model.blend --python-exit-code 1 --python scripts/check_quad_mesh.py -- --out work/quad_mesh.json

# Hard-surface parts, booleans and assembly gaps. Optional clearance table.
blender -b --factory-startup --disable-autoexec model.blend --python-exit-code 1 --python scripts/check_hardsurface.py -- --rules work/clearance.json --out work/hardsurface.json

# Print solids. Confirm millimetre scene scale first.
blender -b --factory-startup --disable-autoexec model.blend --python-exit-code 1 --python scripts/check_print_mesh.py -- --min-wall-mm 1.5 --overhang-angle 45 --out work/print_mesh.json

# PNG maps, tangent normals and tiling density. No Blender required.
python3 scripts/check_maps.py --normal export/wall_normal.png --map export/wall_albedo.png --require-pot --out work/maps.json
```

`--object Name` can be repeated. `check_quad_mesh.py` also accepts `--strict-quads` and `--require-pass`. `check_hardsurface.py` does not treat a planar boolean n-gon as a failure. `check_print_mesh.py` marks a non-millimetre `scale_length` as degraded unless you pass `--ignore-unit-scale`.

## Verdicts

Every script reports `pass`, `fail` or `degraded`.

- **Pass:** the measured checks met the stated thresholds.
- **Fail:** a hard defect is present, such as a non-manifold edge, an inverted closed shell or a wall thinner than the limit.
- **Degraded:** a check was skipped, a hidden object was not evaluated, a BVH budget was exceeded, or print units were not millimetres. Do not call a degraded run a pass.

The scripts do not see excluded collections, un-instanced geometry, other scenes, or a render subdivision level that differs from the viewport. Inspect those by hand.

## After a repair

Re-run the same script on the saved file. Then look at front, three-quarter, side, rear, top and a low angle under a directional light. A local fix that heals one joint can push a crease onto the neighbouring bay. Record the object names, the report path, the failures, the fixes and anything you did not test.

Hard-surface boolean and CAD notes live in [hardsurface-and-cad.md](hardsurface-and-cad.md). Print preparation lives in [print-prep.md](print-prep.md).
