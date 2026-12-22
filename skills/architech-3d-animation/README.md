# ArchiTECH 3D Animation

Camera fly-throughs, orbits, turntables and exploded or build sequences for architecture and products, with a pure-Python camera-path generator, a headless Blender turntable script, and a short-film render plan. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ (standard library only) for `scripts/camera_path.py`.
- [Blender](https://www.blender.org/) 3.6 or newer for `scripts/turntable_blender.py` (run with `blender -b file.blend -P scripts/turntable_blender.py -- --object Chair --frames 120`). The camera-path generator was tested; the Blender script was checked for syntax but not rendered in our test environment, so run a short preview first.
- Any 3D tool for the rest; the camera keyframes are plain JSON you can import with a few lines in Blender, Unreal or Three.js.

## Example prompt

```text
Use the ArchiTECH 3D Animation skill. Plan a 30-second 16:9 fly-through of the courtyard house:
an aerial orbit, a walk from the gate to the courtyard, and a slow crane up the atrium. Write the
shot list, generate the camera paths with a plan preview, and render a low-sample blockout first.
```

## Credits

Original writing and code. Blender is GPL-licensed software by the Blender Foundation; this skill only drives it through its Python API. Inspiration for agent-driven Blender work: [arjun988/blender-skills](https://github.com/arjun988/blender-skills) (MIT, copyright 2026 blender-skills contributors) and the community list [agmmnn/awesome-blender](https://github.com/agmmnn/awesome-blender). Short-film planning notes are original writing informed by [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT, copyright 2026 the Cinematic City Blender contributors). No upstream skill text, scene or film is reused.
