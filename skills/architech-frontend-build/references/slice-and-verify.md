# Slices and browser proof

Build the approved design in thin slices. Each slice is one user-visible path that can be opened, checked and left working.

## Slice

1. Tokens and one primitive, or one route with real content.
2. The primary task on that route, including empty and error.
3. The next route, only after the first one checks out.

Do not land a whole redesign in one unverified pass. Do not add a state library, a second CSS system or a new test runner unless the project already uses it or the approved design cannot be built without it.

## See the page

A code read is not verification. Open the built page in a browser the project already has, or in the headless check this skill ships. Look at:

- the rendered layout at a phone width and a desktop width
- console errors
- failed network requests for fonts, images or data
- keyboard path and visible focus
- the accessibility tree for the primary task

Screenshot after lazy images load. Compare with the design, not with memory.

Chrome DevTools MCP or another inspector is optional. Do not install it, or any browser hook, just to finish a slice. If it is already available, use it as eyes, then still complete the task as a user would.

## Quality bar, once

Write the bar before the first slice: widths, contrast, target size, reduced motion, and the primary task. Enforce that bar on every slice. Do not invent a new bar at the end to match whatever was built.

Automated scans are a first look. Axe or Lighthouse numbers do not certify the task. Manual keyboard and a screen-reader spot check still apply, as in [build-checks.md](build-checks.md).

## Credit

Thin vertical slices, browser evidence over static reading, and "use the project's own tools" are informed by [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT). Their command set, coverage targets and DevTools install recipe are not required here. This skill still ends at a draft pull request.
