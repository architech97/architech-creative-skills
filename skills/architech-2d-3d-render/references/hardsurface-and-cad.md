# Hard-surface modelling and the CAD bridge

Use this for retail fixtures, ironmongery, stairs, balustrades, mullions, cladding panels, joinery and other architectural details that are built from planes, cylinders and controlled curves. Keep the approved building geometry locked. This note covers how those parts are made and checked, not a new design.

Adapted in English from hard-surface and CAD guidance in [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT). Character armour, weapons and creature shells are out of scope.

## Choose the engine by the part

| Part | Prefer | Avoid |
| --- | --- | --- |
| Planar or regular machined pieces: brackets, frames, rails, shop fittings | Boolean, then a controlled bevel | Forcing every boolean n-gon into a quad during blockout |
| Curved shells: column drums, curved counters, vault linings | A clean guide surface, Shrinkwrap, Solidify, then transferred custom normals | Weighted Normal on a doubly curved shell after a cut |
| Thick relief, badges or vent grilles on a curve | Build the thickness on a plane, wrap a 2D lattice, Shrinkwrap only the lattice | Shrinkwrap on the thick solid, which flattens it |
| Tight print or assembly fits, repeated hole patterns, analytic fillets | Optional isolated `build123d` CAD, then import | Installing CAD packages into Blender's own Python |

Name every part before cutting it. If a dense concept sketch has a mark you cannot name as a function, do not boolean it yet.

## Boolean stack for planar work

On Blender 4.x and 5.x use solver `MANIFOLD` for closed manifold operands, or `EXACT` when an operand is an open shell. Do not use the old `FAST` name; current builds expose `FLOAT`, `EXACT` and `MANIFOLD`. Prefer `MANIFOLD` or `EXACT`. Treat `FLOAT` as unsafe for fittings.

Cutters must stick out past the target face by about 1 to 5 mm. A cutter that sits flush with the face can leave a sealed inner skin, so a slot becomes a hidden cavity.

When several cutters overlap, union them first, or use a collection operand. After a difference, check that the world bounding box did not grow. A silent switch from difference to union will glue the cutter onto the part.

Then:

1. Bevel with outer miter `MITER_ARC`. Turn loop slide off so a diagonal boolean edge does not drag the bevel.
2. Shade smooth, then add Smooth by Angle, or set sharp edges from an angle on a static mesh.
3. Put Weighted Normal after that smoothing, and only on planar or regular faces. Keep sharp edges.

On Blender 5.x, Geometry Nodes inputs are written through `modifier.properties.inputs`, not through removed ID properties. Headless runs should use `--factory-startup` so a viewport add-on cannot crash the GPU module.

A bevel radius is a material cue. A 1 to 3 percent radius of local thickness reads as cut metal. A much larger radius reads as moulded plastic. Keep one language across a fixture family.

## Curved shells

Do not punch a box boolean through a curved lining and then hope Weighted Normal will hide the pinch. Keep an uncut guide body. Transfer custom loop normals from that guide onto the outer shell only, masked so the rim and bevel keep their own sharp highlight. Inspect the result with a glossy preview, not a flat clay shader. Clay hides most normal ripple.

For a thick grille on a curved counter, wrap a lattice rather than the solid. The lattice takes the Shrinkwrap; the solid keeps its thickness and openings.

## Assembly gaps

Model real separate parts when a shadow gap, a hinge or a print split needs them. Do not weld a whole fixture into one mesh just to reduce object count.

Clearance rules belong in a small JSON table for `scripts/check_hardsurface.py`:

```json
{
  "contact_tol_mm": 0.05,
  "pairs": [
    {"a": "Drawer_Front", "b": "Carcass", "min_mm": 0.3},
    {"a": "Hinge_Leaf", "b": "Door", "allow_overlap": true, "hidden_ok": true}
  ]
}
```

`min_mm` is a required gap for a moving or printed fit. `allow_overlap` marks a legal hidden insert. Zero clearance is not a fit.

Orthographic views from different sources are not automatically the same scale. Do not invent millimetre sizes from an unscaled photo. Confirm one known length first.

## Optional build123d bridge

Use CAD only when a boundary representation clearly beats a polygon boolean: 0.1 to 0.25 mm print fits, analytic fillets at mixed radii, or a repeated industrial pattern. Ask before installing anything.

Keep CAD in a separate environment. Never `pip install` into Blender's Python.

```bash
python3 -m venv work/.cad-venv
work/.cad-venv/bin/pip install build123d
work/.cad-venv/bin/python work/bracket_cad.py
```

Export `.glb` for Blender look-dev, because the importer keeps part hierarchy and smoother analytic normals. Export `.stl` or `.3mf` for a slicer. Blender 4.x and 5.x import STL with `bpy.ops.wm.stl_import`. There is no built-in STEP importer.

CAD units are often millimetres; glTF is metres. Scale once, then measure a known length in Blender. After import, keep the custom normals. Do not clear them or add Weighted Normal on the long CAD triangles.

If the owner declines the extra packages, stay on the native Boolean stack.

## Check the result

Run `scripts/check_hardsurface.py` on the saved file. Then review the fixture from several angles as described in [mesh-review.md](mesh-review.md). A manifold result can still look cheap if the bevel language, gaps and silhouette are wrong.
