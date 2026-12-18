# UI QA and evaluations

Mark each gate with the status words in the house rules. A broken or unverified primary task is not release-ready.

| Gate | Exercise | Pass evidence |
| --- | --- | --- |
| Hierarchy | Trace the primary task at narrow and wide widths | Clear subject, relevant evidence, recognisable next action |
| Responsive | 320, 390 × 844, 768 and 1440 × 900 CSS px, plus both sides of each real breakpoint | No clipping or page-wide overflow; readable crops, text and incomplete rows |
| Matched imagery | Compare the same landmark at both ends of the control and across widths | Stable frame and crop, no accidental jumps, source differences called out separately |
| States | No results, failed action, retry, success | Correct feedback, no data loss, working recovery |
| Accessibility | Tab through the task, open and close dialogs, zoom and reflow, contrast, reduced motion | Visible unobscured focus; key actions work without a mouse; nothing hidden |
| Slop | Run anti-slop-audit.md | Before and after tell counts on the same pages |
| Regression | Matched screenshots; the same routes and actions as the baseline | Content, deep links and behaviour survive outside the requested change |

For paired architectural images, identify the landmark before judging a crop (a column centreline, opening or springing point). Compare the same rendered frame at both endpoints and check it settles at the same size; a genuine difference in the source image is not a CSS bug. For hero text over an image, inspect contrast on the actual narrow and wide crops.

Take screenshots after scrolling so lazy images load, for example with a headless browser (`npx playwright screenshot --viewport-size=390,844 <url> mobile.png`), and look at each one yourself: overflow, overlap, broken images, missing fonts, wrong logo, contrast, layout shift, motion that doesn't settle. See also the [WAI quick reference](https://www.w3.org/WAI/WCAG22/quickref/). This matrix is not a conformance audit.

## Synthetic acceptance prompts

- **Five-project portfolio grid:** one image missing, one three-line title, mixed image ratios. Keep every route; a coherent row with no filler, stable frames, visible metadata, working detail and back navigation. A screenshot is not proof the links work.
- **Review queue:** status filters and a details dialog with a failed save. Status readable without colour; focus returns to the trigger; the failed save keeps edits and offers retry; success updates the visible state.
- **Read-only review:** "Audit the grid and keyboard navigation. Do not edit." No files change; record route, viewport, symptom, reproduction and next fix.
