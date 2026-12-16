#!/usr/bin/env python3
"""Search the pack's curated design data: styles, colour palettes and font pairings.

    python3 design_search.py "warm premium architecture"            # best matches in every kind
    python3 design_search.py "dashboard dark" --kind palettes --top 3
    python3 design_search.py --id brass-paper --css                  # CSS variables for one palette
    python3 design_search.py "editorial" --json                      # machine-readable for agents

Data lives in ../data/design-data.json. Palette results include WCAG contrast for text
and accent on the background, so a pick that fails AA is flagged before it is used.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "design-data.json")


def lum(h):
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return round((x + 0.05) / (y + 0.05), 2)


def words(s):
    return set(re.findall(r"[a-z0-9]+", s.lower()))


def haystack(kind, item):
    if kind == "styles":
        parts = [item["id"], item["name"], item["summary"]] + item["use_for"] + item["mood"]
    elif kind == "palettes":
        parts = [item["id"], item["name"]] + item["tags"]
    else:
        parts = [item["id"], item["display"], item["text"], item["note"]] + item["tags"]
    return " ".join(parts)


def score(query, kind, item):
    q = words(query)
    if not q:
        return 1.0
    hay = haystack(kind, item).lower()
    hw = words(hay)
    s = sum(2.0 if w in hw else (1.0 if w in hay else 0.0) for w in q)
    tags = set(item.get("tags", []) + item.get("mood", []) + item.get("use_for", []))
    s += sum(1.0 for w in q if w in {t.lower() for t in tags})
    return s


def enrich(kind, item):
    item = dict(item)
    if kind == "palettes":
        c = item["colors"]
        item["contrast"] = {"text_on_background": ratio(c["text"], c["background"]),
                            "accent_on_background": ratio(c["accent"], c["background"]),
                            "muted_on_background": ratio(c["muted"], c["background"])}
        item["accent_text_ok"] = item["contrast"]["accent_on_background"] >= 4.5
    return item


def css(p):
    c = p["colors"]
    lines = [":root {"] + ["  --color-%s: %s;" % (k, v) for k, v in c.items()] + ["}"]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--kind", choices=["styles", "palettes", "fonts", "all"], default="all")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--id", help="return one entry by id")
    ap.add_argument("--css", action="store_true", help="with --id of a palette, print CSS variables")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--data", default=DATA)
    a = ap.parse_args()
    with open(a.data, encoding="utf-8") as f:
        data = json.load(f)
    kinds = ["styles", "palettes", "fonts"] if a.kind == "all" else [a.kind]

    if a.id:
        for k in kinds:
            for item in data[k]:
                if item["id"] == a.id:
                    item = enrich(k, item)
                    if a.css and k == "palettes":
                        print(css(item))
                    else:
                        print(json.dumps(item, indent=1))
                    return
        sys.exit("no entry with id %r" % a.id)

    result = {}
    for k in kinds:
        ranked = sorted(data[k], key=lambda it: -score(a.query, k, it))
        ranked = [it for it in ranked if score(a.query, k, it) > 0][:a.top]
        result[k] = [enrich(k, it) for it in ranked]
    if a.json:
        print(json.dumps(result, indent=1))
        return
    for k, items in result.items():
        print("== %s ==" % k)
        if not items:
            print("  (no match; try broader words)")
        for it in items:
            if k == "styles":
                print("  %-20s %s\n  %20s avoid: %s" % (it["id"], it["summary"], "", "; ".join(it["avoid"])))
            elif k == "palettes":
                c, r = it["colors"], it["contrast"]
                flag = "" if it["accent_text_ok"] else "  (accent: large text or fills only)"
                print("  %-20s bg %s text %s accent %s | text %.1f:1 accent %.1f:1%s" % (
                    it["id"], c["background"], c["text"], c["accent"], r["text_on_background"], r["accent_on_background"], flag))
            else:
                print("  %-26s %s + %s - %s" % (it["id"], it["display"], it["text"], it["note"]))


if __name__ == "__main__":
    main()
