# Critique, composition and design-system hierarchy

Use this after the nine craft passes when a page still feels generic, or when a new layout needs a named review before code. The locked `DESIGN.md` still wins. A detector warning is a prompt to look, not a defect.

## Composition for a landing or portfolio page

Write the first sentence of the page before choosing a layout. The heading, the supporting line and the primary action belong together. A visitor should know what this is, who it is for, and what to do next, without scrolling on a laptop.

- Put the strongest real artifact in the first screen: a project photograph, a drawing, a working product state. Decoration does not stand in for that artifact.
- Keep one primary action and at most one secondary action in the opening view. Extra buttons dilute the job of the page.
- Prefer an image-led or asymmetric composition when the content supports it. A centred stack of equal cards is a last resort, not a default.
- Mark the part of each photograph that must survive a crop. Check that crop at phone and desktop widths with the live heading in place.
- Give every section a job: a fact, a piece of evidence, or a decision. A section that only restates the heading is cut or rewritten.
- On a brand or studio page, editorial restraint is the craft. Large images, short captions, quiet metadata. Do not fill empty space with badges, logo strips or a second call to action.

## Critique vocabulary

Name the problem in words a designer can act on. Vague praise or "make it pop" is not a finding.

| Word | What to look at | Typical correction |
| --- | --- | --- |
| Hierarchy | What the eye meets first, second and third | Enlarge the subject; quiet the chrome |
| Measure | Line length and heading wrap with real copy | Narrow the column; rewrite a wrapping title |
| Rhythm | Space inside a group versus space between groups | Tighten related items; open the section gap |
| Weight | How much ink a block spends | Drop a fill, a shadow or a second accent |
| Crop | Which landmark stays visible at each width | Change the frame, not a gradient overlay |
| Affordance | Whether a control looks and behaves like a control | Use a real button or link; show hover and focus |
| Recovery | What happens after a failed or empty action | Keep the input; name the error; offer a retry |
| Restraint | Whether a flourish earns its place | Remove the loop, the badge or the extra card |

Rank findings by effect on the visitor's task. A blocked action outranks a taste preference. Record a deliberate brand exception under "Considered and kept".

## Self-review before a draft pull request

Run this pass on the rendered page, not only on the source.

1. Read the headings and button labels out of context. Each one should still name the real subject or action.
2. Complete the primary task at a phone width and a desktop width. Note any step that needs a pointer only.
3. Open and close every overlay, including a close halfway through the motion. The last input wins.
4. Compare the page with `DESIGN.md`. List deviations, then drop any that would undo a locked brand choice.
5. Look for leftover machine defaults: equal icon cards, a pill above the heading, a gradient fill, a looping decoration, copy that could belong to any studio.
6. Write the smallest fix for each remaining finding. Propose structural changes; do not apply them in an audit.

A fresh look after a pause is useful. Do not install a second auditor, a theme pack or a live overlay to complete this pass.

## Design-system hierarchy

Work from the top of this list. Do not invent a parallel system to satisfy a reference skill.

1. **Product and task.** Who uses the surface, and what they came to finish.
2. **Tokens.** Colour, type, space, radius and motion as named values. Components consume tokens.
3. **Primitives.** Type, layout, buttons, inputs, links. Native elements first.
4. **Components.** Cards, navigation, tables, dialogs, with every state that applies.
5. **Patterns.** Page order, empty and error recovery, media handling.
6. **Pages.** Real content at real length. Sample data is labelled.

When a catalogue of styles or palettes is available, use it to compare options against the brief. Do not import another project's data, themes or generated system over a locked brand.

## What stays optional

Browser evidence, crop studies and a scored critique are methods. They are not a reason to add a CLI, a hook, a remote design service or a component library. Keep the project's stack. Ask before any install, upload or paid generation.

## Compare alternative art directions

For a requested redesign, use two or three low-cost style frames with the same heading, real asset and content order. Change a deliberate axis such as editorial density or image framing, not the product's identity. Ask the reviewer to compare readability, trust, distinctiveness and the primary action; document the selected option and its reason. For a locked design contract, only vary what that contract permits. Build one selected direction, then replay actual states and reduced-motion behavior.
