# Video-to-video changes

Changing existing footage keeps the real performance and camera, which generation from scratch can't. Decide first what is kept and what changes; the opening sentence of the prompt tells the model which.

## Three modes

| Mode | Kept | Changes | Best reference |
|---|---|---|---|
| **Swap** | Everything in the take | One element: a product, a material sample, a chair, an outfit | A target frame: one frame of this shot with the new element already in it |
| **Move** | Performance, camera and timing | Where it happens, or who performs it (with consent) | A target frame with the new place or person |
| **Restyle** | Motion and composition | The whole rendering (sketch, clay model, watercolour, animation) | Prompt alone first; if it stays photographic, a fully restyled first frame |

Open the prompt with the mode: "Keep every frame of this video exactly as shot and change only the chair..." for a swap; "Keep the movement and camera, place it in..." for a move; "Redraw the whole video as..." for a restyle.

## Target frame first

A swap pasted in by a prompt alone tends to look pasted. Make the target frame first:

1. Pick a frame where the element to change is large and sharp, from a contact sheet of the clip.
2. Edit that still so the new element looks photographed in it: same light direction, shadows, reflections, perspective and scale.
3. Check the still at 100% before using it. A wrong shadow or scale in the target frame will be in every frame of the result.

## Prepare the source

- Trim to the moment; shorter clips change more reliably. Split long takes and change each part with the same target frame.
- Convert phone footage to constant frame rate, standard dynamic range and the correct rotation before uploading.
- Keep the original audio and put it back after the change, unless the place changed, in which case lay a fitting ambience.

## Draft, check, finalise

1. Draft at low resolution. Check the change, then structure (nothing else moved), motion (no jumps or warping) and the last second (drift tends to build toward the end).
2. Compare 100% crops of what changed and what must not have.
3. Finalise only drafts that pass, at the delivery resolution.
4. For several versions of one take (different products, outfits or places), keep them frame-aligned so they can be cut together on one timeline.

## For architecture

A restyle of a walkthrough into a sketch or clay look is a good way to show a design stage, but label it ("Restyled from the model walkthrough"). Never use a swap or move to change the design itself, or to put a building where it isn't.
