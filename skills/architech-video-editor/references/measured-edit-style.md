# Measured editing style from approved examples

Use this when a creator needs a repeatable edit, rather than another preset. A style is a set of decisions supported by examples, not a claim that a model was trained. Start with the owner's approved releases and explicit rejections. Rights-cleared references may inspire general craft choices; never reconstruct somebody else's distinctive edit, narration, footage or soundtrack.

## Build the profile

1. Separate architectural films, product demonstrations, and narrative reels. A median cut length from one format is not a target for the others.
2. Watch each available master through at normal playback speed. Note the export identifier, exact duration and frame rate, whether it is approved or merely a reference, and any review notes. Keep rejected versions separate as counterexamples. If you cannot watch or hear a file, mark the inaccessible part unverified.
3. Annotate contiguous picture beats in `examples/style-observations.json` format. Record the actual cut times, caption word counts where observed, and motion category. A dissolve is one boundary with an explicit overlap in the editor's record; annotate its chosen cut point once. Null caption counts mean unknown, not zero. Extract loudness independently from the real audio; do not infer it from captions.
4. Run `python3 scripts/measure_edit_style.py examples/style-observations.json`. The helper verifies time ranges and summarizes the annotated approved sample. It does not inspect or analyze video and cannot learn identity, quality or taste by itself. Include sample size and spread, not just the median.
5. Choose a small profile of ranges and qualitative rules. Explain which decisions came from measurement and which are artistic choices. Keep exceptions by content type and ask the owner to approve the style before treating it as persistent.

## Apply and revise

- Make a timed storyboard using the existing timing clock, then a short moving proof containing an entrance, a decisive visual event and a readable hold. Compare to the chosen profile at the actual delivery aspect ratio.
- Mark every transition as a cut, a matched action, a documented same-camera comparison or a deliberately different angle. Rendering a whole sequence to test one transition wastes time; repair the affected interval and adjacent handles first.
- Record revision feedback in two columns: exact clip/timecode and the proposed edit. A one-off pacing instruction is not automatically a reusable rule. Record permanent preferences only when approved.
- Reopen the complete master. Inspect caption fit, continuity, audio intelligibility and the actual player; automated statistics cannot substitute for playback. Retain the independent review and source evidence, then deliver a draft.

The supplied sample is synthetic annotation data. It is not evidence of a published film or a recommended universal pace.
