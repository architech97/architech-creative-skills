# 3D-print preparation for models and fixtures

Use this when a massing model, interior mock-up, retail fixture or architectural detail will be sliced and printed. A render mesh is not a print mesh. Sewing patterns, costume heads and figure joints are out of scope.

Adapted in English from fabrication checks in [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT). The audit script is [mesh-audit.md](mesh-audit.md).

## Lock the physical limits first

Ask for the printer type, the bed size, the material and the smallest feature that must survive. A handsome digital model that does not fit the bed, or that prints as a paper-thin fin, is not ready.

Typical starting bands, to be confirmed with the printer:

| Process | Walls and features | Notes |
| --- | --- | --- |
| FDM display model or fixture | Walls about 1.2 to 2.0 mm; loaded clips 2.0 to 2.4 mm | Overhangs near 45 degrees unless supports are planned |
| SLA or resin detail | Solid fine parts at least 1.0 to 1.5 mm; hollow walls about 1.5 to 3.6 mm | Hollow parts need at least two drain holes of 2 to 3 mm |
| Assembly fits | Never zero clearance | FDM pins and clips often need 0.20 to 0.30 mm; resin static pins often 0.05 to 0.10 mm |

Scale the scene in millimetres (`scale_length = 0.001`) and measure one known length. A 10x or 1000x unit error is a common export failure.

## Prepare the solid

1. Review the form in a 50 to 85 mm perspective view, not only in orthographic. Orthographic views hide bulk and stance.
2. Union intersecting solids and delete internal leftover faces before hollowing.
3. Cut openings on a closed solid first. Hollow last. Hollowing first and then boolean-cutting often self-intersects.
4. Give thin fins, rail ends and signage returns a printable thickness. A zero-thickness plane will not slice.
5. Split large pieces on hidden joints, with asymmetric keys so a part cannot be glued on backwards. Leave a small glue or air groove in the socket.
6. Flatten the contact face to Z = 0 and keep the centre of mass over the base.
7. Export only the selected print objects. Hidden cutters must not enter the STL or 3MF.

Animation-style quad loops are not required. The slicer needs a watertight manifold solid in millimetres.

## Audit before slicing

Save the file in Object Mode, then run:

```bash
blender -b --factory-startup --disable-autoexec model.blend --python-exit-code 1 --python scripts/check_print_mesh.py -- --min-wall-mm 1.5 --overhang-angle 45 --bed-band-mm 0.5 --out work/print_audit.json
```

The script checks millimetre scale, watertight shells, nested hollow cavities, sampled wall thickness, overhang area and bed contact. A degraded result is not a pass. After the script, look at the printed orientation, support scars and the fit of any split.

A print file is a fabrication draft. It is not a structural certificate, a shop drawing, or permission to manufacture.
