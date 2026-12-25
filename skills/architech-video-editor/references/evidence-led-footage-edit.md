# Evidence-led editing of supplied footage

For a folder of real takes, screen recordings or walkthroughs, first choose whether speech, visible action or an existing music/shot beat controls the story. Narration-first applies to narrated work; a silent architectural tour or a music-led cut must be explicitly requested or approved. Do not invent a transcript for it.

## Source index and decisions

- Preserve original files and record source ID, duration, timebase, rights, orientation, audio streams and model or screen revision. Extract review proxies when needed; never confuse proxy offsets with source timestamps.
- For speech, generate or ingest word-aligned timestamps with speaker labels where relevant. Spot-check speaker turns, names and technical terms against the audio. Index visual-only takes by actual events and viewpoint. A text-only transcript cannot establish visual continuity.
- Read a compact phrase/shot index first. For ambiguous retakes, overlaps and cuts, inspect a synchronized filmstrip and audio waveform around the candidate region, at enough resolution to see the claimed event. Keep source in/out and timeline in/out separate.
- Build a provisional edit decision list (EDL) with source ID, in/out, timeline start/end, role and reason. Use one timeline clock, rational frame rate, and explicit audio crossfade or room-tone decisions. Reject out-of-range trims, accidental picture gaps and overlap; planned transitions or audio overlaps must be named. Keep narration and music independently editable.
- Approve the strategy before optional generation or paid transcription. [Video Use](https://github.com/browser-use/video-use) documents such an indexed editing approach (MIT); its default Scribe integration needs a separate authorized API allowance. Use existing local transcription or supplied timestamps if suitable and do not assume subscription/API quotas are interchangeable.

## Cut gate and final playback

Review consecutive frames around EACH cut, plus the audio crossing it at actual playback speed. Check speech boundaries, abrupt background changes, duplicated frames, exposure jumps, clipped captions, action speed, room continuity, model landmarks and intelligibility. Playback the whole finished clip in the intended aspect; boundary stills, ASR and waveforms alone cannot verify sound or movement. Log exact failing timecodes and change only the affected span; rerender from the edit data, then rerun the checks. A quiet scene or static evidence hold may be intentional. Stop after the approved iteration budget; no blind resampling or regeneration.

For an original technical reel retain the raw demo as evidence, even when the edit uses a shorter excerpt. For a reference film, learn broad editing structure rather than copying distinctive footage, audio or graphics.

## Optional production board

The [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) project documents a live storyboard and scene approval checkpoints. A lightweight local equivalent can be a table with scene ID, script span, sourced or generated, asset status, approved take, quote, verified cost, rights, failed check, and next decision. Update it from actual job receipts. No additional production orchestrator or API account is required to use this method.
