# Time-coded prompts

Video models follow a sequence of short, timed instructions better than a paragraph of style words. Write the shot as beats with time ranges, then add the frame, the locks and what to avoid.

## Shape of a prompt

1. **Frame.** Aspect ratio, length, lens feel and camera height: "9:16, 8 s, 28 mm look, camera at eye height (1.6 m)".
2. **Subject and place**, in one plain sentence, matching the start frame.
3. **Beats**, each with a time range, the camera move, the action and, if the model makes sound, the sound.
4. **Light and look**: time of day, light direction, colour temperature, film or digital character.
5. **Locks**: what must stay exactly as in the reference.
6. **Avoid**: the failures to steer away from.

## Beat rules

- 2-4 beats in 5-10 seconds. A beat shorter than about 1.5 s rarely registers.
- One camera move per beat. Name it: push in, pull back, lateral track, orbit left, crane up, tilt up, static hold, handheld drift.
- Speeds in plain words ("slow, steady", "brisk") and the end state ("ends framed on the door").
- Actions that cause visible change: a light switches on, a curtain moves, a person walks through the door at true scale.
- Sound only for what is in frame: footsteps on gravel, a door latch, rain on glass. Narration is added in the edit, not in the prompt.

## Architecture locks

Add a line like this to every prompt that shows a design:

> Keep the building exactly as in the reference: same massing, floor levels, openings, mullions, materials and landscaping. Do not add floors, windows, balconies or signage. Camera moves around the building; the building does not move or change.

And for people: "same face, hair, clothing and proportions as the reference in every frame; adult about 1.7 m tall, matching the door height".

## Avoid list (pick what applies)

Warped or melting lines, flickering windows, extra floors, changing materials, sliding or floating people, wrong human scale, plastic skin, oversaturated colour, lens flares, heavy background blur, text or logos appearing, sudden cuts inside the shot.

## Example spec

```json
{
  "duration": 8, "aspect": "9:16",
  "frame": "28 mm look, camera at 1.6 m, deep focus",
  "subject": "A single-storey courtyard house in pale lime plaster at dusk, seen from the gravel forecourt.",
  "beats": [
    {"from": 0, "to": 4, "camera": "slow push in toward the entrance", "action": "warm interior light glows behind the screens", "sound": "light wind, gravel underfoot"},
    {"from": 4, "to": 8, "camera": "push continues, ends framed on the door", "action": "the porch light switches on", "sound": "a soft click"}
  ],
  "light": "blue hour, warm 2700 K interior against a cool sky",
  "locks": ["massing, roof line and openings", "plaster and timber screens", "forecourt layout"],
  "avoid": ["warped lines", "flickering windows", "extra floors", "people"]
}
```

`python3 scripts/beat_prompt.py spec.json` checks finite timing, required text, locks and beat boundaries; optionally supply a separate light cue per beat. It prints the prompt only for valid input; `--json` prints it with the checks as data.

## Optional Google cloud-media route

[Google Cloud GenMedia MCP](https://github.com/GoogleCloudPlatform/genmedia-creative-studio/tree/main/experiments/mcp-genmedia) offers separate generation and composition services. Before an approved job, inspect the live model catalog, input modality, duration, resolution, aspect, audio and destination. Some older examples list retired models. Verify the exact account's permitted cost and quota; Cloud API usage is not included merely because a browser subscription provides credits. Submit a single shot from the approved source and carry the identity or geometry locks above. A timeout or returned resource link does not establish success or failure: reconcile the job and inspect the real stored file before requesting any retry. Verify the clip against locked landmarks, camera continuity, duration, audio and provider provenance before the editor uses it. Without authorised API access, use an existing approved tool or render from the source model instead.
