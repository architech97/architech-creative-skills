# ArchiTECH Video Editor

Short vertical reels, Shorts, explainers and walkthroughs, from script and voiceover to a checked master and a review copy. Hooks, narration, captions and post copy go through a human-voice cleanup. Start with [SKILL.md](SKILL.md).

## Requirements

- ffmpeg and ffprobe 5 or newer, with libx264 and libass.
- Python 3.9+ with Pillow and numpy (`qa_export.py` needs numpy; `review_evidence.py` needs Pillow).
- faster-whisper for word timestamps (`pip install faster-whisper`); it downloads a speech model on first run, and `small.en` is a good default on a CPU.
- Fonts you may use, for example Caveat for doodle notes and Montserrat, Jost or Inter for captions (all SIL Open Font License).
- Optional: Remotion for kinetic type and motion-graphic cards, Lottie doodles (`@remotion/lottie`) and self-drawing strokes.
- Optional: Manim Community in its own virtual environment for explainer beats.
- Optional: Node 18+ with gifenc and pngjs for README demo GIFs, or the ffmpeg `palettegen` fallback; your own video, avatar, voice and image tools for new footage, which may cost credits.

## Credits

Original writing and helpers. The human-voice cleanup is informed by [Humanizer](https://github.com/blader/humanizer) (MIT); none of its pattern list is reused. Spoken-script cleanup and separate picture, voice and music tracks are informed by Google GenMedia and Gemini speech notes (Apache-2.0). Helper scripts stay small: write only what the delivery needs, and do not add a framework for a one-off check. That restraint is informed by [Ponytail](https://github.com/DietrichGebert/ponytail) (MIT).

## Example prompt

```text
Edit a 45-second vertical reel about [topic] from the clips in clips/ and the voiceover in vo.wav.
Script: script.txt. Look: doodle.
Follow the ArchiTECH Video Editor skill: cut to the word timestamps, add kinetic captions and
white-pen doodles on key words, mix music and effects under the voice at about -14 LUFS,
run the export QA helper and the QA checklist, and give me the review copy, the evidence pack,
the QA numbers and draft post copy for YouTube Shorts, Instagram and X. Don't upload anything.
```
