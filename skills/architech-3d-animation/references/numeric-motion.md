# Numeric motion and camera specs

Replace "smooth", "bouncy" and "cinematic" with numbers the next person can check.

## Framing and lenses

| Cue | Number |
|---|---|
| Hero in frame | at least 25% of frame width on the approval still |
| Place the building on its site | 35 mm |
| Approach, walk, main action | 50 mm |
| Detail, material joint, face | 85 mm |
| Interiors | 20-28 mm, never wider than 16 mm |

Eye height stays about 1.6 m for walks. Keep verticals vertical unless the shot is a deliberate look-up.

## Spring damping

Use these damping ratios when a settle is driven by a spring. Overshoot is approximate.

| Damping | Overshoot | Use |
|---|---|---|
| 0.3 | about 37% | jelly, comic only |
| 0.5 | about 16% | mascots |
| 0.6 | about 9.5% | toys, playful props |
| 0.7 | about 4.6% | products, logos, furniture |
| 1.0 | none | architecture, type, drawings |

Architecture defaults to 1.0 (no bounce). If a graphic tool uses a different damping scale, match the overshoot, not the raw number.

## Holds and weight

- One clear pose per beat, held at least 12 frames, readable as a silhouette.
- Anticipation, action, settle. Eyes or the camera lead a turn by 4-8 frames.
- Light object: short crouch, longer air. Heavy object: longer crouch, shorter air, a 3-frame camera shake only if the brief asks for weight.
- Feet and contact points stay locked; report any slide over 2 px.

## Camera-path validation

The helper rejects non-finite coordinates, nonpositive FPS/lens/radius and invalid durations before writing. Its look-direction speed includes elevation changes as well as horizontal turns. Automatic walk duration uses the selected easing curve to respect the requested cruise speed; supplying a duration overrides that speed. A peak-speed report is a screen for comfort, not a clearance or playback test.

## Approval stills

Before a full sequence, deliver one still per beat and three labelled lighting options. The stills-and-lighting gate is in the 2D/3D Render skill. Do not start the long render until a light is chosen.
