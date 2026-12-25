# From a prompt to a screen spec

Use this when the request is "design an app screen" or "make this flow" and the JSON spec does not exist yet.

## Before any visual

1. Name the job in one sentence, with a tap budget.
2. Name the platform. Borrow a pattern from the other platform only with a reason.
3. List the screens the job needs. Cut a screen that does not serve the job.
4. For each screen, write the primary action, the real content, and the states in [flows-and-states.md](flows-and-states.md).

A generated picture of a phone is not a spec. The spec names elements, sizes, labels and states so `scripts/screen_spec_check.py` can fail closed.

## Prompt the screen, not the vibe

Give the generator or the designer: platform, screen name, job, structure from top to bottom, type sizes, touch targets, and DESIGN.md tokens if a brand exists. Ask for every state, not only the happy path.

If the request is an edit, name the one control and what must stay. Do not regenerate the whole app chrome.

## After the first drawing

Turn the drawing into the JSON spec and run the checker. Fix target size, type size, contrast, extra primary actions and missing states before a prototype. Store screenshots still show real screens.

## Credit

Structured screen prompts, one-change edits and "design system first" are informed by Google Stitch prompt and DESIGN.md skills (Apache-2.0). Stitch MCP, project IDs and vendor UI keywords are not used. Native sizes and the checker stay in this skill.
