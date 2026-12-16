---
name: architech-readme-demos
description: ArchiTECH README Demos. Make small, honest demo media for a repository README, docs page or release note - looping GIFs encoded with gifenc, animated SVG diagrams that respect reduced motion, before-and-after and process breakdowns, and posters - then check their size, timing, alt text and safety before they ship. Covers what to show, capture and trimming, palette and dithering choices, size budgets, how GitHub displays images and SVG, light and dark variants, and a tested encoder and checker. Use it whenever someone wants a demo GIF, an animated diagram, a hero graphic or a "see it in action" section for a repo or docs, even if they only say "make the README look alive".
---

# ArchiTECH README Demos

Show the thing working in a few seconds, at a size that loads on a phone, without pretending it does more than it does. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](../../shared/architech-house.md).

## Rules

1. **Real output only.** A demo shows what the code or skill actually produced. Mock-ups and illustrations are labelled as such in the caption or alt text.
2. **Small and short.** A GIF is 2-8 seconds and under 3 MB; a hero SVG under 100 KB. Bigger demos become a linked MP4 with a poster.
3. **Calm motion.** Animated SVG stops when the reader asks for reduced motion; GIFs loop gently with a short hold on the result.
4. **Words still work.** Every image has alt text that says what happens in it, and the README makes sense with images off.
5. **No secrets in frame.** Crop out paths, user names, tokens, emails and client material before encoding.
6. **Drafts only.** Commit to a branch and open a draft pull request; the owner merges.

## Workflow

1. **Choose the story.** One sentence: what the reader should believe after watching. Pick a format from [demo-gifs.md](references/demo-gifs.md) (result loop, before and after, step-through or process breakdown).
2. **Capture** a clean source (a screen recording, a Remotion or Manim render, or rendered frames) at the final aspect ratio. Trim to the action; start already moving and end on the result.
3. **Encode.** GIF with `scripts/frames_to_gif.mjs`; animated diagrams as SVG following [readme-motion.md](references/readme-motion.md).
4. **Check** every file with `scripts/check_readme_media.py`: size and length budgets, scripts or event handlers in SVG, reduced-motion support, and alt text in the Markdown that uses it.
5. **Look** at the README on a light and a dark theme, on a narrow window, and with reduced motion on.
6. **Hand off** with the verification record: each file, its size, its source, and what it shows.

## Scope

Demo media only. Making the source animation belongs to the Motion Graphics or Explainer Diagrams skill; page layout and copy to the UI/UX Design skill.
