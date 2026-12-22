# Cinematic render planning

Use this with [camera-moves.md](camera-moves.md) and [blender-animation-pipeline.md](blender-animation-pipeline.md). The model and the camera path stay the geometry record. This note covers planning a short architectural film: a fly-through, a street approach or a fixture reveal.

These notes are original. They take planning ideas from a public code-built city film and rewrite them for architecture. No film, scene or skill file from that project is copied here.

## Order of work

1. Write the shot list: move, lens, height, seconds, what the shot must reveal.
2. Block the camera on grey boxes. Check start, middle and end against the plan.
3. Set sun and shade on those same boxes.
4. Add drawing-accurate architecture, then labelled context.
5. Render a low-sample motion draft of the whole move.
6. Open one full-size frame from the middle of the move, in tiles if needed.
7. Only then start the delivery render.

Do not add facade detail to hide a camera that still clips a mullion or misses a doorway.

## Camera from a reference clip

If the brief is to match a supplied clip of a real place or an approved film:

- Crop player chrome and bars first. Crop both sides equally if a logo sits on one edge, so the lens stays centred.
- Prefer a smooth path. A crane or a walk does not jump between unrelated positions.
- Use standing heights, such as a door or a person, as height rulers. Use lengths on the ground as plan rulers. Do not mix the two.
- Moving cars, people and steam are not camera tracks. Walls and parapets are.
- Check the overlay at the start, middle and end. A good error number with a roof that slides is still a fail.

A view the source model does not contain is built from the model or labelled speculative. Do not invent a rear elevation from a street clip.

## Motion draft

Render the whole move at blockout samples and reduced size. Watch for:

- Camera clipping through glass, rails or fixtures.
- Geometry popping as instances appear.
- Flicker in glass, thin rails and denoised shade.
- Speed or rotation above the comfort limits in camera-moves.md.

Fix the path before raising samples. A pretty still does not prove the move.

## Delivery render

Time one real frame on a quiet machine, using the second run if the first includes shader compile. Multiply by frame count, then add a margin. Promise a finish time only after that measurement.

Keep one Blender job at a time on a shared machine. Write numbered frames. Restarting should skip frames that already exist.

After the first finished frame exists, open it at full size. Confirm textures, scale against a door, and that the sun still matches the greybox. Then leave the job running.

If a later frame is much slower, check whether another process is using the machine before changing samples.

## Honesty

Context crowds, traffic and birds are illustrative unless the brief supplies counts. Do not measure a clearance from a motion-blurred frame. Hand the numbered frames and the source revision to the video editor. Do not grade each shot in isolation.

## Credits

Planning ideas, rewritten: [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT, copyright 2026 the Cinematic City Blender contributors), including greybox camera and sun, matchmove caution, motion drafts, timed frames and full-size first-frame review. Camera comfort limits remain those already in this skill.
