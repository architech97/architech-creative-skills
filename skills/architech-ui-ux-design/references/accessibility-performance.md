# Accessibility and performance

Design quality includes being usable by everyone and loading quickly. Check these on every audit and before every PR.

## Accessibility

### Structure
- One `h1` per page; headings in order without skipping levels.
- Landmarks: `header`, `nav`, `main`, `footer`.
- `lang` set on `<html>`.
- Page `<title>` describes the page.

### Colour and contrast
- Thresholds in the house rules (large text means 24 px, or 19 px bold); they apply to text, meaningful icons, component boundaries and focus indicators.
- Don't rely on colour alone to show state.

### Keyboard and focus
- Every interactive element is reachable with Tab in a logical order.
- `:focus-visible` is clearly visible on every control, and appears instantly.
- Skip link to main content.
- Menus, dialogs and lightboxes: focus moves in, is trapped while open, closes with Escape, and returns to the trigger.
- No keyboard traps in demos, carousels or 3D viewers.

### Targets and input
- Touch targets at least 44 × 44 px (buttons in `DESIGN.md` may be larger).
- Hover-only information is also available on focus and tap.

### Images and media
- Meaningful `alt` text for informative images; `alt=""` for decorative ones.
- Product dialog screenshots have alt text that says what the dialog does.
- Video has captions or a transcript where it carries speech; no autoplay with sound.
- Don't bake essential text into images.

### Motion
- `prefers-reduced-motion: reduce` disables non-essential animation and shows the finished layout.
- Nothing flashes more than three times per second.
- Auto-advancing sliders have a pause control.

### Forms
- Every field has a visible label.
- Errors are text, linked to the field, and say how to fix it.

### Testing
- Keyboard-only pass through each changed page.
- Automated check (for example axe or Lighthouse accessibility) plus manual review; automated tools catch only part of the issues.
- Zoom to 200% and check that content reflows without loss.

## Performance

### Images
- Serve modern formats (AVIF/WebP) with fallbacks, and responsive `srcset`/`sizes`.
- Set `width` and `height` (or `aspect-ratio`) to prevent layout shift.
- Lazy-load below-the-fold images (`loading="lazy"`); the hero image loads eagerly, optionally with `fetchpriority="high"`.
- Don't ship images much larger than their displayed size.

### Fonts
- Self-host fonts; subset to the characters used.
- Preload only the critical display and body files.
- `font-display: swap` with metric-matched fallbacks so text doesn't jump.

### JavaScript and animation
- Load animation libraries only on pages that use them; code-split heavy features (3D viewers, demos).
- Lazy-load 3D models and canvases; show a poster image first.
- Pause animation loops and video when offscreen.
- Avoid long tasks on load; defer non-critical scripts.

### Layout and CSS
- Avoid layout thrash from reading and writing layout in the same frame.
- Use `overflow-x: clip` rather than hiding overflow in ways that break sticky positioning; never size with `100vw` where scrollbars cause overflow.

### Targets (Core Web Vitals, 75th percentile)
| Metric | Good |
|---|---|
| Largest Contentful Paint (LCP) | ≤ 2.5 s |
| Interaction to Next Paint (INP) | ≤ 200 ms |
| Cumulative Layout Shift (CLS) | ≤ 0.1 |

Measure on mobile emulation with throttling, and report before and after for changes that affect loading.

### Privacy
- Don't add analytics, tracking, chat widgets, third-party forms, fonts or embeds the project doesn't already use without the owner's approval.
