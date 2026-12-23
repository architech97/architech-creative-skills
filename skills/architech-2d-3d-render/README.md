# ArchiTECH 2D/3D Render

Architectural images and drawings that stay faithful to their source: photoreal and presentation renders, relighting, people at true scale, rendered plans, sections, axonometric and exploded views, boards, a stills-and-lighting approval gate, a free Blender pipeline, an optional CPU-first scripted render route, and a photo-to-blueprint concept path that never pretends guessed sizes are measured. Includes read-only mesh checks for fixture, topology and print review. Also covers greybox scenes and context massing. Start with [SKILL.md](SKILL.md).

## Requirements

- An AI image tool that can edit an attached image; the prompts are tool-agnostic.
- Python 3.9+ and Pillow for `scripts/side_by_side.py`. Python 3.9+ alone for `scripts/check_maps.py`.
- Optional 3D pipeline: Blender, [uv](https://docs.astral.sh/uv/) for the MCP for Blender add-on, and xvfb on headless Linux. The mesh audit scripts `check_quad_mesh.py`, `check_hardsurface.py` and `check_print_mesh.py` need Blender. Optional GPU tools need an NVIDIA GPU; licences and limits are in the Blender pipeline reference. Optional `build123d` CAD stays in a separate Python environment, never inside Blender.
- Optional CPU path tracer: [Prisma](https://github.com/Mdx2025/prisma-render) (Apache-2.0), not bundled.

## Example prompt

> Use the ArchiTECH 2D/3D Render skill. Here is a screenshot of my house model at revision B. Make a photoreal blue-hour version that keeps the geometry, fixtures and camera exactly as in the source, then give me a side-by-side QA check against the screenshot.

## Credits

[Blender](https://www.blender.org/) and [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) (GPL-3.0-or-later), [Poly Haven](https://polyhaven.com/) (CC0), [Prisma](https://github.com/Mdx2025/prisma-render) (Apache-2.0) as an optional CPU renderer, and the optional GPU tools listed with their licences in the pipeline reference. The photo-to-blueprint note describes a public concepting workflow and its limits; no third-party editor is bundled. The prompt templates are original. Generated-image keep clauses and draft-then-upscale notes are informed by Google GenMedia and Gemini image documentation (Apache-2.0); no SDK or MCP tool is bundled.

Mesh audits and modelling notes adapt [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel), MIT, Copyright (c) 2026 OpenVibeModel Contributors. No example artwork included.

Scene planning is informed by [blender-skills](https://github.com/arjun988/blender-skills) and [cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT). No upstream scene or media is copied.
