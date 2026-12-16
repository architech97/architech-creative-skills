# ArchiTECH README Demos

Demo GIFs, animated SVG diagrams and process breakdowns for READMEs and docs, kept small, honest and accessible. Start with [SKILL.md](SKILL.md).

## Requirements

- Node 18 or newer with [gifenc](https://github.com/mattdesl/gifenc) (`npm i gifenc`) for `scripts/frames_to_gif.mjs`.
- ffmpeg and ffprobe, which the encoder uses to read video frames.
- Python 3.9+ with Pillow for `scripts/check_readme_media.py`.

## Example prompt

```text
Use the ArchiTECH README Demos skill. Turn demo.mp4 into a 6-second looping GIF under 3 MB for
the README's "See it in motion" section, write its alt text, run the media check on the repo,
and put it on a branch with a draft pull request. Don't merge.
```

The Video Editor's `scripts/make_demo_gif.mjs` makes the same kind of GIF with an optional dither and an automatic retry when the file is over its limit. Either encoder is fine; check the result with `scripts/check_readme_media.py`.

## Credits

Original writing and code, using [gifenc](https://github.com/mattdesl/gifenc) (MIT) and [FFmpeg](https://ffmpeg.org/) (LGPL or GPL, depending on the build). The process-breakdown format credits [NullMotion](https://github.com/blixvip/NullMotion) (MIT) for the idea.
