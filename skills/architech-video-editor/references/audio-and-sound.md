# Audio and sound

## Voice first
- The narration is the lead. Everything else sits under it.
- Voice cleanup chain (adjust by ear):
  ```
  highpass=f=80,equalizer=f=250:t=q:w=1:g=-1.5,deesser=i=0.25,equalizer=f=6500:t=q:w=1.5:g=-1.5
  ```
- Normalise the voice to about −16 LUFS before mixing.

## Joins and pauses
- Put 30–40 ms fades (`afade`) at every voice cut to avoid clicks.
- Joining takes: 10 ms crossfade at each join.
- Long silences (> ~0.45 s) inside or between sentences: shorten to ~0.35–0.4 s, keeping a natural breath. Do not remove all pauses; speech needs rhythm.
- Repeated or stuttered words: cut the duplicate, not the good one. Use word timestamps to find exact boundaries, cut in the silence or lowest-energy point next to the word, and crossfade.

## Fix slips in the edit
Generation credits are limited. If a generated avatar clip has a mispronounced word, a repeated word or a bad line ending:
1. Prefer trimming or covering: cut the bad audio and lay B-roll, a screen recording or a cutaway over the join, keeping the voice continuous.
2. Or replace just that phrase's audio with a clean take from the approved voice, covered by other picture, and match level and tone.
3. Regenerate only if the edit cannot hide it, and only with the creator's agreement if credits are involved.

## Music bed
- Instrumental only, matching the mood (e.g. clean minimal tech, soft electronic, warm acoustic).
- About 12–15 % of full level under speech (roughly −16 to −20 dB relative), rising to ~25–30 % on the end card.
- Sidechain-duck the music with the voice:
  ```
  [music][voice]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[ducked]
  ```
- Let the music build into a reveal and drop or lift on it if the story has a turn.

## Sound effects
| Moment | Sound |
|---|---|
| Transition | whoosh / swoosh |
| Slam, impact, punch | hit, sub boom |
| Label, chip, icon appears | pop |
| Counter, odometer, stopwatch | ticks |
| Reveal | riser into it, sparkle after |
| Doodle drawing | soft pen scribble |
| Click, key press | click |
| Error / freeze | glitch, error tone |

- Place SFX on the word or animation frame they support, using word timestamps.
- Keep SFX around −10 to −15 dB relative, ducked under the voice.
- Synthesised SFX or CC0 libraries avoid licence problems.

## Licensing
- Use only music and sounds you made, CC0/public domain, or properly licensed for the platform and monetisation.
- Avoid "non-commercial" (NC) and "no derivatives" (ND) licences for edited social videos.
- Record each asset's source URL and licence next to the project; add required credits to the post description.
- [Openverse](https://openverse.org/) can search openly licensed audio; re-check the licence on the source page.

## Loudness
- Target **about −14 LUFS integrated**, true peak **≤ −1 dBTP** (use −1.5 dBTP in the normaliser to leave headroom for AAC encoding).
- Two-pass loudnorm on the final mix:
  ```bash
  scripts/loudnorm_2pass.sh mix.mp4 mix_norm.mp4
  scripts/loudness_check.sh mix_norm.mp4
  ```
- Measure the **encoded** delivery files, not just the WAV mix; AAC can raise peaks slightly.
- Fade the mix out over the last ~0.4 s so the ending doesn't clip.
