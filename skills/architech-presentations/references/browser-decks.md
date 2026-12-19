# Browser decks

Use when distribution or interaction calls for HTML. When the client needs a native editable file, supply PPTX or Slides instead or alongside it; PDF does not preserve notes, animations or editability.

- Start with a linear, readable document in slide order, with headings and a reading/speaker-note alternative. Keep projection typography and responsive reading separate concerns; at phone width use reflow rather than shrinking a rigid 16:9 canvas.
- Enhance one component with previous/next controls, optional shortcuts, and slide count. When paging is active, hide inactive slides from focus and the accessibility tree; preserve predictable focus and never hijack keys when editing text. When scripting is off, all slides remain visible. All controls should work by click, keyboard and touch. Use reduced-motion defaults.
- For offline delivery, keep fonts/assets licensed and local. Open without the network and inspect text wrapping, long headings, focus, navigation endpoints, images and intended 16:9 projection. Capture evidence at presentation and phone widths. Verify printing shows every slide, ordered page breaks, no controls, and no unintended blank pages; include a separate notes/transcript alternative if needed.
- On conversion, open the actual editable destination and check slide order, notes, fonts, charts, reading order and motion losses. State any untested receiver.
- [Offline example](../examples/browser-deck.html): two slides and a no-script reading alternative, with print styles that show all slides.
