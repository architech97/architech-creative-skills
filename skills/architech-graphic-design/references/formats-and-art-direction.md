# Formats, safe zones and art direction

## Formats

| Use | Size | Notes |
|---|---|---|
| Feed post (portrait) | 1080x1350 px | Keep key content in the central 1080x1080 for grid crops |
| Carousel slide | 1080x1350 px | Same grid on every slide; slide 1 is the hook, the last is the takeaway |
| Story, reel cover | 1080x1920 px | Keep the top 250 px and bottom 340 px clear of text |
| Landscape post or banner | 1920x1080 or 1200x628 px | Text inside the central 80% |
| Video thumbnail | 1280x720 px | Readable at 160 px wide; three words or fewer |
| A4 / A3 / A2 poster | 210x297 / 297x420 / 420x594 mm | 3 mm bleed, 5 mm inner safe margin, 300 ppi images |

`python3 scripts/layout_grid.py feed --out grid.svg` draws the grid and safe zones for any of these (`feed`, `story`, `landscape`, `thumbnail`, `a4`, `a3`, `a2`).

## Print basics

- Export PDF with bleed and crop marks; convert colours with the printer's profile, and proof an important colour on the real paper.
- Rich black for large areas, plain black for small text.
- Images at 300 ppi at final size; line art and type as vectors.

## Art direction for generated images

Write a brief before writing a prompt:

1. **Purpose:** where the image sits in the layout and what it must leave room for (for example, calm sky top left for the headline).
2. **Subject and scale:** what is in frame, with real sizes or a known object for scale.
3. **Light and lens:** time of day, light direction, lens length, camera height.
4. **Palette:** the brand roles, so the image belongs to the layout.
5. **Don'ts:** text in the image, logos, extra fingers, warped lines, plastic surfaces.
6. **Consistency:** for a series, fix the description, the reference image and the seed, and change one thing at a time.

Judge outputs at 100% and as a thumbnail inside the actual layout, not on their own. Label anything that could pass for a photograph of a real place or event.

## Pre-flight

- [ ] One message, readable as a thumbnail
- [ ] Every element on the grid; safe zones clear
- [ ] Every text pair passes the contrast check
- [ ] Spelling, dates, names, prices and numbers checked against the source
- [ ] Fonts and images licensed and listed
- [ ] Exports at the right size, colour space and file type
