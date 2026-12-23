---
name: architech-ui-ux-design
description: ArchiTECH UI/UX Design. Design, redesign or audit websites, architecture and design-studio portfolios, product sites for design tools, dashboards and app UIs so they look deliberately designed, not AI-generated. Covers locking a DESIGN.md brand system, an audit-first review with brand conformance and nine craft passes, a named critique vocabulary, composition and design-system hierarchy, a calm monograph house style, page playbooks with real product UI, interactive 3D showcase pages, demos on sample data and hidden empty slots, purposeful motion, accessibility and performance, browser verification, and changes through approval and draft pull requests. Use it whenever someone wants a site, page, screen, design system or DESIGN.md designed, polished, critiqued or "made less AI-looking", even if they only say "make my site better".
---

# ArchiTECH UI/UX Design

The brand is the source of truth, not the tool. Make the next useful action clear and let the real work carry the page; the test for every decision is whether a careful designer, working slowly, would have made it on purpose. Shared rules on consent, truth, voice, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Start from a locked DESIGN.md.** If the project has none, draft one and get it approved first ([design-system.md](references/design-system.md)); put exact values in YAML tokens and roles in prose ([design-md-tokens.md](references/design-md-tokens.md)), then run `scripts/check_design_md.py`. With no brand at all, start from the [house style](references/house-style.md). Outside themes and kits lend a specific pattern only where their terms allow, and never replace a locked look.
2. **Separate diagnosis from edits.** Check the affected surface first. An audit request stays read-only; a request to fix a specific issue authorizes that fix, not unrelated findings, design-system replacement or deployment.
3. **Draft pull requests only**, following [review-pr-workflow.md](references/review-pr-workflow.md).
4. **Show the real product.** Real screenshots or dialogs rendered from source, never an imitation; hide private paths; sample data is fine and labelled.
5. **Hide empty slots.** No "Coming soon" boxes.
6. **Don't remove content unless asked.** Improve by rewording, reordering or restyling; keep the owner's decisions and say which ones you left on purpose.
7. **One writer per file.** Shared chrome (header, footer, global CSS) is coordinated before anyone edits it.
8. **Verify visually before saying done**, with the matrix in [ui-qa.md](references/ui-qa.md).

## Workflow

1. **Orient.** Read DESIGN.md, the README and brand notes. Note the stack, routes and shared files. Identify the user, the main task and the outcome, and record what must survive: routes, media, anchors, forms, permissions, navigation, saved data, wording the owner chose. Capture the baseline commit and screenshots. For missing inputs, use the house brief lock. Use real content, at real length.
2. **Lock the system.** An existing DESIGN.md is locked; a new one is derived from the existing site, logo and the owner's stated preferences, never from a ready-made theme. Check tokens with `scripts/check_design_md.py`. When the ask is a new screen from a prompt, fill the brief in [screen-from-prompt.md](references/screen-from-prompt.md) before drawing.
3. **Audit, no edits.** Run [anti-slop-audit.md](references/anti-slop-audit.md) (brand conformance, nine craft passes, content and honesty) plus [accessibility-performance.md](references/accessibility-performance.md). When the page still feels generic, name the problem with [critique-and-taste.md](references/critique-and-taste.md). Choose one specialist pass from [review-routing.md](references/review-routing.md) when it adds evidence. For a creative-director second opinion, propose look changes without editing. Report findings only in audit mode; proceed on corrections already approved or explicitly requested.
4. **Plan.** For each approved finding: files, before and after, what must stay, and the writer. Anything that would change the brand is a proposal, not a change.
5. **Build on a branch,** smallest diff first, in the project's own stack and components. Page patterns are in [page-structure.md](references/page-structure.md) and motion in [motion-interaction.md](references/motion-interaction.md). Composition, critique words and the token-to-page hierarchy are in [critique-and-taste.md](references/critique-and-taste.md). An interactive building page follows [interactive-3d-showcase.md](references/interactive-3d-showcase.md). Give each interface a job: a portfolio runs selected work, project, evidence, related work or contact; a professional tool runs orient, inspect, act, then understand the result or recover. Run the build, tests and linters.
6. **Verify** with ui-qa.md, then open the draft PR and report done, verified, proposed and blocked. Label interactive snapshots by actual state.

## Modes

| Request | Mode | What happens |
|---|---|---|
| "Review, audit, check" | Audit | Steps 1-3; report only |
| "Fix, polish, improve" | Polish | Fix scoped, requested issues inside the locked system; propose unrelated changes separately |
| "Redesign" a branded site | Redesign within brand | Keep brand, content and wiring; propose structural changes, apply after approval |
| "Build a new site" with no brand | New build | DESIGN.md first, approved, then build |
| "Build a new dashboard or app" | New app | DESIGN.md first; a component library may be the base ([credits-and-tools.md](references/credits-and-tools.md)) |

## Build rules

- Breakpoints from the content, not device names. Equal projects get stable columns, matching image frames and aligned captions; a featured span is a decision, not a fix for a broken grid. Test real title wrapping, mixed images, missing media and odd counts.
- Native semantic controls with every state that applies: default, hover, focus-visible, pressed, selected, disabled, loading, empty, error and success. Distinguish no data, no filter matches and a failed fetch; keep input on errors and offer recovery.
- Tokens as CSS custom properties; components use tokens, never raw values.

## Helper

| Script | What it does |
|---|---|
| `scripts/check_design_md.py` | Lints a DESIGN.md for YAML colour and type tokens, prose roles, `{token.path}` references and contrast of declared pairs; exits 1 on failure |

## Targeted evidence on a risky interaction

Replay the same real task during zoom and an async refresh, and with a soft keyboard on a real device when available. Watch for fixed controls blocking input, input loss and broken focus or return state. Report what was simulated. Compare the longest real or localized heading with loaded and fallback fonts. Keep styling preferences separate from reproducible usability or accessibility failures; record a reason and review date for any waived style-only warning.
