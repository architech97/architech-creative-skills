# ArchiTECH 3D Animation

Camera fly-throughs, orbits, turntables and exploded or build sequences for architecture and products, with a pure-Python camera-path generator, a headless Blender turntable script, numeric motion specs, an optional interactive viewer pattern and a web-showcase playbook. Includes undoable Blender edits and multi-angle review. Includes short-film planning. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ (standard library only) for `scripts/camera_path.py`.
- [Blender](https://www.blender.org/) 3.6 or newer for `scripts/turntable_blender.py` (run with `blender -b file.blend -P scripts/turntable_blender.py -- --object Chair --frames 120`). The camera-path generator was tested; the Blender script was checked for syntax but not rendered in our test environment, so run a short preview first.
- Any 3D tool for the rest; the camera keyframes are plain JSON you can import with a few lines in Blender, Unreal or Three.js.
- Optional: Three.js and GSAP only if the project already uses them for an interactive viewer. Capture needs a local Chromium-family browser and ffmpeg; a GPU is not required.

## Example prompt

```text
Use the ArchiTECH 3D Animation skill. Plan a 30-second 16:9 fly-through of the courtyard house:
an aerial orbit, a walk from the gate to the courtyard, and a slow crane up the atrium. Write the
shot list, generate the camera paths with a plan preview, and render a low-sample blockout first.
```

## Credits

Original writing and code. Blender is GPL-licensed software by the Blender Foundation; this skill only drives it through its Python API. Inspiration for agent-driven Blender work: [arjun988/blender-skills](https://github.com/arjun988/blender-skills) and the community list [agmmnn/awesome-blender](https://github.com/agmmnn/awesome-blender). The twelve Three.js look passes in the viewer reference were informed by [this public lighting checklist](https://gist.github.com/vk8242428/d8465ebaa9b65f905c9fd278484e10d2); the architectural inspection rules are original. The web-showcase playbook is original architectural guidance informed by public making-of notes that publish ordered prompts, pseudocode and screenshots while production source stays private, including [this architectural showcase playbook](https://github.com/alagappan567/resort-3d-website-showcase) and [this walkable booking making-of](https://github.com/alagappan567/3d-table-booking). Those notes have no licence file, so nothing from them is reused. A further public build-story that publishes prompts and screenshots without source informed the same public-playbook pattern.

Live-file editing and technical/visual review notes are adapted from [Somiona/OpenVibeModel](https://github.com/Somiona/OpenVibeModel) (MIT).

Shot planning is informed by [cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT) without reusing upstream media.
