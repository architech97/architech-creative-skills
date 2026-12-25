---
name: architech-video-editor
description: ArchiTECH Video Editor. Plan, edit, caption and check short vertical reels, Shorts and explainers (20 to 60 seconds) and 16:9 walkthroughs, from script and voiceover to a verified master. Covers result-first hooks, human-voice script cleanup, word-timed editing, raw take indexing, cut-boundary review, script-aligned speech QA, kinetic captions, hand-drawn white-pen doodles, three house looks, transitions, sound and loudness, AI avatar, B-roll and architecture clips that keep the building exact, automated export QA, visual-review evidence packs, thumbnails, post copy and delivery exports, with tested ffmpeg and Python helpers. Use it whenever someone wants a reel, short, explainer, walkthrough, captions, doodles, a cover or post copy about a building, model, render or tool, even if they only say "edit this video".
---

# ArchiTECH Video Editor

A narrated story, cut to the words, that a stranger understands in one watch and that tells the truth. Lead with what the viewer came to see; keep a cut, graphic or sound only if it improves clarity, emotion, pacing, continuity or proof. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Narration first.** A narrated reel has a voiceover; use a silent, captions-only or music-led format only where requested or approved. Lock the voice before cutting picture, and never swap in a different voice without asking.
2. **Fix it in the edit.** Trim, cover, re-time or replace before regenerating anything; generation spends credits.
3. **Natural speed.** Play clips at 1.0×. Re-cut to hit a length; never speed footage up.
4. **Evidence holds.** Match action, screen state, identity, geometry and sound across cuts. For architecture, levels, proportions, openings and paths match the approved model; a clip or transition that changes the design is cut.
5. **Clean frames.** Use clips that export without a provider's watermark, or replace them. Don't crop or paint out another party's watermark or provenance mark.
6. **Sharp backgrounds.** No smeared dolly-zooms or unrequested background blur.
7. **Drafts only.** Deliver review copies, thumbnails and post copy as drafts.

## Workflow

1. **Brief.** Audience, one takeaway, platform, aspect ratio, length, look, voice, and any reference reel (break it down shot by shot first and mark guesses as unconfirmed). Keep a claim table: every factual line with its source and the date checked. Inventory footage, drawings, model revisions and asset rights; if evidence is missing, deliver a capture plan or narrow the claim. Confirm missing timing, look or footage through the house brief lock.
2. **Script.** Pick the structure and length from [script-and-formats.md](references/script-and-formats.md). Pitch three hook pairs (result, concrete problem, a question-raising action) and choose the one the footage can pay off within 1-2 seconds. Clean the draft with [human-voice-copy.md](references/human-voice-copy.md) before the voice is locked. One idea per video; end on one call to action or none.
3. **Voiceover.** Record or generate with the approved voice, line by line; keep rejected takes until the cut is approved. Joins, pauses and the voice chain are in [audio-and-sound.md](references/audio-and-sound.md). Run `scripts/words_qa.py` for word timestamps.
4. **Shot plan and generation**, only if clips are needed. Time a shot list to the word timestamps with source, line, environment and outfit. Prompts, the scale check and per-clip QA are in [generation-prompts.md](references/generation-prompts.md).
5. **Edit to the voice.** Each shot starts on its first word and opens already moving. Keep cuts, captions, doodles and effects on one clock in [reel-timing.md](references/reel-timing.md). Pacing, transitions and motion rules are in [transitions-and-motion.md](references/transitions-and-motion.md); pick one look from [looks.md](references/looks.md) and keep it to the cover.
6. **Captions and doodles.** Captions follow [captions.md](references/captions.md) (`scripts/captions_ass.py`); doodles follow [doodle-style-guide.md](references/doodle-style-guide.md) (`scripts/doodle_overlay.py`). At most one or two graphic elements besides captions. Optional animated graphics (Lottie doodles, self-drawing strokes timed to word timestamps, Manim explainer beats) are in [animation-extensions.md](references/animation-extensions.md).
7. **Speech hygiene.** Run `scripts/words_qa.py` on the finished audio, listen to every flagged repeat and script difference, trim the real ones, and re-run.
8. **Sound.** Music bed, effects and loudness per audio-and-sound.md (`scripts/loudnorm_2pass.sh`, `scripts/loudness_check.sh`).
9. **QA.** Watch the whole export at 1.0×, once muted and once with sound, then run `scripts/qa_export.py` and work through [qa-checklist.md](references/qa-checklist.md). Build the reviewer pack with `scripts/review_evidence.py` and fill the numbered-fix table in [visual-review.md](references/visual-review.md). A contact sheet (`scripts/contact_sheet.sh`) is still useful for a denser time sample. Record exact timecodes and durations for pacing or grade changes before recutting.
10. **Deliver.** Master and review copy with `scripts/export_delivery.sh`; recipes in [ffmpeg-recipes.md](references/ffmpeg-recipes.md). Thumbnails and post copy follow [thumbnails-and-post-copy.md](references/thumbnails-and-post-copy.md) and the human-voice pass. For supplied references, matched model-to-render films or lag triage, use [reference and breakdown](references/reference-and-breakdown.md). Libraries worth studying are in [reference-libraries.md](references/reference-libraries.md).

For supplied raw takes, follow [evidence-led footage editing](references/evidence-led-footage-edit.md) for a source index, cut decisions and boundary review.

For a repeatable creator-specific style, use [measured editing style](references/measured-edit-style.md) before planning the first cut.

## Scripts

All need ffmpeg and ffprobe; the Python ones need Python 3.9+ and, except `qa_export.py`, Pillow. `qa_export.py` needs numpy. They write only to the output paths you give them.

| Script | Does |
|---|---|
| `measure_edit_style.py` | Summarizes approved manual cut/caption annotations by format; requires no media or external dependency |
| `words_qa.py` | Word timestamps aligned to the locked script; flags repeats, stutters, long pauses and script differences (needs numpy and faster-whisper, which downloads a speech model on first run) |
| `captions_ass.py` | Kinetic ASS captions from `words.json`, active word in the accent, house looks via `--look`, optional `--band` |
| `doodle_overlay.py` | White-pen doodle overlay (ProRes 4444 with alpha) from a JSON spec, with an optional preview (needs numpy) |
| `contact_sheet.sh` | Time-stamped contact sheets for visual QA |
| `qa_export.py` | Measures a finished MP4: actual FPS, target aspect, frame count, longest freeze, black runs, LUFS and true peak, with PASS/FAIL and numbers (needs numpy) |
| `review_evidence.py` | Contact sheet, 160 px greyscale squint strip, corner and safe-zone stills, optional loop-seam and model-outline overlays, plus a numbered-fix review table |
| `loudness_check.sh` | EBU R128 loudness and true-peak report |
| `loudnorm_2pass.sh` | Two-pass normalisation to -14 LUFS, picture untouched |
| `export_delivery.sh` | Master plus a review copy kept at or under 30 MB |
| `lottie_doodles.py` | Original white-pen doodles (arrow, sparkle, heart, underline, circle) as Lottie JSON for `@remotion/lottie` (standard library only) |
| `remotion/LottieDoodle.tsx` | Places a Lottie doodle on the Remotion timeline from a start time |
| `remotion/DrawOnStroke.tsx` | Self-drawing SVG strokes and dotted lines driven by `useCurrentFrame()`, started from word timestamps (needs Remotion and React) |
| `manim_explainer.py` | Manim Community template scenes for vertical explainer beats with a transparent background (needs Manim in a venv) |
| `make_demo_gif.mjs` | Small README demo GIF with gifenc and one shared palette (needs Node, gifenc and pngjs; ffmpeg fallback in animation-extensions.md) |

## Optional workflow

For projects that combine separately produced picture, voice and music, follow [multimodal assembly](references/multimodal-assembly.md).
