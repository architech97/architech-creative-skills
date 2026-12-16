# Motion in a README

## How GitHub shows images

- Images in a README are proxied and shown as images. An SVG is displayed through an `<img>`, so scripts never run, and external images, fonts and links inside the SVG do not load. Embed shapes as paths and keep text as outlines or common system fonts.
- CSS animation (`@keyframes`) and SMIL (`<animate>`) inside the SVG do play. That is how a README graphic can move without a GIF.
- `<picture>` with `prefers-color-scheme` sources gives light and dark versions; always set the `<img>` fallback.
- `<details>` folds long sections; keep the first screen short.

## Animated SVG rules

1. Put the animation in a `<style>` block inside the SVG, and wrap it so it stops for reduced motion:

   ```css
   @media (prefers-reduced-motion: reduce) {
     * { animation: none !important; }
   }
   ```

   Design the still state (what shows with animation off) to be the finished picture, not a blank frame.
2. Draw lines on with `stroke-dasharray` and `stroke-dashoffset`, the same trick the Motion Graphics skill uses on video.
3. Loop slowly (6-12 s cycles) with a long hold on the finished state. Nothing flashes more than three times a second.
4. No `<script>`, no `on…` event attributes, no external `href`. The checker fails any of these.
5. Give the root `<svg>` a `role="img"` and a `<title>`, and repeat the description in the Markdown alt text.
6. Keep one accent colour, matching the house palette, and test it on both themes.

## Video instead

For anything longer than about 8 seconds or with sound, upload an MP4 to the repository's issue or release attachments, or link to the hosted video, and show a poster image that links to it. Note the length and whether it has sound in the caption.

## Before pushing

- `scripts/check_readme_media.py` passes on the repository.
- The README reads correctly with images off (alt text only).
- The page looks right on light and dark themes, at a narrow width, and with reduced motion on.
