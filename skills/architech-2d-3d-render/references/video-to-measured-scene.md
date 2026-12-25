# Phone footage to evidence-led editable 3D

Use this route for existing rooms, shop interiors and facades when a measured drawing is unavailable. The output is a reconstruction study, not a survey, a BIM model or a fabrication release. If an authoritative survey exists, use it instead.

## Capture and solve

1. Obtain permission to capture and share the site; omit people, private screens and identifying documents. Keep original footage local unless its destination is approved. Walk a loop with translation and overlapping views, not a stationary pan. Hold exposure where possible and avoid blur. Capture floor, walls, openings, high and low viewpoints and a measured scale object. Record at least one independent check length that will NOT be used to calibrate the model.
2. Extract time-stamped frames. Mark repeated corners and surface features across views. Record camera calibration, distortion, coordinate convention, floor plane and scale anchors. A nominal door size or tile size is an assumption until measured. Flag mirrored or transparent surfaces, moving objects, hidden structure and poorly observed corners.
3. Solve cameras and surfaces using a suitable authorized reconstruction tool. Inspect reprojection errors and residual patterns, revisit inconsistent matches, and reject degenerate solutions. Low pixel residual alone does not prove metric accuracy.
4. Build editable geometry in a copy of the Blender scene. Name walls, openings, fixtures and uncertain objects; use distinct collections for verified, inferred and unseen elements. Record dimensions and references in the source ledger below. Match camera, exposure and illumination only after geometry is locked.
5. Render at the solved viewpoints and compare with the original footage. Hold back independent measured lengths and additional frames; review the worst discrepancy rather than only the best screenshot. Deliver the scene, evidence, failures, unresolved regions and matched views.

## Dimension ledger and independent check

Use the optional dependency-free `scripts/check_reconstruction.py` to check a JSON ledger containing units (`mm`, `cm`, or `m`), a positive project-specific `tolerance_mm`, and `dimensions`. Each dimension has a unique id, status (`measured`, `inferred`, `unseen`), and role (`anchor`, `holdout`, `context`). Measured entries require a source, reference length and independently extracted model length; derived entries require a source or explicit assumption and cannot be treated as test measurements. A holdout must be independent of fitting, not another label for a calibration value. The operator verifies its independence; the helper cannot.

Example: `python scripts/check_reconstruction.py examples/reconstruction-ledger.json`. It reports millimetre errors for anchors and holdouts; a failed holdout or absent holdout prevents a passing numeric gate. The measure values and tolerance are supplied by the project, not universal thresholds. A passing ledger proves only the recorded comparisons, not the solver, completeness, construction accuracy or BIM semantics. Inferred/unseen items remain visible uncertainties. Never silently force a reconstruction to the test measurements.

For an actual pilot, pick a small permitted room, measure several lengths manually, reserve independent dimensions and freeze the tolerance before fitting. Reopen the Blender model, extract the same lengths in model units, compare held-out values and compare unused source views. If there is no real footage or independent measurement, use a labeled synthetic fixture to test the ledger only; do not report that as validation of photo/video reconstruction.

## Tool choice

[Blender Anything](https://github.com/TiElixir/blender-anything) (MIT) documents an iterative marked-frame camera/surface solve and model-side comparison. Its own README reports synthetic tests and a real clip comparison against a manually refined solve, not a general survey-grade result; it explicitly warns about reflections, vegetation, and unseen detail. Use it as an optional method after checking version, requirements and consent; no upstream code is bundled. Prefer verified scan or survey inputs where accuracy matters. Do not send a photo-derived mesh to Revit as a trusted native family or use it for quantities without separate validated dimensions and semantic conversion.
