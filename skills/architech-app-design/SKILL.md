---
name: architech-app-design
description: ArchiTECH App Design. Design mobile and tablet apps (iOS, Android, cross-platform) and app-like web tools - flows, screens, components and prototypes - that feel native, work one-handed and cover every state. Covers the job-to-be-done brief, task flows, platform conventions (navigation, back, sheets, gestures), touch targets and type sizes, empty, loading, error and offline states, forms, accessibility (Dynamic Type, screen readers, contrast), store screenshots, and a hand-off spec, with a tested checker that lints a JSON screen spec for target sizes, text sizes, contrast, primary actions and missing states. Use it whenever someone wants an app, a mobile screen, a prototype, a user flow, an onboarding, a settings page or app-store screenshots, even if they only say "design an app for this".
---

# ArchiTECH App Design

An app is a set of jobs done with one thumb. Design the flow before the screens and every state before the happy path is polished. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Jobs before screens.** Each flow starts from one job ("log a site visit with photos in under a minute") and is measured in taps.
2. **Native first.** Follow the platform's navigation, back behaviour, controls and type; borrow a pattern from the other platform only with a reason.
3. **Every state.** Each screen has default, loading, empty, error and (where data syncs) offline states before it is called done.
4. **Thumb and eye sizes.** Touch targets at least 44x44 pt (iOS) or 48x48 dp (Android); body text at least 17 pt (iOS) or 16 sp (Android); contrast AA.
5. **One primary action per screen.** Everything else is secondary or moves into a menu.
6. **Drafts only.** Prototypes and store screenshots are review drafts; nothing is submitted to a store without the owner's yes.

## Workflow

1. **Brief.** Users, their top three jobs, platform(s), offline needs, accounts and data, and what success looks like in numbers.
2. **Flows.** Draw each job as boxes and arrows with a tap count, using [flows-and-states.md](references/flows-and-states.md). Cut steps before drawing screens.
3. **Structure.** Choose navigation from [platform-patterns.md](references/platform-patterns.md): tab bar or navigation bar for 3-5 top destinations, stacks for drill-down, sheets for short tasks.
4. **Screens.** Grey boxes first, then real content (real names, real lengths, the longest translation), then the visual layer from the brand or DESIGN.md.
5. **Spec and check.** Describe each screen's elements in a JSON spec (example in flows-and-states.md) and run `scripts/screen_spec_check.py`. Fix every failure.
6. **Prototype** the main flows and test with three to five people doing the real jobs; note where they hesitate.
7. **Store assets.** Screenshots show real screens with a one-line benefit each; no device frames that hide content, no claims you can't back up.
8. **Hand off** screens, the component list with states, the spec, flows, and the verification record.

## Helper

| Script | What it does |
|---|---|
| `scripts/screen_spec_check.py` | Lints a JSON screen spec: touch target and text sizes per platform, contrast of text pairs, more than one primary action, and missing loading, empty, error or offline states |

## Optional workflow

For a prompt-only brief, derive [a checkable screen spec](references/prompt-to-screen.md) before drawing.
