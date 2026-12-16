# Slide grammar

Eight slide types cover almost every deck. Same grid on every slide: 96 px margins on 1920x1080, a 12-column grid, the headline in the same place each time.

| Type | Layout | Use |
|---|---|---|
| **Title** | Project name large, one line of context, date | First slide |
| **Section** | Section number and a short title on the dark ground | Between parts of the argument |
| **Statement** | One headline sentence, centred vertically, nothing else | The argument, a turning point |
| **Image** | Full-bleed or 8 of 12 columns, headline above, a caption with what it is | Renders, photos, drawings |
| **Two-up** | Two images or an image and a list, side by side, one headline | Before and after, options |
| **Numbers** | Up to three large figures with short labels | Area, cost, time, results |
| **Quote** | A short quote with its source | Client or user voice |
| **Closing** | The decision or next step and a date | Last slide |

## Builder outline

```json
{
  "title": "Courtyard house: design review",
  "theme": "light",
  "slides": [
    {"type": "title", "title": "Courtyard house", "subtitle": "Design review, stage 2", "notes": "Thank them for the site visit."},
    {"type": "statement", "title": "The courtyard brings daylight to every room."},
    {"type": "image", "title": "Every room opens to the court", "image": "renders/court.png", "caption": "Visualisation from the stage 2 model"},
    {"type": "numbers", "title": "Smaller footprint, more garden", "items": [["182 m²", "gross internal area"], ["-8%", "cost against scheme A"], ["2", "build phases"]]},
    {"type": "two-up", "title": "Scheme B keeps the oak", "left": "Scheme A removes the tree to fit the garage.", "right": "Scheme B moves the garage and keeps it."},
    {"type": "section", "title": "Next steps", "number": "03"},
    {"type": "closing", "title": "Decision needed: approve scheme B by 30 January."}
  ]
}
```

`python3 scripts/build_deck.py outline.json --out deck.pptx` builds it. A missing image becomes a labelled placeholder rather than a failure, so the outline can be built before the renders are ready.

## Style

- Headline 44-56 px, body 28-32 px, captions 20-24 px; one display face, one text face.
- One accent: a thin rule under the headline or the key number, never large fills.
- Images never stretched; crop to the story. Captions say what the image is.
- Charts follow the data visualisation skill if you have it: takeaway as the headline, direct labels, source line.
- Builds (animations) only to reveal in speaking order; no spins or bounces.
