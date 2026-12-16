# Demo GIFs

## Formats

| Format | Shows | Length |
|---|---|---|
| **Result loop** | The finished output moving, for example a reel's first seconds or a page scrolling | 3-6 s |
| **Before and after** | The source, a wipe, the result, a hold | 4-6 s |
| **Step-through** | Three or four steps, each with a one-line label, ending on the result | 6-8 s |
| **Process breakdown** | The finished piece on top and the rough drafts it grew from underneath, playing in sync | 5-8 s |

The process breakdown is the most convincing format for creative work: the reader sees that the result came from real drafts, frame for frame. Render the final and each draft at the same frame rate and length, stack them, and label each row.

## Encoding with gifenc

`scripts/frames_to_gif.mjs` reads a video through ffmpeg as raw RGBA frames, builds one palette from frames sampled across the clip, maps every frame to it and writes the GIF:

```bash
node scripts/frames_to_gif.mjs demo.mp4 demo.gif --width 480 --fps 12 --colors 128 --hold 1.0
```

- **One palette for the whole clip** stops colours flickering between frames. Sample frames from the start, middle and end so late colours are not lost.
- **Colours.** 64-128 for flat graphics and UI, 192-256 for photos and renders. Fewer colours means a smaller file.
- **Frame rate.** 10-15 fps is enough for UI and diagrams; 15-20 for camera moves. GIF delays are in hundredths of a second, so 12.5 fps (80 ms) or 10 fps (100 ms) give even timing.
- **Width.** 480-720 px. GitHub shows README images at most about 900 px wide; larger files cost bandwidth for nothing.
- **Hold.** `--hold` repeats the last frame for that many seconds, so the loop rests on the result before restarting.
- **Snap.** Decoded video carries faint noise that splits flat areas into many near-identical colours, which the GIF's compression can't squeeze. `--snap 8` (the default) rounds each channel first with gifenc's `prequantize`; use `--snap 1` for frames rendered straight from code.
- **One array per frame.** gifenc's `quantize` and `applyPalette` read the whole underlying buffer of the array they are given. Pass each frame as its own array (a slice, not a view into one big buffer), or every frame silently becomes the whole clip and the file balloons.
- **Dithering** hides banding on gradients but adds noise and size. Flat, house-style graphics rarely need it.

`ffmpeg` alone can also make GIFs (`palettegen` then `paletteuse`). Use gifenc when frames come from code, when you want the palette and timing under your control, or when the pipeline already runs in Node.

## Size budget

| Item | Target | Hard limit |
|---|---|---|
| README GIF | under 3 MB | 5 MB, then switch to MP4 |
| Animated SVG | under 100 KB | 300 KB |
| Poster image | under 200 KB | |
| Total media above the fold | under 5 MB | |

When a GIF is over budget, cut length first, then width, then colours, then frame rate.

## Alt text

Describe what happens, in order, in one or two sentences: "A plain room outline draws, both dimensions appear, then the area, 15.1 square metres, builds in the middle." Avoid "demo GIF" or "animation of"; the reader knows.
