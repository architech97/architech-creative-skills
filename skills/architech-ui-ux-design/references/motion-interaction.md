# Motion and interaction

Motion should explain something: where content came from, what changed, what is next. Decoration that loops or drifts is the first thing that makes a site feel generated.

## Principles

1. **Purpose first.** Before adding motion, write what it communicates. If the answer is "it looks cool", it needs a reason tied to the content (for example revealing a drawing, moving from plan to render, showing a tool's before and after).
2. **Quiet by default.** Hovers are quick colour or surface changes. Presses are a tiny scale down. Menus fade and rise a few pixels from where they open.
3. **One system.** One or two easing curves and a small set of durations, stored as tokens (for example `--t-ui`, `--t-reveal`, `--t-scene`) so reduced motion can switch them all off.
4. **Animate cheap properties.** Use `transform` and `opacity` (and `clip-path` for shaped reveals). Never animate `width`, `height`, `top`, `left`, margins or large blurs. Never use `transition: all`.
5. **No idle loops.** No pulsing, pinging, shimmering, breathing glows, floating elements or parallax without a reason. Nothing bounces.
6. **One entrance at most** on load: a short fade and rise of the main content with a small stagger. Not every card flying in from a different side.
7. **Content is visible without motion.** With JavaScript off, reduced motion on, or on small screens, the finished layout shows.
8. **Don't block the user.** Scroll is never hijacked; pinned sections are short; nothing traps the scroll.

## Timing guide

| Kind | Duration | Notes |
|---|---|---|
| Hover, focus, press feedback | 120–200 ms | Colour, surface, border |
| Menus, tooltips, small panels | 180–280 ms | Fade plus a few px rise |
| Section reveals on scroll | 400–700 ms | Once, small distance (8–24 px) |
| Scene or section transitions | 600–1200 ms | Shaped reveals, crossfades between states |

Use ease-out for entrances and feedback. For scroll-scrubbed animation, `linear` is correct because scroll position maps directly to progress.

Tactile feedback stays small. A press may scale a control by a few percent and return; a hover may change colour or surface. Do not bounce a card, overshoot a menu, or animate a keyboard shortcut. If a motion does not explain origin, change or next step, remove it.

## Choosing a tool

| Job | Tool |
|---|---|
| Simple hover, focus, open/close | CSS transitions |
| Scroll reveals, pinned sequences, timelines, SVG line drawing, text splits | [GSAP](https://gsap.com/docs/v3/) with ScrollTrigger (plugins such as SplitText and DrawSVG are free) |
| React component enter/exit and layout animation | Motion (`motion/react`) or GSAP with `useGSAP` |
| Smooth scrolling feel | [Lenis](https://github.com/darkroomengineering/lenis) or native scroll; optional |
| 3D hero or model viewer | Three.js; one canvas, capped pixel ratio, poster fallback |

Use the simplest tool that does the job. Don't add a library for one fade.

## GSAP and scroll patterns

- **Reveal on enter:** `ScrollTrigger` with `start: "top 85%"`, `once: true`, animating opacity and a small `y`.
- **Pinned chapter:** pin a section for a short distance while steps or images change in sequence. Keep the pin short (about 1–2 viewport heights) and provide a static stacked version on mobile.
- **Scrubbed sequence:** tie a timeline to scroll progress (`scrub`) for plan-to-render or drawing-to-model transitions. Keep it reversible and never required to read the content.
- **Cleanup:** in React, scope animations with `gsap.context()` or `useGSAP` and revert on unmount. Call `ScrollTrigger.refresh()` after images or fonts load.
- **Reduced motion:** wrap motion in `gsap.matchMedia()` with `(prefers-reduced-motion: no-preference)`, or check `matchMedia` before creating timelines.

```js
const mm = gsap.matchMedia();
mm.add("(prefers-reduced-motion: no-preference)", () => {
  gsap.utils.toArray("[data-reveal]").forEach((el) => {
    gsap.from(el, {
      opacity: 0, y: 16, duration: 0.6, ease: "power2.out",
      scrollTrigger: { trigger: el, start: "top 85%", once: true },
    });
  });
});
```

## Smooth scroll (Lenis)

- Optional. Add it only if the owner wants the feel, and keep native scrolling behaviour: keyboard, anchor links, find-in-page and scroll restoration must still work.
- Drive Lenis from GSAP's ticker and call `ScrollTrigger.update` on Lenis scroll so pinned sections stay in sync.
- Disable it under reduced motion and on touch devices if it feels laggy.

## Scene and section transitions

Transitions between sections or states should feel like turning a page in a monograph, not like a slideshow effect demo.

- **Crossfade between states** of the same subject (drawing ↔ render, before ↔ after) with a labelled control.
- **Shaped reveals** with `clip-path` (a wipe, an inset rectangle opening, a polygon) can mark a change of chapter. Study the clip-path transitions, scroll-triggered reveals and video transitions in [adrianhajdin/award-winning-website](https://github.com/adrianhajdin/award-winning-website) (GSAP, React) for technique. Its design belongs to the site it recreates; borrow the technique, not the look.
- **Line drawing:** SVG paths drawn with `stroke-dasharray`/`stroke-dashoffset` or DrawSVG suit architectural drawings and plans.
- **Keep backgrounds sharp.** Avoid heavy blur or dolly-zoom smears on images.
- **Transitions never hide content** from keyboard users or from reduced-motion users; the end state is always reachable.

## Line-drawing accents (Hairline-style)

Isometric line figures that respond to the pointer can add a quiet, crafted accent to product or process sections. [Hairline](https://github.com/lucasmarkes/hairline) (MIT) provides ready figures and ten rules for drawing new ones. Principles worth keeping:

- Hit areas use the rest pose, so the figure doesn't flicker as parts move.
- Motion spreads outward from the pointer with a short stagger.
- Movement is clamped, and the figure stays composed at its extremes.
- The stroke is the only highlight; no fills, glows or shadows.
- The rest pose is designed, not a flat grid.
- Construction stays honest: near parts hide far lines.
- Loops sleep when offscreen; reduced motion lands instantly.

Use them sparingly, in the brand's ink and accent, and never where they compete with real product dialogs or portfolio images. On touch devices they should show their rest pose.

## Interactive states

Every interactive element has: default, hover, focus-visible, active, disabled (where relevant) and, for toggles and tabs, selected. States stay inside the palette. See [accessibility-performance.md](accessibility-performance.md).

## Motion review checklist

- [ ] Each animation has a stated purpose
- [ ] Only transform, opacity or clip-path animate; no `transition: all`
- [ ] Durations and easings come from tokens
- [ ] No idle loops, bounce or parallax without reason
- [ ] Reduced motion shows the complete, static page
- [ ] Mobile: pins and scrubs simplified or removed; no scroll traps
- [ ] Scroll, keyboard and anchor navigation still work
- [ ] Offscreen animation stops
- [ ] Checked by recording or stepping through frames, not only by reading code

## Interruption test for drawers, disclosures and reveals

- Open and close at rest, then close mid-open and reopen mid-close. The last input wins and the control never becomes inert while a timer runs.
- Start the same flow with keyboard only. Escape, focus return, scroll unlock and the accessibility state must follow the actual visible state, not the timer.
- Repeat at a touch width and with reduced motion. Use an immediate state switch if animation adds no information. On a suspected stutter, record one trace and identify layout, paint or expensive assets before changing easing or adding a library.
