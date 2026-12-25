# Anti-"AI slop" audit

An audit finds what makes a page look generic, generated or off-brand, and proposes fixes. **An audit changes nothing.** A standalone audit ends with a report; no edits are implied.

> The nine craft passes below (spacing, colour, icons, copy, type, layout, details, visuals, motion) are adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They are rewritten here and extended with brand-conformance, content and honesty checks. Some of Unslop's general advice (for example against italics or uppercase labels) is treated as a default that yields to a locked brand.

## Procedure

1. **Gather the baseline.** Record the commit. Screenshot each page in scope at mobile (about 390 × 844) and desktop (about 1440 × 900), full page, after scrolling so lazy images load. Capture open menus, hover and focus states, and demo states.
2. **Read `DESIGN.md`.** Note the palette, accent, type rules, logo rules, colourways, section order and every owner decision.
3. **Look before reading code.** Judge the screenshots as a visitor would, then confirm in the source.
4. **Run the passes** below in order.
5. **Reconcile with the brand.** Drop any finding that would change a locked brand choice, and list it under "Considered and kept".
6. **Write the report** in the format below and stop.

## Pass 0 · Brand conformance

- Colours outside the tokens; a second accent; gradients.
- Fonts, weights, sizes or tracking that differ from the type rules.
- Wrong logo lockup or colourway, especially in the mobile header or footer.
- Spacing off the scale; inconsistent gutters.
- Components (buttons, cards, header, footer) that differ from their definitions.
- Section order changed without approval.
- Owner decisions undone.
- Voice and copy rules broken: banned phrases, tool names, labels.

## The nine craft passes

Finish each pass across the whole page before starting the next. Spacing comes first because rhythm changes how everything else reads; visuals and motion come last because they should fit a page that already works without them.

### 1 · Spacing
- Values sit on the spacing scale (or a 4 px grid). No one-off values like 13 px or 27 px unless they centre something exactly.
- Same thing, same size: equal row heights, equal card padding among siblings.
- Space shows grouping: tighter inside a group than between groups.
- Alignment: icons in one column, labels on one line, numbers aligned.
- Section padding is balanced above and below; no large dead band in the first screen.

### 2 · Colour
- One neutral ramp and one accent used rarely, where it marks something.
- Few text roles (primary, secondary, muted), not many near-identical tints.
- Contrast as in the house rules.
- Remove hue gradients, gradient text, coloured glows and shadows, blurred colour blobs, neon borders.
- Depth from surface steps and hairlines rather than shadows, unless `DESIGN.md` allows shadows.

### 3 · Icons
- No emoji used as icons or decoration.
- One icon set, one size, one stroke weight, coloured by the text role.
- Icon boxes share a width so labels align.
- Remove icons that add nothing.

### 4 · Copy
- Headlines say what this is, for whom, specifically. A headline that would fit any other studio or product is too generic.
- No hype words (supercharge, seamless, unlock, magic, revolutionise, game-changing) and no sales phrases banned by `DESIGN.md`.
- No exclamation marks in interface text.
- Short labels ("Search", not "Search anything...").
- Unverifiable claims ("trusted by thousands") are flagged for the owner, never kept silently.
- Sample data looks plausible and is labelled as sample data.
- Voice matches `DESIGN.md`.

### 5 · Type
- A few sizes from the scale; hierarchy from size and colour more than weight.
- Weights as the brand defines them; avoid heavy 800–900 headings unless the brand uses them.
- No negative tracking on small text.
- Numbers in one format, with tabular figures in tables.
- Italics, uppercase labels and tracking follow `DESIGN.md`. If the brand uses italic emphasis or tracked small caps on purpose, keep them.

### 6 · Layout
- Keep sections and their order unless the owner approves a change.
- The first screen is composed as a whole: headline, key image and primary action visible without scrolling on desktop.
- One primary action and at most one secondary action in the hero.
- Avoid the centred-everything template when an asymmetric or image-led composition suits the content better, but don't recompose a layout the owner chose.
- Portfolio grids are consistent; images align to the grid or run full-bleed.
- On mobile, content stacks in reading order; dense tables or demos simplify rather than shrink.

### 7 · Details
- Corner radii follow the system; nested radii are consistent (inner = outer − padding).
- Counts and metadata are quiet text, not glowing pills or badges.
- Hover, focus and selected states exist and stay in the palette.
- Tables: header, selected row and focused row are distinguishable.
- A signature detail from the brand appears where it belongs, not everywhere.

### 8 · Visuals
- Real work and real product UI, not decorative filler (blobs, orbs, glowing grids, robots, abstract 3D shapes).
- No imitations of product dialogs; no labelled placeholder images.
- Images blend with the page: consistent crops, no hard mismatched edges.
- Image quality: sharp, correctly sized, no upscaling artefacts, no generator watermarks.
- Labels present where required (visualisation, AI finishing).

### 9 · Motion
- No idle loops, pulsing, shimmer, floating or parallax without purpose.
- No bouncy springs, `transition: all`, or hover scaling of cards.
- Only transform, opacity or clip-path animate.
- One easing family and a few durations from tokens.
- Reduced motion shows the complete page.
See [motion-interaction.md](motion-interaction.md). If the page still feels generic after these passes, name the remaining problem with the critique words in [critique-and-taste.md](critique-and-taste.md).

## Content and honesty checks

- [ ] Every product dialog shown is real (screenshot or rendered from source); private paths hidden
- [ ] Demos run on sample data and complete their flow
- [ ] Empty slots are hidden, with no "coming soon"
- [ ] No AI or software tool names in public copy (compatibility fields excepted)
- [ ] No invented metrics, testimonials, clients or awards
- [ ] Portfolio pages read like a portfolio; the work comes first
- [ ] Required attributions present
- [ ] Counts consistent across pages; hidden items excluded from counts and navigation
- [ ] Owner's hand edits preserved

## Accessibility and performance checks

Run the checks in [accessibility-performance.md](accessibility-performance.md) and include failures in the same report.

## Common "AI slop" tells (quick scan)

- Purple-to-blue or violet-to-pink gradients; gradient text
- Glows, glass cards, blurred blobs behind content
- Emoji icons, sparkles for anything "AI"
- Three equal feature cards with an icon, a bold title and a vague line
- Pill badge above the headline ("Introducing…")
- Everything centred and stacked
- Stock illustration or 3D shapes instead of the real product
- Heavy default sans for display with no chosen character
- Looping or floating animation
- Generic copy that could belong to any company
- Uppercase tracked labels above every heading; title-case headings of identical length
- Rounded, shadowed cards for every block; pill buttons with arrows everywhere
- Logo strip, testimonial carousel, pricing table or FAQ the site doesn't need; a sticky "Book a call" bar
- Triads ("Design. Build. Deliver.") and every section ending on a call to action
- "Our team" for a one-person practice
- Pure white panels laid on a warm or tinted page

### Pattern stacking: audit the composition, not the ingredients

Scan the whole page for repeated template choices, especially when several appear together:

| Cluster | Ask before changing |
| --- | --- |
| Navigation and metadata | Does every button need an arrow? Are dot separators, repeated overlines, numbered chapters, left-edge rules, headline pills or pulsing status signals actually conveying information? |
| Typography and language | Do repeated split-italic headlines, Instrument Serif, fashionable words such as "quiet" or "real", and clipped two-word sentences serve the brand or substitute for a specific message? |
| Composition | Are cream backgrounds, card-wrapped content, three identical icon-led tiles, sparkle symbols and blurred hero glows a deliberate system or simply a generic preset? |
| Motion and texture | Do scroll-reveal fades, dithering and decorative movement support the reading order or distract from the work? |
| Credibility | Can every statistic, customer claim, status indicator and demonstration be traced to a real source? |

A tell is only a finding if it conflicts with the locked brand or with craft. A deliberate brand choice is not slop. Count clusters by page and component rather than imposing an arbitrary ban on a font, cream paper or accessible status indicators. Do not change an approved monograph palette just because a popular template uses similar colours. Remove redundant styling first, then make the hierarchy specific to the actual content. Record location, reason, before/after evidence and whether real interaction still works; fabricated claims are failures regardless of visual style.

Reference: [Mina Sato's visual critique](https://www.instagram.com/reel/DhWQbNsoSfY/); original application to design review, not a copied template.

## Using outside auditors as a second opinion

- Run them in **report/audit mode** only. Don't run redesign or theme modes on a branded site: they replace the look with one of their own themes.
- Treat their output as input to this audit. Check each finding against `DESIGN.md`.
- Example: a theme-based linter may flag an italic phrase inside a heading or tracked uppercase labels. If `DESIGN.md` specifies those, the finding is dropped and listed under "Considered and kept".

## Report format

```markdown
# Audit: <site / pages> at <commit>

Baseline: <screenshots list, viewports>

## Summary
<3–5 lines: what works and stays, the main problems, overall severity>

## Findings
| # | Page | Viewport | Location | Finding | Rule | Proposed fix | Severity |
|---|---|---|---|---|---|---|---|
| 1 | / | mobile | header logo | bare mark instead of full lockup | DESIGN.md §5 | use full lockup | high |

## Considered and kept
- <finding from a tool or pass>: kept because <DESIGN.md section / owner decision>

## Needs the owner's decision
- <question>

## Proposed scope
<the smallest set of fixes that resolves the high and medium findings>
```

Severity: **high** = broken, inaccessible, off-brand or misleading; **medium** = visibly unpolished; **low** = minor refinement. Rough scale by tells per page: 0-3 polish in place; 4-8 restyle in one pass per concern; 9 or more needs a new structure that keeps all the content. After fixing, re-run and report before and after counts on the same pages.

In audit-only mode, stop after the report. For a separately requested fix, proceed only within that scope; keep unrelated recommendations as proposals.
