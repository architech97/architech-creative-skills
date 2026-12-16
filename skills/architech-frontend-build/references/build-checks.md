# Build checks before the draft pull request

Run `node scripts/design_qa.mjs <url>` first; it covers the measurable items below (contrast, targets, overflow, type sizes, line length, placeholder text) at phone and desktop widths. The rest needs eyes.

## Match the design

- [ ] Screenshots at 375, 768 and 1280 px placed beside the design; spacing, type sizes and alignment match within a few pixels.
- [ ] No text overflow or awkward wraps with real content and the longest strings.
- [ ] Images cropped as designed, with `width` and `height` set so nothing shifts while loading.

## Accessibility

- [ ] Keyboard only: every control reachable in a logical order, focus always visible, no traps; Escape closes dialogs.
- [ ] One `h1`, headings in order, landmarks (`header`, `nav`, `main`, `footer`), a skip link.
- [ ] Form fields have visible labels; errors in words and announced.
- [ ] Contrast checked from tokens (generator passes) and spot-checked on images with text over them.
- [ ] `prefers-reduced-motion` removes or shortens all non-essential motion.
- [ ] Screen-reader spot check of the main flow (VoiceOver or NVDA).

## Performance

- [ ] LCP under 2.5 s and CLS under 0.1 on a throttled mid-range phone profile.
- [ ] Hero image in a modern format at the displayed size, preloaded; others lazy-loaded.
- [ ] Fonts: self-hosted, subset, `font-display: swap`, at most two families.
- [ ] JavaScript only where it earns its place; no animation library for a hover.

## Code

- [ ] No hard-coded colours, sizes or durations outside the token file.
- [ ] No console errors or warnings; lint and type checks pass.
- [ ] The pull request is a draft with screenshots, the numbers, and anything not verified listed as such.
