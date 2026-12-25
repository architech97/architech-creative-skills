# Clip modes and length

Pick the mode before writing beats. The wrong mode wastes a paid take.

## Modes

| Mode | Use when | Lock |
| --- | --- | --- |
| Text to video | No approved frame exists, and the shot is labelled concept | Still name geometry if a design is shown |
| First frame | An approved still is the opening frame | The still is the source of truth |
| First and last frame | The shot must land on a second approved still | Both frames, same camera logic |
| Reference | Identity, wardrobe or a product must survive a new action | References carry one named role each |
| Edit existing | Change one element in a take you already have | Keep source timing unless the brief explicitly asks for a timing change |
| Extend | Continue an approved clip | Describe only the continuation |

A first-and-last request needs both frames. An extend request does not invent a new opening.

## Length

Generated clips are short. Check the current tool for the allowed range; do not assume a number from memory. A film longer than one clip is a storyboard of clip-length shots, each with its own card, then an edit. Do not ask one generation to cover a two-minute walkthrough.

Draft at the lowest resolution and duration that answers the question. Upscale or extend only keepers, after approval.

## Prompt shape for a generated shot

Cover five jobs in plain sentences: camera, subject, action, context, style. Put spoken lines in quotation marks. Name sounds that belong in frame. Set aspect, duration and resolution as tool parameters when the tool has those fields, rather than burying them in adjectives.

Architecture locks from [timecoded-prompts.md](timecoded-prompts.md) still apply. A pretty clip that adds a window is a reject.

## Sound with picture

If the model can emit speech, ambience or music with the picture, say which of those you want and which you do not. Narration for a designed reel is usually added in the edit, on the locked voice, not improvised by the video model.

## Credit

Clip-mode names, first-and-last transitions, extend, and the five-part shot sentence are informed by Google GenMedia producer notes and Gemini video documentation (Apache-2.0). Provider defaults, cloud buckets and SDK snippets are not part of this skill. Current limits always come from the tool in use.
