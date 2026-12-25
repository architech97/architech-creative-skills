# Build checks before the draft pull request

Run `node scripts/design_qa.mjs <url>` first; it covers the measurable items below (contrast, targets, overflow, type sizes, line length, placeholder text) at phone and desktop widths. Treat it as a first-load screen, not a conformance test: image-backed contrast, custom interaction and target spacing need separate checks.

## Match the design

- [ ] Screenshots at 375, 768 and 1280 px placed beside the design; spacing, type sizes and alignment match within a few pixels.
- [ ] No text overflow or awkward wraps with real content and the longest strings.
- [ ] Images cropped as designed, with `width` and `height` set so nothing shifts while loading.

- [ ] For paired visuals, test each endpoint and change states at phone and desktop sizes. Record the actual image selected by the browser, the frame size, and a fixed landmark across states. Check both sides of the layout breakpoint.
- [ ] If media causes a perceived jump, test with cache off: reserve the frame before the image loads, then check after decode and after the web font swaps. Report actual measured shift separately from visual crop changes.

## Accessibility

- [ ] Keyboard only: every control reachable in a logical order, focus always visible, no traps; Escape closes dialogs.
- [ ] Custom draggable controls also work with a click or tap; keyboard support alone does not prove a non-drag pointer path.
- [ ] One `h1`, headings in order, landmarks (`header`, `nav`, `main`, `footer`), a skip link.
- [ ] Form fields have visible labels; errors in words and announced.
- [ ] Contrast checked from tokens (generator passes) and spot-checked on images with text over them.
- [ ] `prefers-reduced-motion` removes or shortens all non-essential motion.
- [ ] Repeated controls: close while opening, then reopen while closing. Confirm the last action wins, focus returns to the trigger when closed, scroll unlocks and the reduced-motion path still works.
- [ ] Screen-reader spot check of the main flow (VoiceOver or NVDA).

## Performance

- [ ] LCP under 2.5 s and CLS under 0.1 on a throttled mid-range phone profile.
- [ ] Hero image in a modern format at the displayed size, preloaded; others lazy-loaded.
- [ ] Fonts: self-hosted, subset, `font-display: swap`, at most two families.
- [ ] JavaScript only where it earns its place; no animation library for a hover.
- [ ] No new helper, wrapper or dependency unless the approved design cannot be built without it. Keep validation, error handling and accessibility when cutting code.

## Code

- [ ] No hard-coded colours, sizes or durations outside the token file.
- [ ] No console errors or warnings; lint and type checks pass.
- [ ] The pull request is a draft with screenshots, the numbers, and anything not verified listed as such.

## Spatial viewer acceptance

- [ ] Before starting a viewer, identify the existing model revision, named locations and shared coordinate system. Match the plan locator to the actual camera pose; do not derive coordinates from a generated image.
- [ ] At each overview-to-room handoff, verify the first and last live frames against the fixed panorama. Test rapid destination switching and cancellation so an old selection never replaces the new one.
- [ ] Check that the location list still works with disabled WebGL, a failed panorama request and limited bandwidth. A fixed 360-degree image cannot support free movement; label that mode separately.
- [ ] Compare steady-state and transition frame times on the target device. Keep document scrolling functional outside the canvas, release old scene resources and provide an accessible control for returning to the overview.
- [ ] Record a visual capture in a real rendering browser; a text/DOM smoke test alone cannot check material appearance or spatial continuity.

## Optional Chrome DevTools diagnosis

[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) can record console, network and performance evidence from an approved test browser. Begin with the bundled QA checks; use a trace for the actual reproduced fault, not as a substitute for visual inspection. Record route, viewport, input sequence, cache and throttling. For stutter, examine main-thread work, animation timing and layout/paint; for a content jump, measure the actual shift and identify the responsible element. Re-run under matched conditions after the patch and check keyboard and reduced-motion behavior. Report any unavailable device or trace. Do not attach a personal browser profile or include authentication material in exported evidence.
