---
name: architech-shot-direction
description: ArchiTECH Shot Direction. Direct AI video generation for architecture and design films one shot at a time - time-coded multi-beat prompts with camera, action, light and sound per beat, locks that keep a building, a person or a product exact, video-to-video changes (swap one element, move the performance to a new place, restyle the whole take) built from a photographed target frame, cheap low-resolution drafts before any final, and a per-clip check against the source. Includes a tested prompt builder that validates beat timing. Use it whenever someone wants a generated shot, B-roll, a camera move around a model, a time-coded prompt, a product or outfit swap in existing footage, or a restyle of a take, or a move that should follow a clay blockout, even if they only say "make this clip".
---

# ArchiTECH Shot Direction

One shot, one job, written like a camera report: what is in frame, what moves, what the camera does, when, and what must not change. Shared rules on consent, truth, credits, scale and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Ask before spending.** Every generation, draft or final, costs credits. Give the count and cost, and wait for the owner's yes.
2. **Locks first.** Name what must not change (geometry, openings, materials, a face, a product's shape and label) in every prompt, and reject any clip where a locked thing drifts.
3. **Beats, not adjectives.** Describe time-coded actions and camera moves. Style words without a beat produce generic footage.
4. **Draft, then final.** Draft at the lowest resolution and length that answers the question; finalise only the keepers.
5. **Consent and rights.** Use footage, faces and voices the owner has rights to; recast only with people who agreed.
6. **Label generated footage** where a viewer could take it for a photograph of a real place or event.

## Workflow

1. **Shot card.** For each shot: purpose in the edit, length, aspect ratio, start frame or reference, locks, and the line of narration it sits under. If length, locks or the reference frame are missing, send the house brief lock and do not generate.
2. **Beats.** Split the shot into 2-4 time-coded beats with camera, action, light and sound, following [timecoded-prompts.md](references/timecoded-prompts.md). Write them as a JSON spec and build the prompt with `scripts/beat_prompt.py`, which checks that beats cover the whole length, don't overlap and aren't too short.
3. **Changing existing footage?** Pick the mode (swap, move or restyle) and make a target frame first, per [video-to-video-changes.md](references/video-to-video-changes.md). For a new photoreal move that should follow a real camera, render the clay blockout first, as in [motion-reference.md](references/motion-reference.md).
4. **Draft** once the owner approves the cost. Keep the prompt, seed, settings and source with each output.
5. **Check every clip** against the source and the locks at 100%: first, middle and last frame, plus crops of anything locked. Human scale against doors, steps and counters (house rules). Note any provider watermark; use clean exports or replace the clip. A complaint about colour or pace needs a hex or a timestamp from the house feedback table before another paid take. A creative-director list cannot relax a geometry lock.
6. **Test physical continuity before accepting a realistic shot.** On a same-camera source and generated draft, compare material scale, roughness, contact shadows, reflection direction, exposure and optical behaviour. In motion, inspect occlusion/disocclusion, stable texture coordinates, reflected movement, parallax and plausible acceleration at the start, turn and stop. An image-to-video prompt can specify these appearances but cannot guarantee a real shader or physically simulated light. Reject geometry drift, temporal warping and unsupported realism claims; request a model-led capture when matching a path exactly is essential.
7. **Finalise** keepers only, then hand the clips, their prompts and the check results to the Video Editor skill.

## Scope

Directing generated shots. Cutting, captions and sound belong to the Video Editor skill; faithful stills to the 2D/3D Render skill; code-drawn graphics to the Motion Graphics skill.

## Optional workflow

Select [clip mode and length](references/clip-modes.md) before writing timed beats.
