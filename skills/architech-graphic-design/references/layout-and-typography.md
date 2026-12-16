# Layout and typography

## Grids that work

| Format | Margin | Columns | Gutter | Baseline |
|---|---|---|---|---|
| Feed post 1080x1350 | 72 px | 6 | 24 px | 12 px |
| Story or reel cover 1080x1920 | 72 px, plus platform zones | 4 | 24 px | 12 px |
| Landscape slide or banner 1920x1080 | 96 px | 12 | 24 px | 12 px |
| A3 or A2 poster | 6% of the short side | 6 | 4 mm (A3) / 6 mm (A2) | 1/40 of the height |

Align text to the baseline, images to column edges, and keep one generous empty area: space is what makes a poster look expensive.

## Hierarchy

- **Headline** fills about a third of the width at a distance of three metres (posters) or a thumb's width (feed). Short: 3-7 words.
- **Support** one line, about 40% of the headline size.
- **Detail** (date, place, credit) the smallest size, grouped in one block, never scattered.
- Squint test: blur your eyes; the headline must still be first, the image second, details last.

## Type

- Two families at most: one display face for headlines, one text face for everything else. A serif display with a geometric sans text is the house pairing.
- Build sizes from a modular scale (ratio 1.25 for dense layouts, 1.333 or 1.5 for posters). `palette_check.py --scale 16 1.333` prints the steps.
- Tracking: tighten large headlines by 1-3%, loosen small capitals by 5-10%.
- Line length 45-75 characters for body text; line height 1.4-1.6 for text, 1.0-1.15 for headlines.
- No faux bold or italic, no stretched type, no more than one weight change inside a headline.

## Icons and illustration

- Draw icons on one grid (24 px with a 2 px live-area inset is common), with one stroke weight and one corner radius across the set.
- Test every icon at 16 px; if two icons look alike there, redraw one.
- Illustrations share a palette and line weight with the icons, so a set reads as one family.

## Common faults

| Fault | Fix |
|---|---|
| Three things compete for attention | Pick one; shrink or move the others |
| Text over a busy photo | Move text to a calm area, crop, or add a solid band (not a gradient) |
| Centred everything | Pick one edge and align to it |
| Too many sizes | Snap every size to the scale |
| Logo shouting | Logo is a signature: small, bottom corner, clear space respected |
