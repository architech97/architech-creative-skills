# Visual review: evidence pack and numbered fixes

Run this after the automated export QA in [qa-checklist.md](qa-checklist.md). The reviewer did not build the cut. Open the evidence images before the project files.

## Build the pack

```bash
python3 scripts/review_evidence.py final.mp4 --out qa/review
python3 scripts/review_evidence.py final.mp4 --out qa/review --seam
python3 scripts/review_evidence.py final.mp4 --out qa/review --model model.png --render still.png
```

| File | What to look at |
|---|---|
| `sheet.jpg` | 24 frames, 6x4, time under each tile |
| `squint.jpg` | The same frames in grey at 160 px wide; the hero must still read |
| `corners.jpg` | Four corner crops from the middle frame |
| `safe.jpg` | Middle frame with caption and platform keep-out bands |
| `seam.jpg` | Last frame, first frame, difference brightened x8 (loops only) |
| `outline.jpg` | Source edges over the matching still, when a model view is supplied |
| `review.md` | Empty numbered-fix table ready to fill |

`--frames` and `--cols` change the sheet. `--squint` changes the grey tile width.

## Architecture and reel checks

1. **Model-versus-render outline.** Overlay source edges on the matching still (`--model` and `--render`, or the render skill's comparison script). Floor lines, openings and the silhouette stay on the source. A moved window is a fail even if the light looks better.
2. **Watermark.** Read `corners.jpg` and the sheet. A provider mark stays intact or the clip is replaced. Do not crop or paint the mark out.
3. **Caption and doodle collision.** On `safe.jpg` and the sheet, captions and doodles stay out of faces, dimension text and the keep-out bands. At most one or two graphic marks besides captions.
4. **Squint.** If the hero disappears at 160 px grey, enlarge it or simplify the background.

## Numbered-fix format

Report a table, worst first, at most 7 rows:

| time | issue | measured number | owner |
|---|---|---|---|
| 0:04.03 | doodle covers the spoken caption | overlap 38 px | edit |
| 0:12.00 | window bay drifted from the model | outline shift 11 px | render |

Rules:
- Every row carries a time, a measured number (pixels, frames, LUFS, percent of width) and the owner who fixes it.
- Never write "looks good" without a number.
- List what could not be checked (no model still, no headphones, no phone playback).
- Fix the first three rows, re-export, rebuild the pack. Two rounds are usually enough. If the same row returns, change the shot, not the adjective.

Done means: the MP4 exists, `qa_export.py` passes, the evidence pack is in the delivery folder, and the open list names anything not checked.
