# Free 3D pipeline: Blender + Blender MCP + Poly Haven (and optional GPU tools)

Use 3D when you need **control**: exact cameras, new viewpoints that the source never showed, sections, axonometrics, exploded views, consistent lighting across a set, or a clean locked source image for an AI pass. Photo-derived 3D is visualisation only (SKILL.md, section 1). For locked-camera CPU stills and finish sweeps with no GPU, see [cpu-scripted-render.md](cpu-scripted-render.md); stay in Blender to edit meshes, sculpt or build node materials.

## Toolchain overview

| Tool | What it does | Licence | Hardware |
|---|---|---|---|
| [Blender](https://www.blender.org/) | Free 3D modelling, layout, lighting and rendering (Eevee realtime, Cycles path tracing) | GPL-3.0-or-later | Any modern desktop; GPU speeds Cycles but CPU works |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) (Blender MCP) | Lets an AI assistant drive Blender through the Model Context Protocol: inspect the scene, run Python, fetch assets, take viewport screenshots, render | GPL-3.0-or-later (repository also carries an MIT licence file) | Same as Blender |
| [Poly Haven](https://polyhaven.com/) | HDRIs, PBR textures and models | CC0 (public domain) | Download only |
| [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) (optional) | Image to 3D mesh, optional texture | Tencent Hunyuan community licence with territory and commercial-use limits; read it before use | NVIDIA GPU: about 6 GB VRAM for shape, about 16 GB with texture |
| [MapAnything](https://github.com/facebookresearch/map-anything) (optional) | Photos to 3D reconstruction | Code Apache-2.0; model weights vary by variant, so use the Apache-licensed model variant | NVIDIA CUDA GPU |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) (optional) | Automatic rigging of meshes (for animated figures or objects) | MIT; some checkpoints may be partial or separately hosted | NVIDIA GPU |

Check current licence texts and requirements in each repository before installing; they change over time.

## 1. Install Blender MCP

```bash
# needs uv (https://docs.astral.sh/uv/)
uvx mcp-for-blender setup
```

- `setup` configures supported MCP clients and installs and enables the Blender add-on. Preview changes first with `uvx mcp-for-blender setup --dry-run`.
- `uvx mcp-for-blender install-addon` only copies the add-on; `uvx mcp-for-blender addon-paths` lists where Blender keeps user add-ons.
- If automatic setup is not possible, install the bundled `addon.py` in Blender via *Edit > Preferences > Add-ons > Install from Disk*, enable it, and add the MCP server command `uvx mcp-for-blender` to your MCP client config (see the repository README).
- In Blender's 3D viewport sidebar (N key), open the MCP panel, enable **Poly Haven** if you want asset search, and start the server if it did not auto-start. Default port: 127.0.0.1:9876.

### Headless Linux

The add-on's socket server refuses to start in Blender background mode (`blender -b`), because commands are executed on Blender's UI loop. On a machine without a display, run Blender's normal UI on a virtual X display:

```bash
scripts/blender_mcp_headless.sh start            # uses xvfb-run
scripts/blender_mcp_headless.sh status
scripts/blender_mcp_headless.sh stop
```

Set `BLENDER=/path/to/blender` if Blender is not on `PATH`.

### Smoke test without an MCP client

```bash
python3 scripts/blender_mcp_client.py get_scene_info
python3 scripts/blender_mcp_client.py execute_code '{"code": "import bpy; print(bpy.app.version_string)"}'
```

A working setup returns scene information. Then check a viewport screenshot and a small test render before trusting the pipeline.

For greybox order, collections, context massing and long-render checks, use [architectural-blender-scenes.md](architectural-blender-scenes.md).

## 2. Scene setup for architectural work

1. **Inspect and report first:** Blender version, unit scale, real-world size yes or no, object and triangle counts, materials and parts with none, which parts are modelled and which are missing, and the memory a test render needs.
2. **Units and scale.** Metric, unit scale 1.0. Import the export (OBJ, FBX, glTF/GLB, USD) and verify a known dimension, such as a door height, against the drawings. Fix a wrong import scale in Blender, never by eye. Keep the model's origin and north consistent with the authoritative model.
3. **Clean-up.** Remove stray geometry, fix flipped normals, separate materials by surface type, name objects clearly. Save render work as a copy (`<model>_render.blend`) and leave the original untouched. Before a delivery still, run the technical mesh audit in [mesh-audit.md](mesh-audit.md).
4. **Camera.** Sensor width 36 mm; 24-35 mm exteriors, 16-24 mm interiors, 50-85 mm details. Keep the camera level (X rotation 90°) and frame tall buildings with **Shift Y**, as a tilt-shift lens does. Depth of field off, or f/8 and above, for buildings. Name cameras `view_<id>` (lower case, underscores) so a web viewer can reuse them.
5. **Light.** One sun: a Poly Haven HDRI with a Sun matched to it, or Sun plus Sky Texture, same direction across a set. Elevation 15-25° for golden hour; sun angle about 0.5° for crisp but natural shadow edges. Haze: a large thin Principled Volume (density about 0.001-0.005); indoors, a separate volume box for light shafts (test small; volumes are slow). Coloured glass: coloured transmission, plus a little emission if noisy.
6. **Materials.** Poly Haven PBR textures at real-world scale. Roughness varied by noise (about 0.55-0.9 for stone); a dirt mask from Ambient Occlusion or Pointiness darkening recesses; faint streaks under sills; slight bump for block texture; a Bevel node (5-15 mm) so edges catch light.
7. **Colour.** View transform AgX (base, or Medium High Contrast at most); exposure set by hand so the sky doesn't clip; light grade and fine grain in the compositor, no glare bloom.
8. **Render.** Eevee for previews, Cycles on the GPU with denoising for finals, at the delivery aspect ratio. Out of memory: instance repeated elements, Simplify with a texture limit of 2048 or 4096, and decimate only distant background, never the building. Keep depth and normal passes for any later AI finishing.

### Walkthrough camera

Eye height 1.6 m inside at about 1 m per second, Bezier-eased in and out of every stop; outside it may rise like a drone, still slowly. Motion blur at shutter 0.5 and at most a very small noise modifier, never handheld shake. Export the path as JSON (frame, position, rotation or look-at, in metres) so a website can replay it.

### Asset library for an interactive viewer

- Each key part in its own collection, parented to an Empty `part_<Name>` (letters, digits, underscores; spaces and dots break web viewers). Regroup and rename only.
- Detail callouts: an Empty `hs_<id>` per detail, plus `assets.json` with id, display name, one or two factual sentences and its `part_`.
- Per asset: a 4:5 hero still, a clay still of the same view, an 8-second looping turntable on neutral grey, and a 1:1 close-up per callout.
- Web export: `.glb`, real-world scale, modifiers applied, Y-up, cameras off. Procedural materials don't survive glTF, so bake base colour, roughness and normal (2048 px large assets, 1024 px small). Aim under about 8 MB per file; if far over, report size and triangles instead of decimating.

## 3. Useful outputs from Blender

- **Locked source views** for AI photoreal passes: clean, well-lit, correct camera.
- **New camera angles** that AI would otherwise invent: build them in 3D from the model, then optionally run an AI realism pass.
- **Axonometrics:** orthographic camera, rotated to an isometric or custom angle.
- **Exploded views:** move layers along one axis with keyframes or offsets; render in orthographic view.
- **Sections:** use a boolean cut with a large box, or the camera clip start, to cut the model; keep cut faces a solid colour.
- **Line views:** Freestyle or Line Art for sketch-like or diagram outputs.
- **Clay renders:** single grey material for massing checks and as AI input.
- **Four-angle comparison:** render the reference camera and a 0/90/180 turnaround, list the three largest percentage differences, and stop after three rounds ([stills-lighting-gate.md](stills-lighting-gate.md)).

## 4. Combining 3D and AI

1. Build or import the model in Blender and set the camera.
2. Render a clean base view (clay, material preview or full render).
3. Use that render as the locked source for an AI realism pass ([prompt-framework.md](prompt-framework.md)).
4. QA the AI result against the Blender render and the drawings.
5. If a client needs exact geometry, deliver the Blender render or a composite, not an unchecked AI reinterpretation.

## 5. Optional GPU tools (visualisation only)

- **Hunyuan3D-2:** turns a single image (for example a furniture photo or a product shot) into a mesh that can be placed in a Blender scene as a prop. Meshes are approximate; do not treat them as dimensioned objects. Check the licence for your territory and commercial use. A hosted demo may exist for users without a GPU.
- **MapAnything:** reconstructs a scene from photos, with metric scale estimates. Use the Apache-licensed model variant. Reconstructions are noisy and incomplete; use them for context and visualisation, never for survey dimensions.
- **UniRig:** auto-rigs meshes so figures or objects can be posed. Useful for placing posed people in scenes. Some checkpoints may be partial; check the model card.


## 6. Work on the open foreground file

The `.blend` currently open in the Blender window is the working file. Do not fork a pile of `model_02.blend` copies for ordinary edits unless the owner asks for a snapshot.

- Confirm `bpy.data.filepath` is the intended file before changing anything.
- `bpy.data.is_dirty` only means the live session is newer than disk. Re-read the live scene and continue from that state. It is not a reason to abandon the file.
- MCP and timer callbacks do not create undo steps. After each finished semantic edit, call `bpy.ops.ed.undo_push(message="...")` once, after the change, so the owner can undo that step. Do not push undo before the edit.
- If the session is in Sculpt Mode, return to Object Mode before editing mesh data, then push undo. After an undo, Python references to Blender data are stale; look them up again.
- Compute first, then write. A script that fails halfway should not leave a partial, un-undoable mesh.
- Before a report, a background audit or a background render, return to Object Mode, push undo, and save in place. Saving in place keeps the undo stack.
- Background `blender -b --factory-startup --disable-autoexec` is for read-only audits, offline renders of the saved file, or inspecting a different reference file. It is not a silent second editor of the live scene.
- Never call `read_factory_settings` or `read_homefile` from a live MCP callback. That can drop the add-on connection.

### Localized edits

Name the protected regions before editing: locked structure, approved openings, neighbouring rooms, or a fixture that must not move. Change only the named region. After the edit, check the protected regions in the same camera and light as before. If a proportional edit moved a locked vertex, restore it.

Keep vertex order when the mesh already carries shape keys, drivers or custom normals. Do not rebuild that mesh from scratch. See [quad-topology.md](quad-topology.md).

Review the result with [mesh-review.md](mesh-review.md): technical checks in one column, multi-angle visual notes in another.

## 7. Modelling, topology and print

- Hard-surface fixtures, booleans and the optional CAD bridge: [hardsurface-and-cad.md](hardsurface-and-cad.md).
- Quad cages and retopology for curved linings and fittings: [quad-topology.md](quad-topology.md).
- Print solids for physical models and fixtures: [print-prep.md](print-prep.md).

## 8. Safety and housekeeping

- The MCP add-on can execute Python inside Blender. Only connect clients you trust, keep the server bound to localhost, and save the file before running generated code.
- Review any third-party asset licence before using it in commercial deliverables; Poly Haven assets are CC0.
