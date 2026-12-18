# Generation prompts: avatar, B-roll and architecture clips

Works with any text-to-video, image-to-video or avatar generator. Attach the same approved reference image of the presenter to every avatar shot. Use the shortest supported duration that covers the approved shot and its edit handles. Verify the quote before generating; fix small audio slips in the edit instead of spending on an unnecessary rerun.

## Before generating: continuity sheet
List every avatar shot and fill this in. Mark which shots belong to the same continuous scene.

| Shot | Line spoken | Environment | Outfit | Accessories | Camera | Scale check done? |
|---|---|---|---|---|---|---|
| A1 hook | ... | home studio, white brick, big window | navy henley, light-grey trousers | none | slow push-in | yes/no |
| A2 ... | ... | observation deck over a site | mustard knit polo, navy chinos | watch | locked-off | yes/no |

Rules:
- **Preserve continuity within scenes.** Keep setting, wardrobe and held objects consistent unless the story shows why they change. Distinct chapters may use distinct settings.
- **Smart-casual, matched to the setting:** tee or henley on the street; plain shirt with rolled sleeves in the office; linen shirt or polo on a terrace or outdoors. No blazers unless the brand asks.
- **Hair neatly groomed**, as in the reference image.
- Premium, natural, believable backgrounds: street, bridge, home, terrace, office, living room, studio, cultural or architectural spaces.
- Natural movement: walking, sitting down, turning, small gestures; relaxed and lifelike, never robotic.
- Keep the same face, skin tone and features in every shot; reinterpret only lighting, pose, expression, clothing and background.

## Start-frame scale check (before animating)
Before turning a start image into video, check the presenter against doors, steps, furniture, props, other people and the horizon, using the human-scale table in the house rules (section 6), and check that camera height, lens and eye level match the background. Do not animate a bad frame.

## Avatar shot template
```text
[PRESENTER], [short fixed description of face, hair and grooming, as in the reference], wearing [OUTFIT matched to setting] [+ ACCESSORY], [stands/walks/sits] in [ENVIRONMENT: premium, natural, specific details].

[0-0.5s] [small natural action: looks up, turns to camera, sets down a cup].
[0.5-Xs] [He/She] says, [tone: confident / warm / curious], in [accent/language] at a normal conversational pace: "[EXACT LINE]". On "[key word]" [gesture tied to the word].
[X-end] [natural closing expression], holds eye contact.

Camera: [slow push-in from medium to medium close-up / locked-off / gentle lateral slide], at [eye/chest] height, [lens feel].
Scale: realistic human proportions; the presenter is correctly sized against [door / steps / table / railing] in the background; feet or seat contact visible and grounded.
Background sharp and in focus, deep depth of field, no background blur, no bokeh.
[Lighting: one clear natural source], realistic skin texture with visible pores, natural colour grading.
Accurate lip sync to the line. Natural relaxed movement, no robotic motion.
Vertical 9:16, [approved shot duration] seconds.
No on-screen text, captions, logos or watermarks. No background music. No other people in frame.
```
Add pronunciation notes in the prompt when needed, e.g. "saying 'BIM' as one word, rhyming with 'him'".

## Realism block (paste under every shot, unchanged)
Describe how the shot was captured, and name the failures to avoid. Its structure follows the widely shared advice on making AI video look real (credited in [reference-libraries.md](reference-libraries.md)); the wording is our own.
```text
Photorealistic live-action footage. [One camera reference, e.g. "shot on a full-frame cinema camera, 35mm lens" or "shot on a phone camera, natural colour"].
Natural 24/30 fps motion blur. True-to-life skin: visible pores, fine texture, natural imperfections, no beauty filter.
Motivated natural light from a clear source, soft shadows, catchlights in the eyes.
Authentic human movement with natural acceleration and deceleration, micro-expressions, natural blinking.
Same face and consistent features in every shot, matching the reference image.
Natural colour grading, realistic tones, fine film grain.
Avoid: plastic or waxy skin, airbrushed skin, stiff or robotic movement, face morphing, identity drift, distorted hands, extra fingers, flat lighting, oversaturation, HDR look, warping, flickering, text, watermark.
```

## B-roll template
```text
[SUBJECT / PLACE], [action or change over time]. Camera: [slow dolly / crane / slider / orbit], [speed].
Scale cues: [people, doors, cars or furniture] at realistic size for reference.
Sharp throughout, deep focus, natural light from [source], natural colour.
Vertical 9:16 (or 16:9 if it will be cropped), [approved shot duration] seconds.
No text, logos or watermarks. No sudden blur, no warped geometry, no morphing objects.
```
Architecture B-roll ideas: drawing lines on a plan becoming a model, a site at golden hour, a studio desk with drawings and a laptop, a facade detail in raking light, a slow walk through a finished interior. For a specific building, use the architecture clips below instead.

## Start-frame image prompt (for image-to-video)
```text
Vertical 9:16 photo. [PRESENTER from reference], [groomed hair], wearing [OUTFIT], [pose] in [ENVIRONMENT].
Full or three-quarter body so scale is readable. Correct human scale relative to [door ~2.1 m / steps / furniture] nearby.
Eye-level camera at about 1.6 m, natural perspective, [35–50 mm] lens feel. Background sharp.
Natural expression, [calm smile / attentive look]. No text, no watermark.
```

## Architecture clips from your own renders

Video models can add what is slow to render (drifting clouds, birds, people, rain, shifting light) but can also redraw the building while they do. Use them as a finishing layer on your renders, never as the renderer.

1. Render the stills, and the first and last frame of each shot, from the model. Keep depth and normal passes.
2. Image-to-video with your render as the start frame; where the tool takes an end frame too, give it, so the camera path is pinned at both ends.
3. Prompt: one shot line, then the architecture style block below, unchanged on every clip.
4. Clips of 5-8 seconds with small moves; the further the camera travels from your frame, the more the model invents.
5. Cut from a mix: renderer shots for the big camera moves, AI clips only where they add life. Safest of all: render the whole move yourself and add atmosphere only to a locked-off shot, where the model has little reason to redraw the building.

Shot line: `[Move] [toward / past / around] the [part of the building] at [time of day], [what the light does], [one sign of life].` For example: "Slow gimbal tilt up from the floor into the vault, coloured light from the windows spilling over the stone." Describe only what the model contains; anything unmodelled in the line gets invented. Match the light to the building's real orientation.

```text
[MASTER STYLE: ARCHITECTURE, APPLY TO ALL SHOTS]
FORMAT & CAPTURE: Photorealistic architectural footage, indistinguishable from real drone and gimbal footage. Full-frame cinema camera, 24mm and 35mm primes, f/8 deep focus across the whole building, 24fps with natural 180-degree shutter motion blur. Camera level, vertical lines vertical except in deliberate upward tilts. [9:16 / 16:9] frame. No on-screen text, logos or watermarks.
MATERIAL & DETAIL: Real materials true to the reference frame: visible joints, slightly chipped edges, grime in recesses where the building is old, clean but not perfect where it is new. Fine texture without over-sharpening.
LIGHTING: One physically accurate sun at a fixed time of day, consistent direction and shadow length in every shot. Sky light as fill, soft bounce from the ground, gentle haze on distant parts. Inside: light through the windows in soft pools, deep but readable shadows.
CAMERA MOTION: Slow, motivated, stabilised movement with natural ease-in and ease-out. No sudden speed changes, jitter or shake. Parallax of a rigid building seen from a moving camera. Small signs of life at true scale: drifting clouds, a few birds, distant pedestrians, trees in light wind.
ARCHITECTURAL CONSISTENCY: The building is rigid and exactly matches the reference frame: identical geometry, proportions, number of towers, bays, windows, arches and columns in every frame. Nothing grows, melts, bends, merges or appears. Same sun, time and weather across all shots.
COLOR & FINISH: Natural grade with true material tones, soft filmic contrast, gentle highlight roll-off, controlled shadows and saturation, fine organic grain, consistent across shots.
NEGATIVE: AI-generated look, video-game look, CGI, plastic surfaces, waxy stone, warping or melting architecture, bending lines, wobbling verticals, morphing or added towers, extra or missing windows, duplicated facade elements, texture swimming, flicker, fisheye, miniature look, floating camera, sudden zooms, oversaturation, neon, HDR, over-sharpening, crowds, cars, text, watermark.
```

"CGI" stays in the negative list because the aim is to lose the CG look; with your own render as the start frame that same pressure can repaint materials, which is why every clip is checked.
