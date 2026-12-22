# ArchiTECH house rules

The rules every skill in this bundle shares. Each rule lives here once; the skills link to it instead of repeating it.

## 1. Scope and consent

- A plan, a draft, a local test, a verified master and a published link are different outcomes. Name which one you delivered.
- Never edit anything live. Work on a copy, a branch or a new file, show a preview, and wait for the owner's yes.
- Publishing, posting, scheduling, merging to a live branch, uploads, installs, model downloads, paid generations and voiceovers are the owner's decisions, taken separately from the work. Deliver drafts and wait for an explicit yes to that exact item. Before anything that costs credits, give the cost per item and the number of items, and wait. A rerun is a second charge.
- Never claim a release action you did not perform.

## 2. Truth about the work

- The approved design is the source of truth. Pictures, films and pages present it; they never change it.
- Label what viewers could misread: "Visualisation, not a photograph", "AI-finished", "Concept", "Design proposal", "Independent study, not a commission", "Staged" or "Synthetic". Keep any disclosure the destination requires.
- Every fact, date, count and claim comes from a source you can name. State each count once and keep it the same everywhere. Distinguish a single test, a vendor claim and an illustration.
- Never invent a result, a demo, a credit, a testimonial or a dimension.
- Clear the rights to footage, music, fonts, voices, likenesses and maps for the intended use. Credit map data where it shows (for example OpenStreetMap, ODbL).
- A real person's face and identity never change in an edit. Reject any output where they drift.
- Don't name the software or AI tools behind an image, page or video in public text unless the owner wants that. A "Software" or "Works in" field on a project or product sheet is fine.

## 3. Voice

First person for a one-person practice, calm, specific and modest. The work makes the claim.

- Short sentences, one idea each; full stops on headlines that are sentences; sentence case for headings, buttons and navigation.
- Specific beats grand: "40 add-ins, in three suites" beats "dozens of powerful tools".
- No hype: stunning, insane, game-changer, revolutionary, cutting-edge, seamless, elevate, unlock.
- No sales lines: "Get in touch", "Let's talk", "DM me", "We reply within one working day", "Ask for early access", "If your team needs someone…".
- No emoji in frames, pages or interfaces; in social post copy, none or one or two, never in place of words. No dashes as punctuation; use a full stop or a comma.
- End on one question or one pointer, not both.

| Instead of | Write |
|---|---|
| Get in touch | Write to me any time. |
| Let's build something amazing together | Thank you for looking. |
| Stunning photorealistic renders | Renders from my own model, finished with AI |
| Our team of experts | I |

## 4. Colour and type

One accent, used small: a current-page mark, a thin rule, an active caption word, a progress line. Never a large fill. A section or a frame is fully light or fully dark, never a muddy mix. No gradients, glow or second accent.

**Monograph** (default for architecture and design):

```css
--paper: #f3eee6;  --paper-2: #ebe4d8;  --stone: #d9cdbd;      /* light surfaces, hairlines */
--ink: #2a2420;    --ink-2: #5b514a;    --taupe: #6f5f57;      /* text on light */
--night: #171311;  --umber: #241e1a;                           /* dark surfaces */
--on-dark: #f3eee6; --on-dark-2: #cfc5b8;                      /* text on dark */
--brass: #b98d5c;  /* accent on dark */
--brass-ink: #795333; /* accent for text on light */
--focus: #315694;  --focus-dark: #c3d2f7;
```

Type: Cormorant Garamond 500 for headings with tight tracking and the emphasised second phrase in italic ("Two cathedrals, *rebuilt in 3D.*"); Jost for text (300) and labels (500); IBM Plex Mono only for codes and figures. Use open-licence or self-hosted font files.

**Grid** (for technology explainers on video): background `#0e1412`, grid lines white at about 5%, text `#f5f7f4`, secondary `#78877f`, accent mint `#5fe3b0`. One bold sans for headlines, the same family in medium for captions.

**Tool variant** (a software section of a design site): cool grey paper, near-black ink, one blue accent. Same type, spacing and components. Never two accents on one page.

Contrast: at least 4.5:1 for normal text and 3:1 for large text and essential non-text marks, checked against [WCAG 2.2](https://www.w3.org/TR/WCAG22/). On light, use the darker accent shade for text.

## 5. Verification record

Mark every check **Pass**, **Fail**, **Not verified** or **Not applicable**. Use Not verified when you could not perform a required check, never Not applicable. Fail or hold on any critical gate; a good-looking result is not a substitute.

Hand off with: artifact and version, source revision, output mode, intentional changes, assumptions, settings, formats, the checks with their status and evidence (view, frame, timecode or route), and what you could not test.

## 6. Human scale

Generated people, props and planting get scale wrong more often than anything else. Check them against known objects, and confirm sizes with the project drawings.

| Reference | Typical size (confirm with the drawings) |
|---|---|
| Standing adult | about 1.7 m |
| Internal door leaf | about 2.0-2.1 m |
| Entrance door | about 2.1-2.4 m |
| Stair riser | about 0.15-0.18 m |
| Guard rail | about 1.0-1.1 m |
| Kitchen counter | about 0.85-0.9 m |
| Dining table | about 0.75 m |
| Seat | about 0.45 m |
| Residential floor-to-floor | about 3.0-3.3 m |
| Desk | about 0.75 m |
| Phone or cup in the hand | palm-sized |

Eye-level cameras sit at about 1.5-1.7 m with the horizon near eye level. If a figure looks too big, too small or floating, fix or regenerate the frame before using or animating it.

## 7. Brief lock before building

Before spending credits, or before a cut, a render, a deck, a page or any other build past a sketch, lock the brief and wait.

1. Repeat the brief back in five lines: who it is for, the deliverable and its format, what stays locked, which sources were actually supplied, and what this pass will not do.
2. List every gap that would otherwise require a guess, as `[Field]: what is missing -> specific default you will use`.
3. List any referenced asset or line of copy that was not supplied. Do not draw a stand-in, invent a quotation, or fill in a dimension or a part name.
4. Wait for the user's go-ahead before spending credits or starting that larger build.

The five lines are the lock, not the work. A default is a proposal the user can replace.

## 8. Measurable feedback

Act on a note only when it names a value someone else can check. Translate a vague note first.

| Vague note | Replace it with |
|---|---|
| The colour looks off | The hex at that timestamp or state, and the hex it should be |
| It feels slow | The hold in seconds, and the hold to use instead |
| It feels busy | The one element that should move, and everything that should hold still |

Name the timestamp, the slide, the frame or the state. Leave every other part as it was.

## 9. Creative director second opinion

Optional. Use it when the owner asks for another view of the look.

- Audit only. List concrete changes: a hex, a type size, a crop, a duration, a spacing value, or one element to remove.
- Change nothing until the owner approves an item. Approval of one item is not approval of the list.
- A locked brand rule outranks a taste note. Source architectural geometry outranks a taste note. This pass does not repaint a locked colour, rewrite locked wording, or move a wall, an opening or a level.
- It does not spend credits, publish, or replace the skill's own checks.
