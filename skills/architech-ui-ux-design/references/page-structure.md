# Page-structure playbook

How to lay out architecture and design-studio portfolios, service pages and product sites for design tools. Adapt the order to the project's locked `DESIGN.md`; the patterns below are defaults, not overrides.

## Principles for every page

- **The work comes first.** Images of the work (renders, drawings, photographs, real product UI) carry the page. The interface steps back.
- **One clear purpose per page**, and one primary action.
- **Real material only.** Real projects, real products, real screens. Placeholders and imitations are hidden or replaced, never dressed up.
- **Honest labels and a calm voice**, as in the house rules.

## Architecture or design portfolio

A portfolio should read like a portfolio, or like a quiet monograph: large images, short captions, a clear index.

**Index page**
1. Hero: one strong image or a slow slider of drawings and renders, with the name and a one-line description.
2. Projects: large cards, each with an image, a serif or display title, and a small "kind, place" line. The whole card is the link.
3. About: who made the work, in the first person, with a portrait if approved.
4. A story: one small, specific thing from the work that shows how you think.
5. Services or tools, **after** the work, not before it.
6. How I work: three or four plain steps.
7. Quiet footer: a small contact label, contact details, page links. Contact is a plain line ("Write to me any time.") with the email as text; phones only if the owner wants them public; no contact form unless asked.

**Project page**
1. Title and a fact sheet: type, location, year, status, scope, role. State the status honestly (for example "Independent study, not a commission" where true).
2. Narrative sections in the order the project is understood, for example context (with map data credited) → walk, if there is one → architecture → façades and elevations beside renders → interiors → details with one or two plain sentences each → model, with clay-to-render or drawing-to-photo pairs.
3. A short honesty note where it applies ("What is exact, and what is not").
4. Next project link.

**Images**
- Full-bleed or aligned to the grid, never floating at odd sizes.
- Consistent aspect ratios within a gallery; never scale an image to an odd size to fill a gap.
- Lead with the single best image, then wide, medium and detail.
- Pair drawing and render as a slider or side by side; day and dusk twins work as a wipe.
- Captions say what and where in a few words, not adjectives.
- Width, height and descriptive alt text on every image; responsive sources.

**Owner edits stay.** If the owner has edited a portfolio page by hand, keep those edits and don't change the page unless asked.

## 3D viewers and walks

- Load on demand: a poster image with one button.
- Preset views as plain named buttons ("West front", "Nave", "Aerial").
- Callouts: a small marker, a short label, one or two sentences on tap.
- Controls explained once on the start screen; note when a phone works best held sideways.
- A still image and text fallback for devices that can't run it.
- A full enter-the-building journey (hours, floor cutaway, plan-linked rooms, inquiry) follows [interactive-3d-showcase.md](interactive-3d-showcase.md). Scene mechanics stay in the 3D Animation skill.

## Studio or services site with two paths

When a studio offers more than one thing (for example design services and software tools), the home page should make each path clear:

- Name each path and say what it offers in one sentence. Don't let a path read as a single project, and don't hide a product line behind a vague label.
- Give each path its own link to its hub page.
- Keep the work first and the tools second, unless the owner decides otherwise.
- Each hub keeps its own colourway if `DESIGN.md` defines one.

## Product site for design tools

A product or automation hub should let visitors see the real tools working.

1. Hero: what the tools do and for whom, plus the real product UI (a real dialog or screenshot), not an illustration of it.
2. Product families or suites, each naming its tools.
3. A catalogue or table of tools with a link to each tool's page or demo.
4. How it works: a short, concrete sequence.
5. Compatibility or requirements ("Works in" fields may name host software).
6. Quiet footer consistent with the rest of the site.

### Real product UI

- **Show the real thing.** Use real screenshots captured from the running product, or render the product's actual UI definition (for example its XAML, HTML or component source) in a standalone harness. Every state matters, not only the opening screen: inputs, options, results, warnings.
- **Never recreate an imitation.** A hand-built HTML/CSS/SVG lookalike, or a layout rendered from a parsed description with generic behaviour, is not the real dialog. If a real capture isn't available yet, say so in the report and leave the slot for the owner to decide; don't substitute a mock-up.
- **Scrub private information.** Hide folder paths, user names, machine names and client data. Sample model or file names are fine.
- **Frame consistently.** Same crop, scale and background treatment for every dialog on a page.
- **Readable on phones.** On small screens, show the dialog at a readable size (tap to open full size) rather than shrinking it until the text is illegible.

### Interactive demos

- Each tool can have a live demo that reproduces its real dialog and behaviour on **sample data**: real sample metadata where it exists, otherwise invented, clearly fictional data (for example a "Sample Residence").
- A demo has the real flow: inputs → options → preview or before/after → apply → a result or receipt.
- The demo's look comes from the real dialog; the page around it follows `DESIGN.md`.
- Label the data as sample data.
- Test every control, and check the first-run state: the default options should produce a visible, meaningful result.

## Empty slots and placeholders

- **Hide empty slots.** If a project, product, gallery slot or section has no content yet, hide it (for example with the `hidden` attribute and by not publishing its page). Don't show "Coming soon", "Project 02" boxes or grey placeholder images.
- Keep the slot's code so it can be re-enabled when content arrives, and note how in the PR.
- Hidden slots must also be removed from counts, navigation, sitemaps and "next project" links.

## Metadata and sharing

- Every page has a title, description, canonical URL and Open Graph / social preview tags with a real image.
- Page titles follow the pattern in `DESIGN.md`.
