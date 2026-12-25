# Generated-image discipline

Use this beside [prompt-framework.md](prompt-framework.md) when the still is produced or edited by a generative image model. The source design stays locked. These rules govern parameters, drafts and local edits.

## Write a photographer's brief

Prefer ordered prose over a keyword pile:

Subject, action, place, composition, then capture.

For a photoreal still, brief the model as a photographer: one camera, one lens, one light direction, texture and age of each surface. Quote any on-image words exactly, and say they must match the approved copy. Bind each brand hex to a role ("paper ground #f3eee6", not "warm tones").

Name the object you want changed by a unique visible trait and place: "the dark-green entrance door on the left of the stone porch", not "the door".

## Keep clauses on every edit

An edit prompt ends with what must not move: face, camera, openings, materials, background, crop. "Change nothing else" is part of the instruction, not a hope.

When a mask is available, verify the provider’s mask polarity (white or black may mean edit depending on the tool) and match its expected dimensions to the base. Describe how the filled region matches perspective, light and grain. Recheck the unmasked facade after the edit.

## Draft, then finish

1. Draft at the lowest size that answers composition, type and colour.
2. Change one variable per pass.
3. Upscale only an approved draft, with low creativity, then recheck geometry and materials.
4. Ask before any paid size or extra take. A rerun is a second charge.

Do not treat a seed as portable across models. Record the tool, settings and source with the output.

## Layers and cut-outs

If a later composite needs a person, a tree or a title plate on its own, lock the master still first. Extract each layer with the same crop and a keep clause for scale and place. A transparent cut-out has no floor plane and no shadow outside the silhouette unless the layout asked for one.

Layered vector output is for diagrams and marks, not for a photoreal building.

## Modes the prompt must match

If the tool has a mode for transparency, upscale, mask or vector layers, say the same thing in the prompt. A mismatch produces a pretty still in the wrong format.

## Credit

Narrative scene order, keep clauses, draft-then-upscale, mask polarity and layer extraction are informed by Google's GenMedia image-artist notes and Gemini image documentation (Apache-2.0). Model names, MCP tools, bucket URIs and sample prompts are not reused. Architectural locks stay in the prompt framework.
