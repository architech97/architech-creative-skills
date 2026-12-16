# ArchiTECH Motion Graphics

Code-made motion graphics for reels, explainers and walkthrough inserts: pen strokes that draw on the spoken word, Lottie overlays, transitions and cards that render the same every time. Start with [SKILL.md](SKILL.md).

## Requirements

- Node 18 or newer and a Remotion project (`npx create-video@latest`), with `@remotion/paths`, `@remotion/lottie` and `@remotion/transitions` installed at the same version as `remotion`.
- Python 3.9+ for `scripts/word_cues.py` (standard library only).
- Word timestamps from any speech recogniser that writes `word`, `start` and `end` per word, for example faster-whisper.
- A Chrome or Chromium the renderer can use. Remotion has its own licence: free for individuals and small teams, a company licence above that. Check it before commercial use.

## Example prompt

```text
Use the ArchiTECH Motion Graphics skill. Here are words.json and vo.wav for a 20-second reel.
Draw a white pen underline when I say "facade" and circle the window on "light", as a
transparent overlay at 1080x1920, 30 fps. Show me stills at each cue before the full render.
```

## Credits

Original writing and code. Sources and licences, plus the libraries considered and skipped, are in [references/credits-and-tools.md](references/credits-and-tools.md).
