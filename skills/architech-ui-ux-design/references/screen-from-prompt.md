# Screens from a prompt

Use this when someone asks for a page, a flow of screens, or "make this screen" and no approved layout exists yet. The output is a structured screen brief, then a draft. It is not a licence to generate a full site from adjectives.

## Fill the brief before drawing

A vague request is missing at least one of: platform, page type, the job of the page, real content, or the locked DESIGN.md. Infer reasonable reversible defaults and ask only for missing decisions that would materially affect the result. Do not invent a sitemap.

| Slot | What to write |
| --- | --- |
| Platform | Web, or a named mobile surface. Desktop-first or phone-first. |
| Page type | Index, project, contact, tool, settings. One type per screen. |
| Job | The one task a visitor finishes here. |
| Structure | Numbered sections in reading order, with the real content of each. |
| System | Tokens, type and components from the locked DESIGN.md. If none exists, draft one and wait. |
| States | Default, empty, loading, error, and success where an action can fail. |

Replace vague nouns with the control that does the job: "menu at the top" becomes a named navigation bar; "a form" becomes labelled fields and one submit action.

## Targeted edits

When the request is a change to an existing screen, name the one element, its place, its states and what must stay. Do not restyle the rest of the page to make the edit feel finished.

## From running code back to a system

If the only source is the live site or the repo, read the actual CSS, tokens and components, then write DESIGN.md from those values. A screenshot is evidence of appearance, not of the token names. Keep routes and copy the owner already approved.

## Interactive screens, not pictures of screens

A generated mock-up is a proposal. Before it is treated as the design, list the controls, the keyboard path, and the empty and error states. Hand a locked layout to Frontend Build for implementation. App flows stay with the App Design skill.

## What stays out

Stitch project IDs, MCP install steps, baton loops and vendor prompt keywords are out of scope. This pack does not require a hosted design canvas. Generation of screens still stops at a draft.
