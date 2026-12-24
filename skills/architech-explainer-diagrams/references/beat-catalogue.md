# Beat catalogue

Each beat is one build. Times are typical at 30 fps; fit them to the narration.

| Beat | What happens | Typical length | Truth check |
|---|---|---|---|
| **Dimension and area** | A room outline draws, dimension lines extend with ticks, the two values appear, then the area builds from them | 4-6 s | Values from the drawing; area computed in the scene |
| **Plan to section** | A plan draws, a cut line crosses it, the plan rotates back while the section rises from the cut | 5-7 s | Cut position and heights from the drawings |
| **Load path** | Arrows travel from roof to slab to beam to column to foundation, each element highlighting as the load reaches it | 4-6 s | Element order matches the structural scheme |
| **Sun angle** | A section with a sun arc; the ray sweeps to the summer and winter noon angles and the shadow length updates | 5-8 s | Angles computed from latitude and date |
| **Grid and setback** | Site boundary, setback lines offset inward with their distances, then the buildable area fills in one tone | 4-6 s | Setbacks from the brief or code reference, cited on screen |
| **Phasing** | Blocks appear in build order with phase numbers, earlier phases dimming | 3-5 s per phase | Order from the programme |
| **Before and after** | One shape transforms into another (old plan to new) with changed walls in the accent | 3-5 s | Both states from the drawings |
| **Scale check** | A 1.7 m figure, a door and a stair slide in beside the subject | 2-3 s | Sizes from the house scale table |
| **Count up** | A number counts from zero to its value and holds | 2-3 s | Value from the source; holds at least 20 frames |

## Building blocks in Manim

| Effect | Manim |
|---|---|
| Line or outline draws on | `Create(mobject)` |
| Text writes on | `Write(text)` |
| Shape becomes another shape | `Transform(a, b)` or `ReplacementTransform` |
| Dimension line with ticks | a `Line` plus two short perpendicular `Line`s, grouped |
| Highlight | `Indicate`, or animate the stroke colour to the accent |
| Moving dot on a path | `MoveAlongPath(Dot(), path)` |
| Value that updates | `ValueTracker` with `DecimalNumber` and `add_updater` |
| Plan to 3D | `ThreeDScene` with `set_camera_orientation` and extruded `Prism`s |

## Style

- Line weight 3-4 in Manim units of stroke width for outlines, 2 for dimensions, accent only on the element being explained.
- Labels in the house sans, figures in a mono face, units always shown ("4.20 m", "15.1 m²").
- Ease with `smooth` for builds; `linear` only for steady rotation or a counter.
- Leave the bottom fifth and top eighth of a vertical frame empty for captions and platform buttons.

## Teach, then test the idea

Give the learner a simple visual question before showing the transformation. Reveal a real example in two or three causal steps: an annotated plan, a correctly located section, then a visible consequence. End with one recall question and its answer in the notes; use the exact source values. A labelled mechanism, assembly or process animation is pedagogical only unless engineering dependencies and construction order were verified.
