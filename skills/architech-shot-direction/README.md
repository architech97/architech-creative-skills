# ArchiTECH Shot Direction

Time-coded prompts and video-to-video change plans for generated architecture and design shots, with locks that keep the design and the people exact. Start with [SKILL.md](SKILL.md).

## Requirements

- Python 3.9+ for `scripts/beat_prompt.py` (standard library only).
- A video generation tool of your choice. Generations usually cost credits; the skill asks before any are spent.
- Optional: an image editing tool for target frames, and ffmpeg for pulling frames and checking clips.

## Example prompt

```text
Use the ArchiTECH Shot Direction skill. I need an 8-second vertical shot of the courtyard house
at dusk from the model render in court.png: a slow push toward the entrance, lights coming on
at 4 seconds. Keep the facade, openings and materials exactly as in the render. Write the
time-coded prompt and the check list, and tell me the cost before generating anything.
```

## Credits

Original writing and code. The time-coded beat format draws on public prompt collections such as [awesome-seedance](https://github.com/ZeroLu/awesome-seedance) (MIT); the change modes and target-frame method on [Scenario's skills](https://github.com/scenario-labs/skills) (MIT). No prompts were copied. Clip modes and first-and-last frames are informed by Google GenMedia and Gemini video notes (Apache-2.0). The clay-blockout motion note was suggested by [@ElevenCreative](https://x.com/ElevenCreative)'s public creative-studio notes, rewritten here. Seedance stays an optional example.
