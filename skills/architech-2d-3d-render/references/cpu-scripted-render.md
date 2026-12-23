# CPU-first scripted rendering

Use a headless CPU path tracer when the job is a locked camera, a material or finish sweep, or a batch of stills on a machine with no GPU. [Prisma](https://github.com/Mdx2025/prisma-render) is one optional Apache-2.0 engine of this kind: experimental C++20, JSON scenes, CPU Photoreal mode, GLB import and export. Default branch is `dev`. It is not bundled with this pack, is not required, and was not built or rendered in this pack's test environment.

Keep Blender for manual mesh editing, sculpting, node-based shading, and any scene that needs a person to push vertices. Keep Three.js for an interactive viewer. A CPU tracer makes pictures of an approved model.

## When this route fits

| Need | Prefer |
|---|---|
| Scripted stills of one approved GLB, camera and lights locked | CPU path tracer |
| A dozen finishes of the same object, JSON-diffable | CPU path tracer |
| Agent review of four check views before a final | CPU path tracer |
| Sculpt, retopo, manual cleanup, complex node materials | Blender |
| Walkthrough animation with a modelled camera path | Blender, then the 3D Animation skill |
| Browser orbit, floor picker, inquiry | Three.js viewer |

Ask before installing a compiler toolchain. Do not upload a client model to a hosted renderer.

## Direct GLB on the CPU

Export glTF 2.0 from Blender with cameras and punctual lights if the file should carry them. Leave compression off: Prisma currently skips Draco, meshopt, WebP, KTX2 and animation, and writes a note. Render the GLB as-is for a first look (`./prisma render room.glb`), then add sun, sky or haze in a sidecar light file.

Keep the source GLB, the light file and the camera together. A GLB export from a parametric scene usually carries geometry and basic PBR. Photographic lighting stays in the light file.

## Finish sweeps

Lock camera, lights, resolution and samples. Change one material field, for example with `./prisma set` on a JSON scene. Write a new output name every time. Diff the JSON, then compare the pictures. The drawings still win if a finish change appears to move an opening.

## Four-view agent loop

1. **Create.** `./prisma create` (or a hand-written JSON scene) blocks the silhouette from named parts and real sizes. Separate known dimensions from estimates.
2. **Review.** `./prisma review` and `python3 studio/views.py` write hero, front, side and top. For a building, use the four elevations the brief names. Check floating parts, floor contact, openings and proportion as numbers.
3. **Challenge.** `./prisma challenge` repeats the same views after a change, with a written report of what moved. A clean exit code is not visual approval.
4. Stop when the owner accepts the stills, or after three rounds with the remaining differences listed.

Open every check view at full size. Compare against the approved model or drawing, not against the previous AI image.

## Honesty

Label the output as a visualisation. Measure from the approved model or drawing. If the tracer drops animation, compression or a texture format, say so and continue in Blender. Record the engine, version, samples and camera with the delivery. Building the engine needs a C++20 compiler and Python 3.9+; ask before installing either.
