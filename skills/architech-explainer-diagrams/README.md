# ArchiTECH Explainer Diagrams

Animated diagrams for explainers and reels: dimensions that draw on, areas that compute on screen, plans that become sections, load paths and sun angles, timed to the voice. Start with [SKILL.md](SKILL.md).

## Requirements

- [Manim Community](https://www.manim.community/) 0.18 or newer, with its system dependencies (Cairo and Pango). A conda or micromamba environment from conda-forge is the least troublesome install on Linux.
- ffmpeg, which Manim uses to write video.
- Optional: open-licence fonts installed on the system (for example Jost or IBM Plex Mono) so labels match the house type.

## Example prompt

```text
Use the ArchiTECH Explainer Diagrams skill. The bedroom is 4.2 m by 3.6 m on drawing A-101 rev C.
Make a 6-second vertical beat that draws the room, adds both dimensions and builds the area
as I say "about fifteen square metres". Transparent overlay, Monograph colours.
```

## Credits

Original writing and code, built on [Manim Community](https://github.com/ManimCommunity/manim) (MIT). Code-to-video tools considered and the reasons are in the Motion Graphics skill's credits.
