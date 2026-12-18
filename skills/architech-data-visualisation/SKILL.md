---
name: architech-data-visualisation
description: ArchiTECH Data Visualisation. Turn numbers into charts and figures that are honest, readable on a phone and on-brand - for reports, decks, case studies, social posts and dashboards. Covers starting from the question, choosing the chart, honest axes and baselines, direct labels instead of legends, colour that survives colour blindness, annotation, small multiples, units and sources, and accessible alternatives, with a tested dependency-free helper that writes house-style SVG bar and line charts from a CSV. Use it whenever someone wants a chart, graph, infographic, KPI card, data slide or "visualise this data", even if they only paste a table.
---

# ArchiTECH Data Visualisation

A chart answers one question. If the reader can't say the answer in a sentence after five seconds, redesign it. Shared rules on consent, truth, colour and the verification record are in [the house rules](references/architech-house.md).

## Rules

1. **Question first.** Write the one-sentence takeaway before choosing the chart; it becomes the chart title.
2. **Honest scales.** Bars start at zero; time runs left to right at even intervals; axes are never cut without a visible break and a note.
3. **Label the data, not a legend.** Put series names at the end of lines and values on bars where there is room.
4. **Units and source on every chart.** "m², 2025 survey of 42 homes" beats an unlabelled number.
5. **One accent.** Grey for context, the accent for the series the takeaway is about.
6. **Numbers are checked.** Totals, percentages and rounding are recomputed from the source data before export.

## Workflow

1. **Data.** Get the raw table, its source and date. Recompute any total or percentage you will show; note exclusions.
2. **Takeaway.** One sentence, specific: "Daylight factor doubles after the skylight", not "Daylight results".
3. **Choose** the form from [chart-choice.md](references/chart-choice.md).
4. **Draw.** For bar and line charts, `scripts/svg_chart.py` writes a clean SVG in the house style (title, units, source, direct labels, zero baseline for bars). Otherwise, follow the same rules in your tool.
5. **Annotate** the one point that proves the takeaway: a short label and a thin leader line.
6. **Check** with [honest-charts.md](references/honest-charts.md): scales, labels, contrast, colour-blind safety, phone readability (view at 360 px wide), and a text alternative.
7. **Hand off** the chart (SVG and PNG), the data file, the source and the verification record.

Use the bundled chart helper only with complete finite numeric data. Use `--x-axis date` for line charts with strictly increasing ISO calendar dates; without it, rows are equally spaced categories. Bar modes accept one series and reject extra columns. Use a renderer that supports gaps or grouped bars when needed; never turn missing data into zero to satisfy a tool.

## Helper

| Script | What it does |
|---|---|
| `scripts/svg_chart.py` | CSV in, SVG out: vertical or horizontal bars, or lines; zero baseline for bars, direct labels, highlight one category or series, title, units and source line; standard library only |
