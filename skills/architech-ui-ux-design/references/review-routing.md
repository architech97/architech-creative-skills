# Choose the smallest review pass

Start with the project’s own visual rules, real content and intended task, not a generic taste score. Find the primary failure first; choose at most one outside reference for that problem. None of these tools is a dependency.

| Symptom | Evidence to collect | Useful reading |
| --- | --- | --- |
| A page feels generic or off-brand | Name a concrete hierarchy, typography or spacing problem; compare against a rule or existing screen in the same product. Keep deliberate exceptions. Use the critique words in [critique-and-taste.md](critique-and-taste.md). | [Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [Improve UI](https://www.ui-skills.com/skills/ibelick/improve-ui), [Impeccable](https://github.com/pbakaus/impeccable) |
| A strong project image disappears on a phone | Mark the detail that must stay visible and preview the actual crops with the live heading. Make room for the image rather than disguising a bad crop with a gradient. | [Taste Skill](https://github.com/Leonxlnx/taste-skill) |
| A menu feels slow or sticks | Reproduce the sequence with a second input before the first transition ends. Check rapid reversal, keyboard focus and no-motion fallback separately. | [Improve Animations](https://www.ui-skills.com/skills/emilkowalski/improve-animations) |
| A detail is hard to explain with photos alone | Start from the supplied geometry and isolate a single action or relationship. Prefer a diagram that still reads as a static image. | [Anatomy](https://github.com/wheresryan22/anatomy), [Hairline](https://github.com/lucasmarkes/hairline) |
| A familiar control needs a symbol | Choose an existing line icon that reads at control size; give the actual control a name. | [Tabler Icons](https://github.com/tabler/tabler-icons) |

Record the route and viewport, steps to reproduce, visible impact, relevant design rule, and the smallest correction or reason to keep it. Distinguish observed, inferred and not tested. Save a matching screenshot pair only if it demonstrates the finding; use a short recording for timing. Do not turn stylistic flags into defects without evidence.

The linked projects are references only. No external theme, CLI, automatic hook, remote design service or component package is required. Check rights and get authorization for any installation, upload or paid use separately. For a plain HTML/CSS site use accessible HTML, CSS and minimal JavaScript; do not choose React/Tailwind because a reference example uses it.
