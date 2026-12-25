---
name: architech-frontend-build
description: ArchiTECH Frontend Build. Turn an approved design into production frontend code - HTML and CSS, React, Next.js, Vue, Svelte or Astro with Tailwind or plain CSS - that matches the design, stays accessible and loads fast. Covers design tokens as the single source (colour, type, space, radius, motion), a tested tokens-to-CSS generator with light and dark themes and a built-in contrast check, a headless-browser design QA linter (contrast, touch targets, type scale, overflow and generic-look tells), component build order and states, responsive layout with fluid type, semantic HTML and keyboard support, images and fonts, motion with reduced-motion fallbacks, performance budgets, and visual checks against the design before a draft pull request. Use it whenever someone wants a design built, a component library, a landing page coded, design tokens, a theme or dark mode, or "make the site match the Figma", or "put this model on the page", even if they only say "build this page".
---

# ArchiTECH Frontend Build

The design is the spec, the tokens are the contract, and the browser is the judge. Build so the page looks like the design at every width, works with a keyboard and loads fast on a phone. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Tokens, not values.** Every colour, size, space, radius and duration comes from a token. A hard-coded hex in a component is a bug.
2. **Semantic HTML first.** Real buttons, links, headings in order, labels on inputs, landmarks. ARIA only where HTML has no element.
3. **Every state.** Hover, focus-visible, active, disabled, loading and error for each interactive component.
4. **Mobile first, fluid in between.** Design at 375 px and 1280 px; check 320, 768 and 1440 too.
5. **Budgets.** Largest contentful paint under 2.5 s on a mid phone, layout shift under 0.1, no more than one web font family loaded before first paint.
6. **Draft pull requests only.** Work on a branch, open a draft, share a preview; the owner merges.

## Workflow

1. **Read the design.** List pages, components, states and breakpoints. Open choices go into the house brief lock, including any model, photo or sentence that was named and not attached, and a multi-file build waits for a yes.
2. **Tokens.** Reuse the project’s existing tokens. For an approved new token set, use the format in [tokens-and-components.md](references/tokens-and-components.md) and `scripts/tokens_to_css.py` to generate CSS and check declared contrast pairs. Do not introduce a parallel theme just to run the helper.
3. **Primitives,** then components, then pages: type and layout primitives, buttons and inputs, cards and navigation, then sections.
4. **Responsive.** Fluid type with `clamp()`, container-aware components, images with `srcset` and set dimensions.
5. **Motion.** Only transform and opacity, durations from tokens, and a `prefers-reduced-motion` path for everything. A project viewer or an exploded explainer follows [interactive-3d-web.md](references/interactive-3d-web.md): one canvas, the exported `.glb`, a poster and reduced motion.
6. **Check** with `scripts/design_qa.mjs` at phone and desktop widths (fix every FAIL, judge every warning), then [build-checks.md](references/build-checks.md): side by side with the design at each breakpoint, keyboard-only pass, screen-reader spot check, Lighthouse or WebPageTest numbers, and no console errors. Save labelled shots of default, hover, selected and exploded where those states exist, and change only the state a note names. A creative-director list stays proposed until each item is approved, and it cannot override tokens or the approved model. For model pages, also use [browser-3d-presentation.md](references/browser-3d-presentation.md).
7. **Hand off** a draft pull request with screenshots at three widths, the numbers, and the verification record.

## Helper

| Script | What it does |
|---|---|
| `scripts/design_qa.mjs` | Opens the page or HTML slide headless at 375 and 1280 px, saves full-page screenshots, and reports contrast failures, small targets, sideways overflow, placeholder text, too many type sizes, long lines and generic-look tells (purple gradients, emoji headings, card walls, stock phrases); exits 1 on failure |
| `scripts/tokens_to_css.py` | Design tokens (JSON) to CSS custom properties with light and dark themes and an optional Tailwind theme block; checks contrast of declared text pairs and exits non-zero on failure |

## Optional workflow

Use [slices and browser proof](references/slice-and-verify.md) for staged implementation of real user paths.
