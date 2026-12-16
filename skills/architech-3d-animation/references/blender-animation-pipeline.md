# Blender animation pipeline

The same steps apply in other engines; settings names change.

## Scene setup

- Units: metric, scale 1.0; check one known dimension (a door at 2.1 m) before animating.
- Frame rate 24 or 25 fps for film-like motion, 30 for social video; set it before keyframing.
- Camera: sensor 36 mm, focal length from the shot list, clip end far enough for the site.
- Importing keyframes from `camera_path.py`: for each frame entry, set `camera.location`, point a Track To constraint at an empty placed at `target`, set `lens`, and insert keyframes. Keep the interpolation linear in Blender because the easing is already baked into the positions.

## Look development

- Lighting: physical sky or an HDRI for exteriors; for interiors add portal lights at windows. Keep exposure fixed across shots.
- Materials: real-world scale on textures (check tiles and bricks against people), slight roughness variation, no pure black or pure white albedo.
- People and cars only at real scale and in proportion to doors and steps.

## Render settings (Cycles)

| Pass | Samples | Resolution | Denoise | Use |
|---|---|---|---|---|
| Blockout | 16-32 | 50% | On | Timing and moves |
| Look preview | 64-128 | 75% | On | Lighting and materials, still frames |
| Final | 256-1024 (adaptive, noise threshold about 0.01) | 100% | On, check for smearing | Delivery |

- Motion blur on with a shutter of 0.5 for natural movement.
- Keep the noise seed fixed (leave "animate seed" off) so denoised frames stay stable, then check for flicker in a 2-second loop.
- Output: PNG 16-bit or OpenEXR to a folder of numbered frames (`frames/shot01_####.png`).
- Eevee is fine for blockouts and stylised work; check reflections and shadows before using it for finals.

## Encode

```bash
ffmpeg -framerate 24 -i frames/shot01_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart shot01.mp4
```

Then edit and grade the shots together; never grade each shot alone.

## Checks

- [ ] No flicker in shadows, glass or denoised areas over a 2-second loop.
- [ ] No objects popping in or out, no camera clipping through walls.
- [ ] Scale correct against people, doors and steps at every shot.
- [ ] Speeds and rotation within the comfort limits in camera-moves.md.
- [ ] Each render's settings and the source model version written down.
