# Scene transitions in code

Web sites with strong motion change scenes with masks, clip paths and scale rather than fades. The same ideas work in video once scroll position is replaced by frame progress: wherever a site maps scroll from 0 to 1, map the transition's frames from 0 to 1 instead.

## Five that fit architecture

| Transition | How | Frames at 30 fps |
|---|---|---|
| **Polygon open** | The incoming scene sits under a `clip-path: polygon(...)` whose corners start as a small skewed quad in the centre and move out to the frame corners | 14-20 |
| **Iris to detail** | `clip-path: circle(r at x y)`, growing from a point on the subject (a window, a door) to cover the frame | 12-16 |
| **Ride-through** | Scale the outgoing scene up past 3x around a doorway or opening while the incoming one scales from 0.85 to 1 behind it | 10-14 |
| **Line wipe** | A thin accent line crosses the frame and the new scene follows it, like a pen drawing the cut | 10-12 |
| **Plan to view** | A plan rotates back on X (perspective) while the photo or render fades in behind it at the same footprint | 18-24 |

Ease every transition with an ease-in-out curve, so it starts and ends calm. Put the midpoint of the transition on a phrase break.

## A polygon open, sketched

```tsx
const p = interpolate(frame, [0, 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
const lerp = (a: number, b: number) => a + (b - a) * p;
const clip = `polygon(${lerp(38, 0)}% ${lerp(30, 0)}%, ${lerp(66, 100)}% ${lerp(34, 0)}%, ${lerp(62, 100)}% ${lerp(72, 100)}%, ${lerp(34, 0)}% ${lerp(68, 100)}%)`;
return <AbsoluteFill style={{ clipPath: clip }}>{incoming}</AbsoluteFill>;
```

The start quad is slightly skewed so the opening feels drawn, not mechanical.

## With `@remotion/transitions`

`TransitionSeries` overlaps two scenes and hands both a progress value. Built-in presentations cover fade, slide, wipe and flip; write a custom presentation for the polygon open or the iris and reuse it across a series. The transition's length is subtracted from the total, so compute the composition length from the series, not by adding scene lengths.

## Rules

- One transition per scene change, and not the same one twice in a row.
- No transition changes the design: no warping a facade, no stretching a plan to fit.
- Moving titles split into words or lines (rise and fade, 2-3 frames apart) read better than letters flying in.
- Check the start, middle and end frame of every transition at 100%.
