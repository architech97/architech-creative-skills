# Quad topology and retopology

Use this when a curved architectural surface, a sculpted fitting or a subdivided lining needs a controllable quad cage. Planar walls, slabs and boolean shop fittings do not need a full quad rewrite. Blockout masses are exempt from a strict quad rule until the form is locked.

Adapted in English from topology guidance in [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT). Face, hair and garment loops are out of scope.

## What an edge loop is for

Each loop should carry a silhouette, a plane change, or a crease that must stay sharp under subdivision. A dense even grid is not a goal. Extra loops that run across a quiet plaster wall make highlights ripple and make later edits harder.

Hold hard arrises with crease 1.0 and one level of preview subdivision while the massing is still moving. Do not bake a heavy bevel into the cage before the silhouette is agreed.

On a cylinder, drum or vault, match the base segment count to the hole you intend to cut. Cutting first and patching with random triangles leaves a dent in the highlight.

## Parity

A closed all-quad patch has an even boundary. An odd-sided hole cannot be filled with quads alone. Two closed loops bridged only by quads must differ by an even number of edges.

Even counts are necessary, not sufficient. Corner landmarks still have to meet, and the four corners of a fill have to sit where the flow can turn.

When a dense band must drop to a quieter band, reduce by two edges at a time in a flat region: three-to-one, four-to-two, or five-to-three. Do not run one extra loop cut through the whole building to densify a single reveal.

## Poles

A five-valent pole and a three-valent pole are normal at a density change. Park them on a quiet face, away from a specular ridge, a nosing, or a curved highlight. A pole of six or more pinches under Catmull-Clark and should not sit on a curved lining or a polished fixture.

Four defects to clear before delivery:

1. Kite or concave quads that shade as black spots after triangulation.
2. A floating edge made by pressing Fill on an existing face. Cut a face with Connect or Knife. Use Fill only across an opening.
3. Cancelled extrudes that leave zero-length doubles and turn a quad into an n-gon. Merge only the selected doubles, never a global merge by distance across a designed gap.
4. One loop cut that densifies the whole model.

## Retopology order

1. Place even anchor loops on openings, arrises and the curves that must survive.
2. Bridge those anchors with low-density strips.
3. Match parity and drop density in quiet regions.
4. Fill and relax the remaining patches.
5. Shrinkwrap back to the locked form, restore sharp arrises, then inspect with one subdivision level and a raking highlight.

Expect a small volume loss after shrinkwrap and subdivision. Check a known thickness rather than trusting the cage silhouette alone.

## Editing an existing file

If the mesh already has shape keys, drivers, weights or transferred normals, do not Remesh, Decimate, Boolean, or rebuild it from scratch. Those operations drop the keys. Move vertices in place, or add a preview shape key the owner can scrub.

Keep vertex order. After a local rebuild, the interface loop must keep the same count, order and world positions as the untouched neighbour.

A global Merge by Distance can weld a designed shadow gap, a lining to a finish, or two close reveals. Hide unrelated parts and merge only the selected boundary.

After a local edit, compare front, three-quarter, side and rear clay views so a repaired joint has not drifted the next bay. Then run [mesh-audit.md](mesh-audit.md).
