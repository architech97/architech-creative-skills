#!/usr/bin/env python3
"""CSV to a house-style SVG chart (bars or lines), standard library only.

    python3 svg_chart.py data.csv --kind bar --title "..." --units "m2" --source "..." --out chart.svg
    python3 svg_chart.py data.csv --kind hbar --highlight Kitchen --out areas.svg
    python3 svg_chart.py data.csv --kind line --highlight After --out energy.svg

CSV: first column is the category or x label, each further column is a series.
Bars always start at zero. Series are labelled at the end of each line; values
are printed on bars. --highlight puts one category (bars) or series (lines) in
the accent colour and the rest in grey. --light/--dark choose the palette.
"""
import argparse
import csv
import math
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
    header, body = rows[0], [r for r in rows[1:] if r]
    labels = [r[0] for r in body]
    series = {name: [float(r[i]) for r in body] for i, name in enumerate(header[1:], 1)}
    return labels, series


def text(x, y, s, size, fill, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="Jost, Helvetica, Arial, sans-serif" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>')


def chart(labels, series, kind, title, units, source, highlight, theme, w=960, h=600):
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
            return left + pw * i / max(1, n - 1), top + ph - ph * (v - vmin) / (vmax - vmin)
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
    ap.add_argument("--title", required=True)
    ap.add_argument("--units", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--highlight")
    ap.add_argument("--theme", choices=sorted(PALETTES), default="light")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    labels, series = read(args.csv)
    svg = chart(labels, series, args.kind, args.title, args.units, args.source, args.highlight, args.theme)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg + "\n")
    print(f"wrote {args.out}: {args.kind}, {len(labels)} points, {len(series)} series")


if __name__ == "__main__":
    main()
