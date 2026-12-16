# Motion-design looks

A look is a set of rules that every frame obeys. Write it down before animating, so a second scene or a second person can match it.

## The four-part look brief

1. **Output.** Size, frame rate, length, full frame or overlay, and the house palette it starts from.
2. **Route.** What draws the picture (Remotion components, an HTML canvas page, a Manim scene, a Blender render) and how sound is made or sourced.
3. **Story seed.** The one specific thing this film says, with its words and its order. This is the only part that changes between films in the same look.
4. **Signatures.** Three to six rules that make the look recognisable, each one testable on a still: "every line is 3 px brass on night", "objects arrive on a 2-frame hold, like stop motion", "one isometric angle, 30 degrees, never changes".

## Looks that suit architecture and design

| Look | Signatures | Good for |
|---|---|---|
| **Line art** | single-weight lines on paper or night, shapes draw on, no fills until the last beat | concept to detail, plan to elevation |
| **Isometric 2.5D** | one fixed isometric angle, flat shading in two tones, objects slide in along the axes | massing, phasing, service runs |
| **Cel boil** | each line redrawn slightly every 2-3 frames (seeded), so it shimmers like hand animation | the white-pen doodle style, playful notes |
| **Flat vector** | solid shapes, no outlines, one accent, quick spring entrances | data cards, process steps |
| **Geometric (Bauhaus)** | circles, squares and bars in primary proportions, hard cuts on the beat | titles, chapter cards |
| **Technical HUD** | thin rules, mono figures, tick marks and callouts, all in one cool accent | tool and model explainers in the Grid look |
| **Collage** | cut-out photos with paper edges, slight rotation, hard shadows | site history, mood and materials |

Pick one per film. Mixing two looks in one film usually reads as unfinished.

## Code-made films outside Remotion

The same idea works in a plain web page: write one function that draws the whole picture for any time `t`, have a headless browser call it for each frame and save a screenshot, then join the frames with ffmpeg. Because every frame is drawn from `t` alone, frames can render in any order and in parallel, and the film is the same on every run. Synthesised sound can follow the same rule: generate it from the same timeline, then mix.

## Review against the brief

Score each finished film from 1 to 5 on: the story reads with the sound off; every signature holds on random stills; motion has ease and follow-through; text is readable for its whole time on screen; nothing breaks the house palette. Fix anything under 4 and render again. A second reviewer working only from the brief and the stills catches more than the maker does.
