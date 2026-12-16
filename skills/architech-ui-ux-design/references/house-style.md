# Monograph house style for the web

A quiet architectural monograph on screen. Colour tokens and font families are in the house rules (section 4); this file adds space, type scale and components.

## Tokens

```css
:root {
  --s-1: 8px; --s-2: 16px; --s-3: 24px; --s-4: 40px;
  --s-5: 64px; --s-6: 104px; --s-7: 168px;
  --gut: clamp(16px, 3.6vw, 64px);
  --edge: 1520px;   /* home page max width */
  --page: 1400px;   /* project page max width */
  --t-reveal: 600ms; --t-ui: 160ms;
  --ease: cubic-bezier(.2, .7, .2, 1);
}
@media (max-width: 860px) { :root { --s-6: 64px; } }
@media (prefers-reduced-motion: reduce) { :root { --t-reveal: 0ms; --t-ui: 0ms; } }
```

Every margin and gap comes from the scale; every animation uses the motion tokens.

## Type scale

| Role | Setting |
|---|---|
| Hero heading | serif 500, `clamp(2.9rem, 5.9vw, 6.6rem) / .93`, `letter-spacing: -.035em` |
| Section heading | serif 500, `clamp(2.5rem, 5.4vw, 5.2rem) / .98`, `letter-spacing: -.03em` |
| Body | sans 300, `1.0625rem / 1.6`, up to 70ch |
| Lead paragraph | sans 300, `clamp(1.05rem, 1.3vw, 1.25rem)`, `--ink-2`, 34-52ch |
| Navigation and UI | sans 500, 12-14px, tracking `.035em`, sentence case |
| Small labels | sans 500, uppercase, wide tracking, sparingly |

Headings use `text-wrap: balance`.

## Components

- **Header:** a floating rounded bar (about 30px radius), translucent paper with backdrop blur, the only element with a soft shadow. The current page gets a 2px brass underline. Contact is a plain link, not a pill button.
- **Buttons:** rectangular, square corners, at least 48px tall, `0 24px` padding, 1px ink border, sans 500 at 1rem. Solid: ink fill, paper text, hover to brass-ink. Line: transparent, hover fills with ink. One solid button per view at most.
- **Project card:** a large image, a serif title, a small "kind, place" line; the whole card is the link, secondary links sit under it.
- **Fact sheet** (`<dl>`): small labels in muted ink, sentence case; regular values; stone hairlines between rows.
- **Images:** full-bleed or on the grid, square or 3px corners, a short caption in small sans when needed.
- **Night band:** a full-width dark section for About, a showcase or the footer.
- **Footer:** a quiet contact block, short link columns, fine print naming the author and labelling AI-finished images.
- **Back to top:** a small square button fixed bottom-right.

Depth is flat: it comes from light and dark sections and from the pictures. Only chrome (header, menu) is rounded or shadowed.
