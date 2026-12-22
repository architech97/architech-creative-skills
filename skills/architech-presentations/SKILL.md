---
name: architech-presentations
description: ArchiTECH Presentations. Plan, write and build slide decks that make one argument - design reviews, client and competition pitches, portfolio talks, project updates, lectures and keynote-style launches - as editable PowerPoint, Google Slides-ready PPTX or HTML. Covers the storyline (one-sentence argument, three to five sections), headline-led slides, a small slide grammar, image-led layouts, charts and numbers, speaker notes, timing, accessibility and a pre-delivery check, with a tested builder that turns a JSON outline into a house-style 16:9 PPTX. Use it whenever someone wants a deck, slides, a pitch, a talk, a review presentation or "turn this into a presentation", even if they only send notes.
---

# ArchiTECH Presentations

A deck is an argument in pictures. Each slide says one thing in its headline, and the headlines read in order tell the whole story. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Argument first.** Write the deck's one-sentence argument and the headline of every slide before designing anything.
2. **Headlines are sentences.** "The courtyard brings daylight to every room", not "Daylight".
3. **One idea per slide.** If a slide needs two headlines, it is two slides.
4. **Show the work.** Real drawings, renders, photos and data, each labelled for what it is. Generated or concept images say so.
5. **Readable from the back.** Text at least 24 px on a 1920x1080 slide; no paragraphs on slides, they go in the speaker notes.
6. **Drafts only.** Decks are review drafts; nothing is sent or shared without the owner's yes.

## Workflow

1. **Brief.** Audience, the decision you want from them, the time slot, the room (screen, laptop, print), and the material available. Restate those as the house brief lock, with a default only where a guess would otherwise slip in, and wait before `build_deck.py`.
2. **Storyline.** Use [deck-narrative.md](references/deck-narrative.md): the argument, three to five sections, and a headline list. Read the headlines alone; fix the story there.
3. **Slide types.** Map each headline to a type from [slide-grammar.md](references/slide-grammar.md): title, section, statement, image, two-up, numbers, quote, closing.
4. **Choose the delivery format.** For a browser deck, use the [offline deck workflow](references/browser-decks.md); otherwise follow the editable slide route. **Build.** Write the outline as JSON and run `scripts/build_deck.py` for an editable PPTX in the house style, or follow the same grammar in your tool or in HTML.
5. **Notes and timing.** Speaker notes on every content slide; about one slide per minute for reviews, faster for image runs.
6. **Check.** Headlines tell the story alone; every number and name checked; images labelled; contrast and text size pass; reading order correct for screen readers; reopen in the agreed receiver and report which apps were actually checked. "Busy" or a colour complaint becomes one element or a hex, from the house feedback table, before a slide changes. A creative-director pass returns that list and does not write a second deck.
7. **Hand off** the deck, a PDF, the image and font list, and the verification record.

## Helper

| Script | What it does |
|---|---|
| `scripts/build_deck.py` | JSON outline in, 16:9 PPTX out (python-pptx): title, section, statement, image, two-up, numbers, quote and closing slides, with speaker notes and the house palette |
