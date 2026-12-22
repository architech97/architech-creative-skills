---
name: architech-graphic-design
description: ArchiTECH Graphic Design. Design posters, social graphics, carousels, covers, invitations, signage, brand marks and simple icon sets that read in one glance and hold up in print and on phones. Covers the one-message brief, format sizes and safe zones, layout grids, type pairing and scales, colour roles with contrast checks, logo and brand-sheet rules, icon grids, art direction for generated images, and a pre-flight check, with three tested helpers (a contrast and type-scale checker, a layout-grid generator, and a search over curated styles, palettes and open-licence font pairings). Use it whenever someone wants a poster, a social post or carousel, a cover, a flyer, a logo or brand sheet, an icon set, or "make this look designed", even if they only say "make a graphic".
---

# ArchiTECH Graphic Design

One message, seen in one glance, built on a grid. The test is the thumbnail: if it doesn't read at 20% size, it doesn't work. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **One message.** Every piece has one headline idea and at most one supporting line. Anything else moves to the caption or the back.
2. **Grid first.** Margins, columns and a baseline from [layout-and-typography.md](references/layout-and-typography.md) before any element is placed. Nothing sits "about there".
3. **Contrast is measured.** Every text and background pair passes WCAG AA, checked with `scripts/palette_check.py`, not by eye.
4. **Real assets, labelled.** Use the owner's photos, renders and drawings. Generated imagery follows the art-direction brief and is labelled where it could be mistaken for a photograph.
5. **Fonts and images you may use.** Open-licence or licensed fonts only; record every image source.
6. **Drafts only.** Deliver editable source plus exports for review; nothing is printed or posted without the owner's yes.

## Workflow

1. **Brief.** Audience, the single message, where it lives (feed, story, A2 poster, banner), deadline, and must-use assets. Write the headline before opening a canvas. If the message, the size or a must-use photo is missing, send the house brief lock and leave the canvas closed.
2. **Format.** Pick the size, bleed and safe zones from [formats-and-art-direction.md](references/formats-and-art-direction.md), then draw the grid with `scripts/layout_grid.py` and work on top of it.
3. **Hierarchy.** Three levels at most: headline, support, detail. Size steps from the type scale in `scripts/palette_check.py --scale`.
4. **Style, colour and type.** With no brand to follow, shortlist a style, a palette and a font pairing with `scripts/design_search.py "<mood> <subject>"` (curated data in `data/design-data.json`, contrast reported for every palette). Assign roles (ground, ink, accent) from [colour-and-brand.md](references/colour-and-brand.md); run the checker on every pair you use.
5. **Image.** Crop to the story, not the whole photo. For generated images, write the art-direction brief first.
6. **Marks and icons.** Logos, lockups and icon sets follow the brand rules in colour-and-brand.md, including the 16 px test.
7. **Pre-flight.** View at 100% and at thumbnail size, on light and dark, and print a proof at real size for anything physical. Check spelling, dates, names and every number against the source. A colour complaint comes back as a hex from the house feedback table. A creative-director pass on a poster is that list of values, and the file stays as drawn until the owner accepts an item.
8. **Hand off** editable source, exports (PNG for screens, PDF/X with bleed for print), the font and image list, and the verification record.

## Helpers

| Script | What it does |
|---|---|
| `scripts/palette_check.py` | Contrast ratio for every foreground and background pair with AA and AAA results, the nearest passing shade for failures, and a modular type scale |
| `scripts/design_search.py` | Searches 16 styles, 16 palettes and 15 open-licence font pairings by mood, subject or use; reports palette contrast and prints CSS variables for a chosen palette |
| `scripts/layout_grid.py` | Writes an SVG grid for a named format (margins, columns, gutters, baseline, platform safe zones) to place under a design |
