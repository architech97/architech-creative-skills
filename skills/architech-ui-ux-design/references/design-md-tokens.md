# DESIGN.md tokens and prose

The existing DESIGN.md template in [design-system.md](design-system.md) stays the house format. This note adds the machine-readable half: named tokens an agent can copy into code, plus prose that says why those values exist.

## Two layers, one file

Tokens are the exact values. Prose is the application rule. A hex without a role is a swatch. A role without a hex is a mood board.

Use the checker’s constrained subset (indented maps, plain or quoted scalar values, and simple inline or block lists; no aliases, flow maps, or general YAML validation). Put tokens in YAML front matter, in fenced `yaml` blocks under the matching heading, or both. Each top-level group (`colors`, `typography`, `spacing`, `rounded`, `motion`, `components`) appears once. Nested groups such as `light` and `dark` are allowed.

```yaml
---
name: Courtyard Studio
colors:
  paper: "#f3eee6"
  ink: "#2a2420"
  accent: "#795333"
typography:
  body:
    fontFamily: Jost
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.6
spacing:
  md: 16px
pairs:
  - [ink, paper]
  - [accent, paper]
---
```

In prose, point at a token with `{colors.paper}` and still write the role in words: paper is the page ground, never pure white. A later agent should be able to restyle from the YAML and still know where the accent may appear.

## Write a specific atmosphere

A named object beats a pile of adjectives. "A printed project sheet from a small practice" already rules out glow, a second accent and a marketing hero. "Modern, clean, premium" describes a region in the middle of every model's default.

Give each rule its reason. A rule without a reason is the first one a later pass will "improve".

List only the don'ts the atmosphere does not already carry. A long ban list is often a sign the opening sentence was vague.

## Extract from the real site

When a site or codebase already exists, copy values from stylesheets, theme config and logo files. Do not invent a parallel palette. Translate technical values into roles: `rounded-none` is sharp corners; a 1 px hairline is a rule, not a shadow.

If a public DESIGN.md catalogue is used, borrow section order only. Never ship another company's values as this brand.

## Check before locking

Run `scripts/check_design_md.py` on the draft. It looks for colour and type tokens, prose that names those colours, intact `{token.path}` references, and contrast of declared opaque `pairs` at a conservative 4.5:1; use browser testing for composited colors and actual type, including large-text exceptions. A pass is not owner approval. Optional third-party linters may add findings; they do not replace this file or the locked brand.

When a token changes in code, update DESIGN.md in the same commit.

## What this pack does not import

The Google DESIGN.md specification and Stitch DESIGN.md skills informed the token-plus-prose split, descriptive colour names with hex and role, and the idea of linting a design file. No CLI, schema, sample brand or skill text is copied here. The house 11-section template, logo lockups and owner-decision rules stay in [design-system.md](design-system.md).
