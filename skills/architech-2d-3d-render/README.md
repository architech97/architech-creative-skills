# ArchiTECH 2D/3D Render

Architectural images and drawings that stay faithful to their source: photoreal and presentation renders, relighting, people at true scale, rendered plans, sections, axonometric and exploded views, boards, a stills-and-lighting approval gate, a free Blender pipeline, an optional CPU-first scripted render route, and a photo-to-blueprint concept path that never pretends guessed sizes are measured. Start with [SKILL.md](SKILL.md).

## Requirements

- An AI image tool that can edit an attached image; the prompts are tool-agnostic.
- Python 3.9+ and Pillow for `scripts/side_by_side.py`.
- Optional 3D pipeline: Blender, [uv](https://docs.astral.sh/uv/) for the MCP for Blender add-on, and xvfb on headless Linux. Optional GPU tools need an NVIDIA GPU; licences and limits are in the Blender pipeline reference.
- Optional CPU-first path tracing, for example [Prisma](https://github.com/Mdx2025/prisma-render) (Apache-2.0), when a locked GLB must be rendered or swept on a machine with no GPU. Not bundled. Blender stays the editor for mesh, sculpt and node shading.

## Example prompt

> Use the ArchiTECH 2D/3D Render skill. Here is a screenshot of my house model at revision B. Make a photoreal blue-hour version that keeps the geometry, fixtures and camera exactly as in the source, then give me a side-by-side QA check against the screenshot.

## Credits

[Blender](https://www.blender.org/) and [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) (GPL-3.0-or-later), [Poly Haven](https://polyhaven.com/) (CC0), [Prisma](https://github.com/Mdx2025/prisma-render) (Apache-2.0) as an optional CPU renderer, and the optional GPU tools listed with their licences in the pipeline reference. The photo-to-blueprint note describes a public concepting workflow and its limits; no third-party editor is bundled. The prompt templates are original.
