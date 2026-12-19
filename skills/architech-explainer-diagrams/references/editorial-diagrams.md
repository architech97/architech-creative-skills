# Editorial and interactive diagrams

1. State the reader question and select the diagram grammar from the data: sequence for order, plan/section for spatial relationships, dependency graph for relationships. Use arrows only for actual direction. Avoid a flowchart for spatial evidence.
2. Make an evidence ledger before drawing: node or edge ID, exact claim, direction, units if any, source/revision and certainty. Distinguish sourced relationships, proposed relationships and unresolved ones by text as well as styling. Simplified spatial diagrams are schematic unless verified to scale.
3. Design a static SVG and a text equivalent first. Use a short title, legend where necessary, readable line hierarchy and labels that don't collide at delivery size. The text equivalent includes every relationship, even the backward path. Keep the SVG informative without color, and avoid keyboard-dependent hover.
4. If interactivity helps, use native buttons or disclosures for filtering or details. Give users a reset where state can change; preserve focus across refresh/rerender. With JavaScript off, show all evidence. Avoid CDN assets, live links to private files and external requests for offline exports.
5. Verify the relationship list against evidence before polishing. Reopen in a real browser, test narrow and desktop widths, Tab/Enter/Space and actual touch if available, no-script, reduced motion and print/PDF. Distinguish simulated from physical-device checks. Export static SVG or PDF plus accessible text, and the editable HTML when requested.

[Offline example](../examples/editorial-diagram.html): all four relationships are readable without scripting; the optional disclosure adds the revision ledger without changing the graph.
