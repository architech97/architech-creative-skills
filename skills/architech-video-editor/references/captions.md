# Captions

Captions carry the narration for viewers watching muted, so they must be exact, readable and in sync.

## Rules
- **Text = the locked script, word for word.** Never use raw speech-recognition text on screen: ASR mishears names, brands and numbers. Use the script-aligned `words` list from `scripts/words_qa.py --script`, and fix number formatting on purpose ("19,000" vs "nineteen thousand") to match the brand style.
- **Groups of 2–4 words.** Break at punctuation. Each group appears on its first word (about 0.05 s early) and changes on the next group's first word.
- **Highlight the word being spoken** and/or key words (numbers, the product name, contrast words like "no" or "free") in one accent colour.
- **Proofread every caption**, including partially animated frames (a type-on effect can look like a misspelling mid-way; check the finished state and that it finishes before the group changes).

## Placement and safe zones (1080x1920)
- Default band: lower-middle, centred around y ≈ 1240–1560.
- Keep clear of platform UI: nothing important in the bottom ~20 % (captions, username, buttons), the top ~12 %, or the right ~12 % (action buttons).
- Keep within the middle ~80 % of the width.
- Treat these as a starting guide and confirm them in the destination's own preview.
- Keep captions off dimensions and other essential evidence.
- Never cover the speaker's face or mouth, product screens being demonstrated, or doodles.

## Look
| Style | Use | Spec |
|---|---|---|
| Clean kinetic | Default explainers | Bold sans (e.g. Montserrat ExtraBold, Poppins Bold), 60–72 px, white, 4–6 px dark outline or soft shadow, word-by-word pop (scale 88 % → 100 % in ~90 ms) |
| Big hook line | First 1–3 s | Condensed display sans (e.g. Anton), 120–200 px, one accent word, mask-reveal or slam with slight overshoot |
| Slanted highlight | Screen-scroll / dev-tool format | Bold italic all-caps sans, white with yellow key words, tight black box sheared to match the slant, hard-cut phrase changes, no fades |
| Serif accent | Brand moments | Italic serif for one or two words inside a sans caption, matching the brand |
| Monograph band | Architecture and design work | Sans medium on a night or paper band, accent word in brass or brass-ink, no outline |

- Minimum ~48 px at 1080 wide. Contrast as in the house rules; add an outline, shadow or translucent box when the background changes.
- Maximum 2 lines per group.
- Hide captions while a full-frame text card says the same words, to avoid doubling.

## Sync tolerance
Captions should land within about 2 frames (at 30 fps, ~67 ms) of the spoken word. Check a few groups on stills at the word start times from `words.json`.

## ASS workflow
```bash
python3 scripts/words_qa.py voice.wav --script script.txt --out words.json
python3 scripts/captions_ass.py words.json captions.ass --per 3 --y 1400 --emphasis "free" --look clean
ffmpeg -i cut.mp4 -vf "ass=captions.ass" -c:a copy captioned.mp4
```
`captions_ass.py` writes one event per spoken word, recolours the active word, pops each new group in, and breaks groups at punctuation. `--look monograph | monograph-paper | grid` switches to the house colours and `--band` puts an opaque box behind each group. For richer animation (per-letter reveals, stickers that follow a face), build captions in Remotion with its captions utilities, using the same `words.json`.

## Remotion notes
- Load `words.json` and map seconds to frames with `Math.round(t * fps)`.
- Use `@remotion/captions` helpers to page tokens into groups if you prefer; still drive the text from the locked script.
