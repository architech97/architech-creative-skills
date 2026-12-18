#!/usr/bin/env python3
"""CSV to a house-style SVG chart (bars or lines), standard library only.

    python3 svg_chart.py data.csv --kind bar --title "..." --units "m2" --source "..." --out chart.svg
    python3 svg_chart.py data.csv --kind hbar --highlight Kitchen --out areas.svg
    python3 svg_chart.py data.csv --kind line --highlight After --out energy.svg

CSV: first column is the category or x label, each further column is a series.
Bars accept exactly one series and always start at zero.
Use --x-axis date with a line chart for strictly increasing ISO calendar dates;
otherwise rows are categorical and equally spaced. Missing data is rejected. Series are labelled at the end of each line; values
are printed on bars. --highlight puts one category (bars) or series (lines) in
the accent colour and the rest in grey. --light/--dark choose the palette.
"""
import argparse
import csv
import math
import re
from datetime import date
from xml.sax.saxutils import escape

PALETTES = {
    "light": {"bg": "#f3eee6", "ink": "#2a2420", "muted": "#6f5f57", "grid": "#d9cdbd", "accent": "#795333", "grey": "#b3a89c"},
    "dark": {"bg": "#171311", "ink": "#f3eee6", "muted": "#cfc5b8", "grid": "#3a322c", "accent": "#b98d5c", "grey": "#6f655d"},
}


def nice_max(v):
    if v <= 0:
        return 1
    exp = 10 ** math.floor(math.log10(v))
    for m in (1, 2, 2.5, 5, 10):
        if m * exp >= v:
            return m * exp
    return 10 * exp


def fmt(v):
    return f"{v:,.0f}" if abs(v) >= 100 or float(v).is_integer() else f"{v:,.1f}"


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows or len(rows[0]) < 2:
        raise ValueError("CSV needs a label column and at least one series")
    header = [name.strip() for name in rows[0]]
    if not all(header) or len(set(header[1:])) != len(header[1:]):
        raise ValueError("series names must be non-empty and unique")
    labels, series = [], {name: [] for name in header[1:]}
    for line, row in enumerate(rows[1:], 2):
        if not row:
            continue
        if len(row) != len(header) or not row[0].strip():
            raise ValueError(f"row {line}: expected a label and {len(header) - 1} values")
        labels.append(row[0].strip())
        for name, raw in zip(header[1:], row[1:]):
            try:
                value = float(raw)
            except (ValueError, OverflowError):
                raise ValueError(f"row {line}, {name}: missing or non-numeric value") from None
            if not math.isfinite(value):
                raise ValueError(f"row {line}, {name}: non-finite value")
            series[name].append(value)
    if not labels:
        raise ValueError("CSV has no data rows")
    return labels, series


def date_positions(labels):
    days = []
    for label in labels:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", label):
            raise ValueError("date axis requires YYYY-MM-DD labels")
        days.append(date.fromisoformat(label).toordinal())
    if len(days) < 2 or any(b <= a for a, b in zip(days, days[1:])):
        raise ValueError("date axis requires at least two strictly increasing dates")
    return [(day - days[0]) / (days[-1] - days[0]) for day in days]


def text(x, y, s, size, fill, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Jost, Helvetica, Arial, sans-serif" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>')


def chart(labels, series, kind, title, units, source, highlight, theme, w=960, h=600, x_axis="category"):
    if kind != "line" and len(series) != 1:
        raise ValueError("bar charts require exactly one series; use a grouped-bar renderer")
    if x_axis == "date" and kind != "line":
        raise ValueError("date axis is available only for line charts")
    positions = date_positions(labels) if x_axis == "date" else None
    p = PALETTES[theme]
    left, right, top, bottom = (190 if kind == "hbar" else 80), 140, 110, 90
    pw, ph = w - left - right, h - top - bottom
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">',
           f"<title>{escape(title)}</title>", f'<rect width="{w}" height="{h}" fill="{p["bg"]}"/>',
           text(left, 52, title, 28, p["ink"], weight=500)]
    if units:
        out.append(text(left, 82, units, 16, p["muted"]))
    values = [v for s in series.values() for v in s]
    if kind != "line" and min(values) < 0:
        raise SystemExit("bar charts here assume values of zero or more")
    vmax = nice_max(max(values))
    vmin = 0 if kind != "line" else min(0, min(values))
    ticks = [vmin + (vmax - vmin) * i / 4 for i in range(5)]

    if kind == "hbar":
        name, data = next(iter(series.items()))
        band = ph / len(labels)
        for t in ticks:
            x = left + pw * (t - vmin) / (vmax - vmin)
            out.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top + ph}" stroke="{p["grid"]}" stroke-width="1"/>')
            out.append(text(x, top + ph + 24, fmt(t), 14, p["muted"], "middle"))
        for i, (lab, v) in enumerate(zip(labels, data)):
            y = top + i * band + band * 0.15
            bw = pw * v / vmax
            col = p["accent"] if (highlight is None or lab == highlight) else p["grey"]
            out.append(f'<rect x="{left}" y="{y:.1f}" width="{bw:.1f}" height="{band * 0.7:.1f}" fill="{col}"/>')
            out.append(text(left - 12, y + band * 0.45, lab, 16, p["ink"], "end"))
            out.append(text(left + bw + 8, y + band * 0.45, fmt(v), 15, p["ink"]))
    elif kind == "bar":
        name, data = next(iter(series.items()))
        band = pw / len(labels)
        for t in ticks:
            y = top + ph - ph * t / vmax
            out.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + pw}" y2="{y:.1f}" stroke="{p["grid"]}" stroke-width="1"/>')
            out.append(text(left - 10, y + 5, fmt(t), 14, p["muted"], "end"))
        for i, (lab, v) in enumerate(zip(labels, data)):
            bh = ph * v / vmax
            x = left + i * band + band * 0.15
            col = p["accent"] if (highlight is None or lab == highlight) else p["grey"]
            out.append(f'<rect x="{x:.1f}" y="{top + ph - bh:.1f}" width="{band * 0.7:.1f}" height="{bh:.1f}" fill="{col}"/>')
            out.append(text(x + band * 0.35, top + ph - bh - 8, fmt(v), 15, p["ink"], "middle"))
            out.append(text(x + band * 0.35, top + ph + 24, lab, 15, p["ink"], "middle"))
    else:
        n = len(labels)
        def xy(i, v):
            return left + pw * (positions[i] if positions is not None else i / max(1, n - 1)), top + ph - ph * (v - vmin) / (vmax - vmin)
        for t in ticks:
            _, y = xy(0, t)
            out.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + pw}" y2="{y:.1f}" stroke="{p["grid"]}" stroke-width="1"/>')
            out.append(text(left - 10, y + 5, fmt(t), 14, p["muted"], "end"))
        step = max(1, n // 8)
        for i, lab in enumerate(labels):
            if i % step == 0 or i == n - 1:
                x, _ = xy(i, vmin)
                out.append(text(x, top + ph + 24, lab, 14, p["muted"], "middle"))
        for name, data in series.items():
            col = p["accent"] if (highlight is None or name == highlight) else p["grey"]
            width = 4 if col == p["accent"] else 2.5
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(i, v) for i, v in enumerate(data)))
            out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')
            ex, ey = xy(n - 1, data[-1])
            out.append(text(ex + 10, ey + 5, f"{name} {fmt(data[-1])}", 16, col, weight=500))
    if source:
        out.append(text(left, h - 28, f"Source: {source}", 14, p["muted"]))
    out.append("</svg>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--kind", choices=["bar", "hbar", "line"], default="bar")
    ap.add_argument("--x-axis", choices=["category", "date"], default="category")
    ap.add_argument("--title", required=True)
    ap.add_argument("--units", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--highlight")
    ap.add_argument("--theme", choices=sorted(PALETTES), default="light")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    try:
        labels, series = read(args.csv)
        svg = chart(labels, series, args.kind, args.title, args.units, args.source, args.highlight, args.theme, x_axis=args.x_axis)
    except (OSError, ValueError, OverflowError, csv.Error) as exc:
        ap.error(str(exc))
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg + "\n")
    print(f"wrote {args.out}: {args.kind}, {len(labels)} points, {len(series)} series")


if __name__ == "__main__":
    main()
