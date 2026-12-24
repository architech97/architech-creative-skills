# Motion reference from a blockout

Optional. Use this when a photoreal video model can follow an existing clip, and the camera move has to stay honest to the approved model.

The order below was suggested by public creative-studio notes from [@ElevenCreative](https://x.com/ElevenCreative). This page does not reuse those prompts. Seedance is one tool that can take a video reference. It is not required.

## Order

1. Plan the move with the 3D Animation skill: a shot list, an eased path, and a clay or blockout render (grey material, approved geometry, muted). An image sequence or a short silent clip is enough.
2. Watch the blockout at 100%. Massing, floor levels and openings match the approved model. On-screen rotation stays under about 20 degrees per second. A walk stays near 1.0 to 1.4 m/s. If the blockout itself drifts, fix it in 3D before any photoreal pass.
3. Hand that clip to a photoreal model that accepts a video or motion reference. Seedance is an optional example when the approved account can take that clip. Another model with the same input is fine. A connector is not required.
4. Carry the architecture lock from [timecoded-prompts.md](timecoded-prompts.md). The photoreal pass may change light and surface finish. It may not add a floor, a window, a balcony or a lean the blockout does not have. Reject the clip when locked geometry drifts.
5. A first-person view, or any move faster than the rotation limit above, belongs only on a clip labelled Concept or Illustrative, both on screen and in the handoff. A design film keeps the slow move.
6. Quote the cost and wait. Draft at the lowest resolution that answers the question. When the photoreal result drifts, prompt that shot again or swap the shot.

## What the blockout is for

The blockout is the camera. Style, time of day and materials belong in the prompt, still inside the locks. People, if any, stay at the scale in the house rules, checked against a door.

## Hand-off

Send the blockout, the photoreal clip, the prompt, the provider settings, and whether the clip is a design film or labelled Concept or Illustrative. Record geometry as Pass or Fail against the blockout.

## Map-led shot planning

A flight path drawn on an authorised map is a visual hint to a generative model, not a frame-accurate trajectory. Draw the intended traversal and its direction, pick verified start/end landmarks, and record which geometry must be visible. Use deterministic camera positions for a factual location sequence. A synthetic pass with invented geography, implausible banking or discontinuous landmarks is illustrative at best; it cannot replace model-based movement.
