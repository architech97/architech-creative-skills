# Credits, sources and optional tools

This skill is original writing informed by the public projects below. None of them is required to use it.

## Credits

- **[Unslop](https://github.com/heydamir/unslop)** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The nine craft passes (spacing, colour, icons, copy, type, layout, details, visuals, motion) and several "signs of slop" in [anti-slop-audit.md](anti-slop-audit.md) are adapted from Unslop, rewritten in our own words and extended with brand-conformance and content checks. Changes: reordered into an audit-only procedure, subordinated to a locked `DESIGN.md`, and combined with portfolio and product-site checks.
- **[Hallmark](https://github.com/Nutlope/hallmark)** (MIT). Informed the idea of using an audit as a second opinion and of recording before/after states. Its redesign and theme modes are intentionally not used on branded sites. Editorial restraint on brand pages is rewritten in [critique-and-taste.md](critique-and-taste.md).
- **[Taste Skill](https://github.com/Leonxlnx/taste-skill)** (MIT). Informed composition checks: write the opening sentence first, keep the subject in the crop, and inspect the built page in a browser. No templates, hooks or generated palettes are reused.
- **[Impeccable](https://github.com/pbakaus/impeccable)** (Apache-2.0). Informed the split between a design critique and a technical audit, and the habit of naming a finding in concrete words. No detector, hook or command vocabulary is reused.
- **[Emil Kowalski skills](https://github.com/emilkowalski/skills)** (MIT). Informed tactile motion restraint, ease-out entrances, and interruption tests. No skill text or animation library is reused.
- **[UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)** (MIT). Informed the token-to-page hierarchy and the idea of matching a surface to its task. None of its style, palette or rule data is reused.
- **[Anthropic skills](https://github.com/anthropics/skills)**. Packaging reference only: a skill folder with `SKILL.md`, optional `scripts/` and `references/`. The repository has no root licence file, so it is a credited link. The [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) skill carries its own Apache-2.0 `LICENSE.txt`; none of its text is reused. Nested frontmatter maps are not added here, because this pack's bundle checker expects flat `name` and `description` fields.
- **[Hairline](https://github.com/lucasmarkes/hairline)** (MIT). Informed the line-drawing accent guidance and its summary of rules for pointer-reactive isometric figures.
- **[Astryx](https://github.com/meta/astryx)** (MIT). Referenced as a component base for new React dashboards and apps.
- **[21st.dev MCP](https://github.com/21st-dev/magic-mcp)** (ISC) and [21st.dev/mcp](https://21st.dev/mcp). Referenced as a component search for new React apps; it needs a 21st.dev account, and hosted AI generation may use paid credits.
- **[award-winning-website](https://github.com/adrianhajdin/award-winning-website)**. Referenced for clip-path scene transitions and scroll-triggered effects. Educational project; its design belongs to the site it recreates.
- **[GSAP documentation](https://gsap.com/docs/v3/)** and **[Lenis](https://github.com/darkroomengineering/lenis)** for motion and smooth-scroll guidance.
- **[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)** (MIT) as an example of the `DESIGN.md` format.
- **[google-labs-code/design.md](https://github.com/google-labs-code/design.md)** (Apache-2.0). Informed YAML tokens, prose roles and linting a design file. No CLI or sample brand is bundled.
- **[google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)** (Apache-2.0). Informed descriptive colour roles and screen briefs from a prompt. Stitch MCP is not required.
- Public making-of notes for interactive 3D websites, including [this architectural showcase playbook](https://github.com/alagappan567/resort-3d-website-showcase) and [this walkable booking making-of](https://github.com/alagappan567/3d-table-booking). No licence file; method only, nothing reused. The page rules in [interactive-3d-showcase.md](interactive-3d-showcase.md) are original.

## How to use optional tools

| Tool | Recommended role | Limits |
|---|---|---|
| Unslop | Reviewer: run its analysis to produce findings | Its fixes are applied only after approval and only within the locked brand |
| Hallmark | Second opinion in `audit` mode | Don't use `redesign` or dealt themes on a branded site |
| Hairline | Accent figures on product or process sections | Keep quiet; don't compete with real product UI |
| Astryx | Base components for a new React 19 dashboard or app | Not for restyling an existing branded site |
| 21st.dev | Component reference for new React/Tailwind apps | Needs an account; AI generation may cost credits; ask before spending |

Some of these tools can call paid image or AI services. Never spend credits without the owner's explicit approval.

Check each project's current licence before copying any of its code or text.
