#!/usr/bin/env python3
"""Write an SVG layout grid for a named format: margins, columns, baseline, safe zones.

    python3 layout_grid.py feed --out grid.svg
    python3 layout_grid.py a3 --columns 6 --out a3.svg

Formats: feed (1080x1350), story (1080x1920), landscape (1920x1080),
thumbnail (1280x720), a4, a3, a2 (mm, with 3 mm bleed shown).
Place the SVG on a locked layer under the design and delete it before export.
"""
import argparse

FORMATS = {
    # name: (width, height, unit, margin, columns, gutter, baseline, safe_top, safe_bottom, bleed)
    "feed": (1080, 1350, "px", 72, 6, 24, 12, 0, 0, 0),
    "story": (1080, 1920, "px", 72, 4, 24, 12, 250, 340, 0),
    "landscape": (1920, 1080, "px", 96, 12, 24, 12, 0, 0, 0),
    "thumbnail": (1280, 720, "px", 64, 12, 16, 8, 0, 0, 0),
    "a4": (210, 297, "mm", 12.6, 6, 4, 7.4, 0, 0, 3),
    "a3": (297, 420, "mm", 17.8, 6, 4, 10.5, 0, 0, 3),
    "a2": (420, 594, "mm", 25.2, 6, 6, 14.9, 0, 0, 3),
}


def build(name, columns=None):
    w, h, unit, m, cols, gut, base, st, sb, bleed = FORMATS[name]
    cols = columns or cols
    col_w = (w - 2 * m - (cols - 1) * gut) / cols
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 2 * bleed}{unit}" height="{h + 2 * bleed}{unit}" '
             f'viewBox="{-bleed} {-bleed} {w + 2 * bleed} {h + 2 * bleed}">',
             f'<title>{name} grid: {cols} columns, margin {m}{unit}, gutter {gut}{unit}, baseline {base}{unit}</title>']
    if bleed:
        parts.append(f'<rect x="{-bleed}" y="{-bleed}" width="{w + 2 * bleed}" height="{h + 2 * bleed}" fill="none" stroke="#e5484d" stroke-width="0.4" stroke-dasharray="2 2"/>')
    parts.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="#222" stroke-width="{0.5 if unit == "mm" else 2}"/>')
    y = m
    while y <= h - m:
        parts.append(f'<line x1="{m}" y1="{y:.2f}" x2="{w - m}" y2="{y:.2f}" stroke="#6aa9ff" stroke-opacity="0.25" stroke-width="{0.15 if unit == "mm" else 1}"/>')
        y += base
    for i in range(cols):
        x = m + i * (col_w + gut)
        parts.append(f'<rect x="{x:.2f}" y="{m}" width="{col_w:.2f}" height="{h - 2 * m}" fill="#ff4d8d" fill-opacity="0.08" stroke="#ff4d8d" stroke-opacity="0.5" stroke-width="{0.2 if unit == "mm" else 1}"/>')
    if st:
        parts.append(f'<rect x="0" y="0" width="{w}" height="{st}" fill="#000" fill-opacity="0.18"/>')
    if sb:
        parts.append(f'<rect x="0" y="{h - sb}" width="{w}" height="{sb}" fill="#000" fill-opacity="0.18"/>')
    parts.append("</svg>")
    return "\n".join(parts), {"columns": cols, "column_width": round(col_w, 2), "unit": unit}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("format", choices=sorted(FORMATS))
    ap.add_argument("--columns", type=int)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    svg, info = build(args.format, args.columns)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg + "\n")
    print(f"wrote {args.out}: {info['columns']} columns of {info['column_width']} {info['unit']}")


if __name__ == "__main__":
    main()
