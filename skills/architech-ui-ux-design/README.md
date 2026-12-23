# ArchiTECH UI/UX Design

Design, redesign and audit websites, portfolios, product sites, dashboards and app UIs so they look deliberately designed. Interactive building pages follow the showcase note. Critique words, composition and the design-system hierarchy are in the critique note. YAML tokens and a screen brief from a prompt are in the token and screen notes. Start with [SKILL.md](SKILL.md).

## Requirements

- An agent that can read the project's files and run its build (git, the project's own tooling).
- Python 3.9+ (standard library only) for `scripts/check_design_md.py`.
- A way to screenshot pages at set viewport sizes, for example a headless browser such as Playwright.
- Optional: GSAP or Lenis in the project if motion is in scope; outside design auditors in report mode only.

## Example prompts

```text
Audit the portfolio and product pages against DESIGN.md and report what looks generic or off-brand. Don't change anything.
```

```text
Using the ArchiTECH UI/UX Design skill, fix audit findings 2, 4 and 5 on a new branch, verify at 390x844 and 1440x900, and open a draft PR. Don't merge.
```

```text
Draft a DESIGN.md for this studio site from the existing styles and logo, and show it to me before building anything.
```

## Credits

The nine craft passes are adapted from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Composition, critique vocabulary and hierarchy notes are original writing informed by [taste-skill](https://github.com/Leonxlnx/taste-skill) (MIT), [impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0), [hallmark](https://github.com/Nutlope/hallmark) (MIT), [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT) and [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT). YAML tokens and prompt-to-screen briefs are original notes informed by [DESIGN.md](https://github.com/google-labs-code/design.md) and [Stitch Skills](https://github.com/google-labs-code/stitch-skills) (Apache-2.0). The interactive showcase note is original page guidance informed by public making-of notes that keep client source private. All sources and licences are in the credits reference.
