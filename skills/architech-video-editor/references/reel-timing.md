# Reel timing: one `timing.json`

Picture, captions, doodles and sound effects read their times from one file. Re-timing the voiceover means editing data, not hunting through the timeline.

A worked file is in [examples/timing.json](../examples/timing.json).

## Format

```json
{
  "fps": 30,
  "duration": 30.0,
  "aspect": "9:16",
  "events": [
    {"t": 0.0, "kind": "cut", "name": "hook"},
    {"t": 1.2, "kind": "caption", "name": "line-1"},
    {"t": 4.0, "kind": "doodle", "name": "circle-window"},
    {"t": 4.033, "kind": "sfx", "name": "whoosh"}
  ]
}
```

- `t` is seconds from the start of the export.
- `kind` is one of `cut`, `caption`, `doodle`, `sfx`, `hold`, `camera`.
- `name` is the shot, line, mark or effect id used by the edit.

## Rules

1. Lock the voice first. Caption and doodle times come from word timestamps, then land in `timing.json`.
2. A sound effect peaks one frame after its picture event: at 30 fps, `sfx.t = picture.t + 1/30`.
3. Captions, doodle overlays and the mix all read this file. Do not type a second set of times into the editor.
4. After a recut, update `timing.json` and rebuild captions, doodles and the mix from it.
5. Keep the file with the delivery, next to `words.json`.

Interactive 3D viewers that export a reel use the same clock: the page draws `renderAt(t)` and the capture step walks `t` from this file. That pattern lives in the 3D Animation skill.
