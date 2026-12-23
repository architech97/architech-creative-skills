---
name: Courtyard Studio
description: Sample design system for the DESIGN.md checker. Not a client brand.
colors:
  paper: "#f3eee6"
  ink: "#2a2420"
  muted: "#5b514a"
  accent: "#795333"
typography:
  heading:
    fontFamily: Cormorant Garamond
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.1
  body:
    fontFamily: Jost
    fontSize: 18px
    fontWeight: 300
    lineHeight: 1.6
spacing:
  sm: 8px
  md: 16px
  lg: 32px
pairs:
  - [ink, paper]
  - [muted, paper]
  - [accent, paper]
---

# DESIGN.md: Courtyard Studio

A small architecture practice site. The page should feel like a printed project sheet: warm paper, dark ink, one brass accent used only for the current page mark.

## Colors

- **Paper** `{colors.paper}` `#f3eee6` is the page ground, never pure white.
- **Ink** `{colors.ink}` `#2a2420` carries headings and body text.
- **Muted** `{colors.muted}` `#5b514a` is for captions and metadata.
- **Accent** `{colors.accent}` `#795333` marks the current page and a thin rule. It is never a large fill.

## Typography

Headings use `{typography.heading.fontFamily}` at `{typography.heading.fontSize}`. Body copy uses `{typography.body.fontFamily}` with a measure of 60 to 70 characters.

## Do's and Don'ts

- Do keep one accent.
- Do not add a second hue, a gradient, or a glow.
- Never invent a project photograph.
