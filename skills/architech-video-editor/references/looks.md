# Looks

Pick one look per video and keep it from the first frame to the cover. Colour values and type families for Monograph and Grid are in the house rules (section 4).

## Doodle (default for narrated reels)

Sharp footage with hand-drawn white-pen notes over it, clean kinetic captions, and a lively but natural pace. The full style is in [doodle-style-guide.md](doodle-style-guide.md); captions use the clean kinetic style in [captions.md](captions.md).

## Monograph (architecture and design work)

- **Rhythm:** paper beats alternate with night beats; each beat is wholly one or the other.
- **Film framing:** the film full-width in a paper or night band with square corners, like an image on a project page.
- **Headings:** serif, one line, the emphasised second phrase in italic.
- **Fact sheet:** two or three small uppercase labels with values, split by stone hairlines.
- **Captions:** `captions_ass.py --look monograph` on night, `--look monograph-paper` on paper; progress line at the top in brass, 2 px.
- **Pacing:** calm; see the architecture pacing in transitions-and-motion.md.
- **Never:** green, coloured tiles, gradients, shadows, rounded cards, glow.

## Grid (technology explainers)

- **Stage:** a dark field with a faint 60 px drafting grid, a soft green glow behind the subject and a gentle vignette. Nothing brighter than the subject.
- **Diagrams:** labelled tiles and arrows that build one element at a time, on the word that names it, then hold at least 1.5 s.
- **Captions:** `captions_ass.py --look grid`; progress line in mint.
- **Never:** stock particles, lens flares, more than one accent.

## Shared

- Logo on the first or last beat only, small, with clear space.
- Draw each coded frame as a pure function of time so renders are reproducible.
