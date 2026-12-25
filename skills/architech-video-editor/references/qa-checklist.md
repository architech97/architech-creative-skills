# QA checklist

Run it on the exact export before anything goes for review, and again after every fix. "Checked" means you watched, listened to or opened the evidence yourself; an automated report alone is not a check. Record each item with the status words and evidence in the house rules (section 5).

## Export measurements

```bash
python3 scripts/qa_export.py final.mp4 --expect-fps 30 --expect-aspect 9:16  # example delivery spec
python3 scripts/qa_export.py final.mp4 --preset loop --seam
python3 scripts/qa_export.py final.mp4 --json
python3 scripts/qa_export.py final.mp4 --max-freeze 1.5 --max-black 0.25
```

The reel preset allows a hold of about 1.25 s and a dark beat of about 0.20 s, so a narrated pause or a short night cut does not false-fail. A stuck picture, a blackout, a missing frame, loudness outside -14 ± 1.0 LUFS, or true peak above -1.0 dBTP still fails. Use `--preset loop` for silent-style loops with a seam check, and `--preset strict` when every hold must be justified by hand.

Supply the actual delivery specification, including the intended duration and frame rate. The reel preset checks upright square-pixel 9:16 by default; use an explicit ratio for other formats. A passing automated check still does not verify audio sync, visual quality or captions.

## Per clip, before it goes into the cut

- [ ] Lip-sync matches the exact line; the line isn't cut off; pronunciation as planned.
- [ ] Face, hair and grooming match the reference; no morphing, extra fingers, extra people or flicker.
- [ ] Human scale believable against doors, steps and props; camera height and perspective consistent.
- [ ] Environment, wardrobe and props match across a continuous scene; changes follow a visible story reason.
- [ ] Architecture clips: towers, bays, windows, straight lines and tracery match the source render frame by frame.
- [ ] No stray text or unauthorized logo; required provider marks and disclosures stay intact.

## 1. Whole cut, watched at 1.0×

- [ ] Narration present throughout (unless a captions-only cut was asked for).
- [ ] Voice joins smooth: no clicks, level jumps, clipped word starts or ends, room-tone changes.
- [ ] Script said correctly; names, acronyms and numbers as planned.
- [ ] Hook in the first 1-2 s; the ending delivers what the opening promised; one call to action or none.
- [ ] Hook, narration, captions and post copy passed the human-voice cleanup; no machine cadence or invented claim remains.
- [ ] Every fact on screen and in the voice matches the claim table; counts match; comparisons controlled or caveated.

## 2. Speech hygiene

```bash
python3 scripts/words_qa.py final.mp4 --script script.txt --out words.json
```

- [ ] Every flagged repeat or stutter listened to, trimmed if real.
- [ ] Every script difference listened to (speech recognition mishears names, brands and numbers).
- [ ] Dead pauses shortened, natural pauses kept; re-run after fixing (the isolated voice track is more reliable under music).

## 3. Captions and on-screen text

- [ ] Captions match the voice word for word, sit in the safe zones, meet contrast, land within about 2 frames.
- [ ] Every caption, label and doodle note proofread, mid-animation and finished.
- [ ] Counters and numbers land on the correct final value and hold long enough to read.

- [ ] For embedded or instructional media, verify the actual selectable caption track in the target player when supported. Include speaker changes and meaningful sound cues; provide a transcript or description when the content requires it.

## 4. Visuals

- [ ] Automated export QA on the encoded file (`python3 scripts/qa_export.py final.mp4`); record every PASS/FAIL number.
- [ ] Evidence pack built (`python3 scripts/review_evidence.py final.mp4 --out qa/review`) and reviewed with [visual-review.md](visual-review.md).
- [ ] Contact sheet reviewed (`scripts/contact_sheet.sh final.mp4 sheet.jpg 1`), plus stills at each cut and transition.
- [ ] Backgrounds sharp; whips are smooth horizontal smears on stills at start, middle and end, never ghost copies.
- [ ] Doodles timed to their words, clear of faces, captions and UI text, readable on light and dark scenes; at most one or two at a time.
- [ ] Check all four corners and edges for stray overlays; never remove required provider provenance.
- [ ] Colour consistent between shots; skin tones natural; playback at natural speed.
- [ ] Realism across motion: material grain stays attached to geometry, contact shadows follow contact, lighting and reflections remain coherent, depth changes match parallax, and objects reveal naturally from behind other objects. Inspect moving edges and the frames before and after a turn or crossing; a sharp still does not establish temporal quality.
- [ ] Design treatment: remove piled-up generic pills, arrows, glows, repeated cards, decorative labels and gratuitous motion; retain the intended palette and any functional visual cues. Check a full-frame preview and actual playback rather than judging individual assets in isolation.
- [ ] First and last frames intended; no black or frozen frames; nothing cut off on the last frame.

## 5. Sound

- [ ] About -14 LUFS integrated, true peak at or below -1 dBTP, measured on the encoded file (`scripts/loudness_check.sh` or the loudness rows from `scripts/qa_export.py`).
- [ ] Music and effects under the voice; no effect masks a word; the ending fades cleanly.
- [ ] Every music and sound licence recorded.
- [ ] Listen to the encoded master on representative stereo and mono or a phone if available; mark unverified playback honestly.

## 6. Deliverables

- [ ] Master and review copy match the export table in ffmpeg-recipes.md (check with ffprobe).
- [ ] Thumbnail and post copy follow thumbnails-and-post-copy.md and the human-voice cleanup.
- [ ] Rights, labels and credits in place; nothing uploaded, posted or scheduled.

Keep with the delivery: the export QA report, the evidence pack, the contact sheet, key stills (transitions, doodles, corners), the speech report, the loudness reading, ffprobe output for both exports, and a short list of what was checked and what is still open.

## Synthetic example: annotate a floor plan without hiding it

- 0-2 s: "These labels hide the plan." Show the real collisions. Alternatives: open on the clean result, or ask "Can you read the door tags?"
- 2-11 s: one setting change in the same view, with the untouched plan still visible.
- 11-19 s: matched views at the same zoom; annotate two labels that no longer collide.
- 19-22 s: "Save this check for your next sheet review."

## Evaluation cases

1. **An 80% speed claim with no baseline:** drop or defer the figure; specify the matched, timed comparison it needs.
2. **A generated walkthrough moves a doorway:** flag the timecodes and replace with source-faithful footage, or omit the shot.
3. **Only frames and a transcript checked:** report exactly that; audio, mix and sync stay Not verified.
4. **Captions over dimensions, plus uncleared music:** reflow the captions, replace or clear the audio, retest the final file.
5. **A front-loaded logo and no ending:** open on the actual problem or result and add a visible payoff.
6. **A clip with a provider's watermark:** replace it with a clean export or other footage; don't paint the mark out.
