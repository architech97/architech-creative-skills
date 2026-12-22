# ArchiTECH 2D/3D Render

Architectural images and drawings that stay faithful to their source: photoreal and presentation renders, relighting, people at true scale, rendered plans, sections, axonometric and exploded views, boards, a free Blender pipeline, and read-only mesh audits for render, fixture and print work. Start with [SKILL.md](SKILL.md).

## Requirements

- An AI image tool that can edit an attached image; the prompts are tool-agnostic.
- Python 3.9+ and Pillow for `scripts/side_by_side.py`. Python 3.9+ alone for `scripts/check_maps.py`.
- Optional 3D pipeline: Blender, [uv](https://docs.astral.sh/uv/) for the MCP for Blender add-on, and xvfb on headless Linux. The mesh audit scripts `check_quad_mesh.py`, `check_hardsurface.py` and `check_print_mesh.py` need Blender. Optional GPU tools need an NVIDIA GPU; licences and limits are in the Blender pipeline reference. Optional `build123d` CAD stays in a separate Python environment, never inside Blender.

## Example prompt

> Use the ArchiTECH 2D/3D Render skill. Here is a screenshot of my house model at revision B. Make a photoreal blue-hour version that keeps the geometry, fixtures and camera exactly as in the source, then give me a side-by-side QA check against the screenshot.

## Credits

[Blender](https://www.blender.org/) and [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) (GPL-3.0-or-later), [Poly Haven](https://polyhaven.com/) (CC0), and the optional GPU tools listed with their licences in the pipeline reference. Mesh audit scripts and the hard-surface, topology, live-edit, dual-review and print notes are adapted from [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) under the MIT licence, Copyright (c) 2026 OpenVibeModel Contributors. Example images and Snow diary material from that project are not included. The prompt templates are original.
