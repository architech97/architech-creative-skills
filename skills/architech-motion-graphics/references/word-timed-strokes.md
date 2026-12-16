# Word-timed pen strokes

**Scope.** This page and `scripts/StrokeWord.tsx` are for general motion-graphic inserts: a stroke placed at a frame from the cue table, drawn with `evolvePath`. For white-pen doodles inside a reel (dotted lines revealed by a mask, arrowheads, the doodle drop shadow, start times in seconds read straight from the word list), use the Video Editor's `scripts/remotion/DrawOnStroke.tsx` and its animation extensions reference (references/animation-extensions.md in architech-video-editor). Pick one per project; both are frame-driven and follow the same timing rule.

A white line that draws itself the moment a word is spoken: an underline, a circle around a window, an arrow to the entrance. The trick is old and simple. Give the path a dash as long as the whole path, then slide the dash offset from the full length to zero.

## Steps

1. **Cue table.** Run the helper on the voiceover's word timestamps:

   ```bash
   python3 scripts/word_cues.py words.json --fps 30 \
     --cue facade:stroke --cue light:lottie=ring.json --min-gap 1.0 > cues.json
   ```

   Each cue gets the first frame of its word, two frames early by default (`--lead`), because a mark that lands with the sound reads as late. Pick a later occurrence with `word#2`. The helper exits with an error when a cue word is missing and warns when two cues sit closer than `--min-gap` seconds.
2. **Draw the path.** Author it in the frame's own coordinates (for example a 1080x1920 viewBox). Hand-drawn feel comes from the path, not from noise: a slightly uneven curve, an underline that overshoots the word a little, a circle that does not close.
3. **Animate.** `scripts/StrokeWord.tsx` takes the path, the cue frame and a draw length in frames:

   ```tsx
   <StrokeWord d="M 240 940 C 400 972, 660 964, 840 932" startFrame={cues[0].frame} drawFrames={12} />
   ```

   It uses `evolvePath` from `@remotion/paths`, which measures the path and returns the dash values, so nothing is measured in the browser.
4. **Hold and leave.** Hold the finished mark for the rest of the phrase, then fade it over 4-6 frames or let the next cut remove it. Don't undraw unless the style calls for it.
5. **Check** stills at the cue frame, halfway and fully drawn. The line starts within two frames of the word, stays clear of the face and the captions, and keeps a round cap at both ends.

## Pen settings

| Mark | Draw frames | Width at 1080 wide |
|---|---|---|
| Underline | 8-12 | 6-8 px |
| Circle or loop | 12-18 | 6-8 px |
| Arrow shaft, then head | 10, then 4 | 6 px |
| Short handwritten note | 1-2 frames per letter | font-dependent |

Draw an arrow as two paths: the shaft first, then the head starting as the shaft ends. A loop that overruns its start by a few degrees looks drawn by hand.

## When not to use Remotion

- **two.js** draws the same shapes to SVG, Canvas or WebGL with one API. It suits a standalone web figure; in a render, drive its scene from the frame number and call its update once per frame.
- **Konva** suits interactive canvas editors (dragging, hit testing). For video, only use it if you already have a Konva scene, and render it from the frame number the same way.

Either works if the frame is the only clock. Neither is needed for a single underline.
