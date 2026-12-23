# Writing and locking a DESIGN.md

A `DESIGN.md` is a plain markdown design system that an agent (or a person) reads before touching any page, style or wording. It is the single source of truth for how the site looks, reads and behaves.

## Why lock it

Without a written system, every AI pass drifts toward the model's defaults or toward whatever design tool was used last. A locked file makes the brand checkable: a finding is either a deviation from `DESIGN.md` or it isn't.

**Locked** means:
- Every session that edits the site follows it.
- Audits check against it, and outside tools' advice yields to it.
- Choices the owner made on purpose are marked as owner decisions, so a later "cleanup" doesn't undo them.
- Only the owner changes it. When a token changes in code, the file is updated in the same commit.

## Where the values come from

1. Existing stylesheets and tokens (CSS custom properties, theme config). Copy the real values; don't retype from memory.
2. The logo files: exact colours, lockup variants, clear space.
3. The owner's stated preferences from past reviews, including rejected directions.
4. Reference systems (for example a public DESIGN.md library such as [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), MIT) may inspire **structure**, never the brand's values. Never ship a look that passes itself off as another company's.

## What to include

| Section | Contents |
|---|---|
| 1. Atmosphere | What the site is (and isn't), mood in three or four concrete words, the rhythm between section types |
| 2. Colour | Token table with values and roles; the **single accent** and where it may appear; contrast rules; banned colours, gradients |
| 3. Typography | Display and body families, weights, a size scale with `clamp()` values, tracking, line height, measure, where mono is allowed, font hosting |
| 4. Components | Header and navigation, buttons, cards, tables or fact sheets, forms, footer, back-to-top, with states |
| 5. Logo lockup | Which lockup goes where, including **mobile header and footer**; minimum size; clear space; which variant is banned (for example the bare mark where the full lockup is required) |
| 6. Section colourways | Which logo and accent variant each site section uses, and which must not be "harmonised" |
| 7. Layout | Spacing scale, gutters, content widths, the order of sections on key pages |
| 8. Depth | Flat or elevated; where shadows and blur are allowed; corner radii |
| 9. Do's and don'ts | Voice, banned sales phrases, labelling rules, content that needs permission |
| 10. Responsive and motion | Breakpoints, touch targets, reduced-motion tokens, widths to check |
| 11. Agent prompt guide | Two or three example prompts in the site's style, and the publish rule |

## Template (placeholders, fill with the real brand)

```markdown
# DESIGN.md: <site name>

Read before changing any page, style or wording. Values come from <stylesheet files>.
When they change, update this file in the same commit.

## 1. Visual theme and atmosphere
- <what the site is: e.g. the portfolio of one <profession>>. It is not <what it is not>.
- Mood: <e.g. quiet, editorial, precise>. <what carries the page>; the interface steps back.
- Rhythm: <e.g. light sections alternate with dark sections>; a section is either one or the other.

## 2. Colour palette and roles
| Token | Value | Role |
|---|---|---|
| --surface | <#______> | Page background |
| --surface-2 | <#______> | Quiet panels |
| --ink | <#______> | Main text |
| --ink-2 | <#______> | Secondary text |
| --line | <#______> | Rules and borders |
| --dark | <#______> | Dark section background |
| --accent | <#______> | The single accent: <where it may appear> |
| --accent-ink | <#______> | Accent for text on light (passes 4.5:1) |
| --focus / --focus-dark | <#______> | Focus rings on light / dark |

- One accent only. It is never used for large fills. No new hues or gradients.
- Contrast as in the house rules; use --accent-ink, not --accent, for accent-coloured text on light.

## 3. Typography
- Headings: <display family>, weight <___>, tracking <___>. <italic or other emphasis rule, if the brand uses one>
- Body: <body family>, weight <___>, <size>/<line-height>, measure <__>–<__>ch.
- Labels and navigation: <rules>.
- Fonts are self-hosted (<paths>), with metric-matched fallbacks.

## 4. Components
- Header: <shape, background, links, current-page marker>.
- Buttons: <shape, height, padding, solid and line variants>. At most one solid button per view.
- Cards: <image, title, meta line; whole card is the link>.
- Footer: <contact block, columns, fine print>.

## 5. Logo lockup
- Lockup: <full lockup name and parts>.
- Header and footer use the <full lockup> on desktop **and mobile**. <banned variant>.
- Minimum width <__>px; clear space <__>.

## 6. Section colourways
| Site section | Logo variant | Accent |
|---|---|---|
| <main / portfolio> | <variant A> | <accent A> |
| <product / automation> | <variant B> | <accent B> |
Owner decision: <colourway choices that must not be "fixed">.

## 7. Layout
- Spacing scale: --s-1 <_> · --s-2 <_> · --s-3 <_> · --s-4 <_> · --s-5 <_> · --s-6 <_> (px).
- Gutter: <clamp(...)>. Content width: <__>px. Header width: <__>px.
- <Page> order: <section> → <section> → <section> → footer.

## 8. Depth and elevation
- <flat / elevated>. Shadows only on <...>. Corners: <content __px, chrome __px>.

## 9. Do's and don'ts
Do: <voice>; keep every section unless asked to cut; label <enhanced images>; keep attribution where required.
Don't: <sales phrases>; name AI or rendering tools in public copy; show empty placeholders; add <tracking/services> without approval.

## 10. Responsive and motion
- Breakpoints: <__>px, <__>px.
- Touch targets at least 44px.
- prefers-reduced-motion sets motion durations (--t-reveal, --t-scene, --t-ui) to 0; every animation uses them.
- Check at about 390×844 and 1440×900 before committing.

## 11. Agent prompt guide
- "Build this section in the <site> style: <surface>, <display face> heading, <body face> body, one <button style>, <accent> only for <role>."
- Publishing: changes go through a draft PR; merging to main needs the owner's approval each time.
```

Tips: write each owner decision as a decision ("The tools section stays blue. That is the owner's decision.") and give every rule its reason, because a rule without one gets broken by the first person who disagrees. Keep the file under about 250 lines. Audits check against it with Pass 0 in [anti-slop-audit.md](anti-slop-audit.md). Build order from tokens to pages is in [critique-and-taste.md](critique-and-taste.md).

## Optional structured design-system exchange

[Google's DESIGN.md specification](https://github.com/google-labs-code/design.md) can represent tokens as machine-readable metadata alongside design rationale. An existing approved Markdown contract is already valid for this skill; do not migrate it solely to satisfy a different tool. For an approved conversion, compare the old and new token values, roles, contrast, component states and owner decisions before modifying production CSS.

[Stitch Skills](https://github.com/google-labs-code/stitch-skills) may help explore an approved layout concept or recover a system from an owned prototype. Use comparable real-content states in two candidate layouts, then approve one direction and rebuild it in the project's permitted stack. Generated markup is a reference, not a trusted production implementation. Never upload a confidential project, accept new API access or install a framework from the prototype without explicit authorisation.
