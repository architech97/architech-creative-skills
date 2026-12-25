---
name: architech-2d-3d-render
description: ArchiTECH 2D/3D Render. Produce or review architectural images and drawings that stay faithful to the source design. Covers model screenshots, clay renders, sketches, elevations, CAD plans and photos turned into photoreal or presentation renders; photo-to-blueprint studies and measured phone-video scene reconstruction with labelled uncertainty; relighting and day/dusk twins; materials, furniture, weather, context, people at true scale and construction stages; rendered and zoning plans, sections, axonometric and exploded views, moodboards and boards; a free Blender pipeline with MCP and CC0 assets; Revit to Blender interchange; optional CPU-first scripted stills, mesh audits and hard-surface fixtures; and source-versus-render QA with a comparison script. Use it for any architecture image prompt, archviz still or walkthrough, CAD or BIM drawing output, or when an AI render drifts from the design, looks fake or gets human scale wrong.
---

# ArchiTECH 2D/3D Render

The source design is fixed; AI adds only realism, light, materials and atmosphere. A polished image is not evidence of an accurate building. Shared rules on consent, labelling, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## 1. Choose the output mode

- **Source-derived drawing:** measurable plans, sections, elevations or sheets from verified CAD/BIM at a named revision.
- **Model-faithful visualization:** a still or walkthrough of an approved model. Presentation changes; geometry, openings, fixtures and camera cannot. **Only surfaces, light and air change.**
- **Concept:** exploration from incomplete references or a brief, labelled concept and never substituted for a verified deliverable.

AI images and unvalidated photo-derived meshes are visualisation only: never treat their apparent dimensions as real-world measurements or take quantities from them. A reconstruction study may compare model-space lengths with independently measured site dimensions; this is a validation exercise, not measurement from an image. If a render and the drawings disagree, the drawings win; fix the render and report the discrepancy. A view no source shows (a rear side, a roof, an aerial) is built from the model in 3D or labelled speculative.

## 2. Choose the route

| You have | You want | Route |
|---|---|---|
| A model view, BIM screenshot or clay render | A photoreal still | Source-locked image edit |
| A sketch, line drawing or elevation | A rendered view that keeps the drawn lines | Edit with a strict line lock |
| A CAD plan or section | A rendered, minimalist or zoning drawing | 2D templates over the CAD underlay |
| An approved render | Light, materials, furniture, weather, people, construction stage | One-variable edit of that render |
| A model export, or nothing yet | Exact cameras, axonos, sections, exploded views, walkthroughs | [Blender pipeline](references/blender-3d-pipeline.md) and [architectural scenes](references/architectural-blender-scenes.md) |
| A locked GLB and a CPU-only machine | Scripted stills, finish sweeps, four-view review | [CPU-first scripted rendering](references/cpu-scripted-render.md) |
| A Blender mesh for render, interchange or print | Manifold, normals, n-gons, maps, print walls | [Mesh audit](references/mesh-audit.md) |
| A fixture, stair, mullion or shop fitting | Booleans, bevels, assembly gaps, optional CAD | [Hard-surface and CAD](references/hardsurface-and-cad.md) |
| Photos of a real space or object | A rough mesh for context | Optional GPU tools in the Blender pipeline, visualisation only |
| A dimensioned floor plan or rough plan image | An editable model and matched visualisation | [Plan to editable model](references/plan-to-editable-model.md); unresolved dimensions stay concept-only |
| Phone footage of an existing space | Editable reconstruction with measurement provenance | [Video to measured scene](references/video-to-measured-scene.md); study only until separately validated |
| One interior photograph | A layered plan-like study, a redesigned still, an SVG top view | [Photo to blueprint concept](references/photo-to-blueprint-concept.md); never a working drawing |

## 3. Lock the source

Work on a copy. Record file, view, revision, units, origin, orientation, level, phase, linked models, tolerances, pixel size and what may change. Resolve conflicts with the controlling authority; don't average or infer missing dimensions. Clean the input before prompting: crop toolbars and gizmos, remove dimension text, export at the delivery aspect ratio. Note what the source does not show. Approve intentional changes separately as named variants.

## 4. Make drawings people can verify

Set view scale, orientation, crop, cut plane or depth, linked visibility and phase. Distinguish cut, projected and overhead elements. Verify dimensions, tags, level markers and cross-references. Prefer vector or native outputs; reopen the sheet, measure a known plotted length at 100% print scale, and check legibility at final size.

## 5. Edit and iterate

1. Build the prompt from the blocks in [prompt-framework.md](references/prompt-framework.md), starting from the closest template in [prompt-library.md](references/prompt-library.md). Fill every placeholder with project facts; mark unknowns as proposed.
2. The original source is always image 1. References come after it, each with one named role. Never use an earlier AI edit as the base: it carries its drift forward.
3. Change one variable per iteration, keeping camera and materials fixed while testing light, and light fixed while testing materials. Before animation or a long sequence, approve stills and three labelled lighting options as in [stills-lighting-gate.md](references/stills-lighting-gate.md).
4. Fix locally with a masked or "change only X" edit on the approved image instead of regenerating the frame.
5. Post-process lightly: exposure, white balance, verticals, a low-creativity upscale, fine grain last. Recheck the facade after upscaling.
6. Compare against the source with `scripts/side_by_side.py` and run [qa-checklist.md](references/qa-checklist.md). Log the prompt, references, tool, settings, seed and the change that helped.

## 6. Audit the mesh, then review the views

When the deliverable depends on the Blender mesh, save a copy in Object Mode and run the matching check in [mesh-audit.md](references/mesh-audit.md). Keep that technical result apart from the visual review in [mesh-review.md](references/mesh-review.md). Curved linings and fittings that need a quad cage follow [quad-topology.md](references/quad-topology.md). A physical print follows [print-prep.md](references/print-prep.md). Edit the open file with undoable, localized changes as described in the Blender pipeline. A technical pass is not a claim that the building looks right.

## 7. Verify model exchange before rendering

Document units, axes, handedness, origin and linked transforms. When reading raw Revit API lengths, account for internal feet without double-converting exports that already converted units. Test an asymmetric subset in the destination: one known length, one vertical height, an off-origin landmark and the handedness. Check linked offsets, normals, materials and missing dependencies. If BIM properties matter, verify them in the receiver; a mesh does not prove a semantic round trip. Fix unexplained mismatch at the export/import boundary, not by eyeballing offsets.

## 8. Motion and export

For a walkthrough, document path, eye height, speed, frame rate and duration, and preview the whole route at low resolution before committing. Inspect clearances, clipping, roll, exposure and continuity at thresholds, turns and cuts. Verify the reopened final files; missing validation means preview, not verified final. Moving shots and AI clips go on to the `architech-video-editor` skill. Four-angle comparison against a reference, with the three largest percentage differences, is in [stills-lighting-gate.md](references/stills-lighting-gate.md).

## Scripts

| Script | Does |
|---|---|
| `side_by_side.py` | Labelled source and result side by side, a 50% blend overlay, and source edges over the result, overlays only for equal aspect ratios; same crop and camera still need verification (Python 3.9+, Pillow) |
| `blender_mcp_headless.sh` | Starts Blender's UI on a virtual display so the MCP add-on can listen on localhost on a headless Linux machine (needs Blender, xvfb and the add-on installed) |
| `blender_mcp_client.py` | Minimal localhost client for smoke-testing the MCP add-on |
| `check_quad_mesh.py` | Read-only Blender audit of cage and evaluated mesh: non-manifold edges, boundaries, winding, n-gons, self-intersection |
| `check_hardsurface.py` | Read-only hard-surface and assembly audit: scale, buried faces, curved n-gons, optional clearance rules |
| `check_print_mesh.py` | Read-only print audit: millimetre scale, watertight shells, wall thickness, overhangs |
| `check_reconstruction.py` | Validate a supplied dimension ledger against explicit independent check lengths; no camera solve or survey certification |
| `check_maps.py` | Pure-Python PNG, tangent-normal and Nyquist check for exported maps |

## Optional workflow

For an AI-enhanced still, use [generated-image discipline](references/generated-image-discipline.md) for targeted edits, source locks and finishing.
