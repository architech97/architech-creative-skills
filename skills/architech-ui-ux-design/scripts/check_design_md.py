#!/usr/bin/env python3
"""Lint a DESIGN.md for machine-readable tokens, roles and contrast.

    python3 check_design_md.py DESIGN.md [--json]

Reads a documented, limited YAML subset in front matter and fenced yaml blocks (standard library only).
Fails when colour or type tokens are missing, a colour has no role in the
prose, a `{token.path}` reference is broken, or a declared opaque text pair is below 4.5:1. This conservative checker does not infer font sizes or composite transparency. Exit 1
on any failure. This is a local structure check, not a brand approval.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
REF = re.compile(r"\{([a-zA-Z0-9_.-]+)\}")
FENCE = re.compile(r"```(?:yaml|yml)\n(.*?)```", re.S)
FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)


def lum(hexstr):
    h = hexstr.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def parse_scalar(raw):
    value = raw.strip()
    if not value:
        return ""
    if value[0] in "\"'" and value[-1] == value[0] and len(value) >= 2:
        return value[1:-1]
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [parse_scalar(part) for part in inner.split(",")]
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?\d+\.\d+", value):
        return float(value)
    return value


def parse_yaml(text):
    """Indent-based subset: maps, nested maps, scalars and simple lists."""
    root = {}
    # stack entries: (indent, container, owner_dict, owner_key)
    stack = [(-1, root, None, None)]

    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        _, parent, owner, owner_key = stack[-1]
        if line.startswith("- "):
            item = parse_scalar(line[2:])
            if isinstance(parent, list):
                parent.append(item)
                continue
            if isinstance(parent, dict) and owner is not None and owner_key is not None and not parent:
                bucket = []
                owner[owner_key] = bucket
                stack[-1] = (stack[-1][0], bucket, owner, owner_key)
                bucket.append(item)
                continue
            raise ValueError("list item without a key")
        if ":" not in line:
            raise ValueError(f"cannot parse YAML line: {line}")
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        if not isinstance(parent, dict):
            raise ValueError(f"map entry under a list: {line}")
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", key) or key in parent:
            raise ValueError(f"invalid or duplicate key: {key}")
        if rest == "":
            child = {}
            parent[key] = child
            stack.append((indent, child, parent, key))
        else:
            parent[key] = parse_scalar(rest)
    return root


def merge(dst, src):
    for key, value in src.items():
        if key in dst and isinstance(dst[key], dict) and isinstance(value, dict):
            merge(dst[key], value)
        elif key in dst:
            raise ValueError(f"duplicate token key {key}")
        else:
            dst[key] = value
    return dst


def flatten(node, prefix=""):
    out = {}
    if isinstance(node, dict):
        for key, value in node.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if isinstance(value, dict):
                out.update(flatten(value, path))
            else:
                out[path] = value
    return out


def collect_yaml(text):
    chunks = []
    front = FRONT.match(text)
    body = text
    if front:
        chunks.append(front.group(1))
        body = text[front.end():]
    chunks.extend(FENCE.findall(body))
    tree = {}
    for chunk in chunks:
        merge(tree, parse_yaml(chunk))
    return tree, body if front else text


def colour_map(tree):
    colours = {}
    raw = tree.get("colors") or tree.get("colours") or {}
    for path, value in flatten(raw, "colors").items():
        if isinstance(value, str):
            colours[path] = value
            colours[path.split(".", 1)[-1]] = value
    return colours


def check(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as err:
        return [f"cannot read design file: {err}"], []
    fails = []
    notes = []
    try:
        tree, prose = collect_yaml(text)
    except ValueError as err:
        return [f"YAML: {err}"], []

    raw_colours = tree.get("colors", tree.get("colours"))
    if not isinstance(raw_colours, dict) or not raw_colours:
        fails.append("colors must be a nonempty token map")
    colours = colour_map(tree)
    for name, value in flatten(tree.get("colors") or tree.get("colours") or {}).items():
        if not isinstance(value, str) or not HEX.fullmatch(value):
            fails.append(f"colour {name} must be an opaque #RGB or #RRGGBB token")
    hex_colours = {k: v for k, v in colours.items() if isinstance(v, str) and HEX.match(v)}
    if len({v.lower() for v in hex_colours.values()}) < 3:
        fails.append("need at least three hex colour tokens in YAML")

    typography = tree.get("typography")
    if not isinstance(typography, dict) or not typography:
        fails.append("need a typography token map with fontFamily values")
    else:
        families = [v for k, v in flatten(typography).items() if k.endswith("fontFamily") or k == "fontFamily"]
        if not families or any(not isinstance(v, str) or not v.strip() for v in families):
            fails.append("typography tokens need nonempty fontFamily text")

    prose_l = prose.lower()
    named = 0
    for name, value in hex_colours.items():
        short = name.split(".")[-1]
        if short.lower() in prose_l or value.lower() in prose_l:
            named += 1
        else:
            notes.append(f"colour {short} ({value}) has no role in the prose")
    if hex_colours and named == 0:
        fails.append("prose never names a colour token or its hex value")

    flat = flatten(tree)
    for ref in REF.findall(prose):
        if ref not in flat and ref not in colours:
            fails.append(f"broken token reference {{{ref}}}")

    pairs = tree.get("pairs", [])
    if not isinstance(pairs, list):
        fails.append("pairs must be a list of foreground/background pairs")
        pairs = []
    if not pairs:
        notes.append("no pairs listed; contrast of text tokens was not checked")
    for pair in pairs:
        if not isinstance(pair, list) or len(pair) != 2:
            fails.append(f"pair {pair!r} should be [foreground, background]")
            continue
        fg_name, bg_name = str(pair[0]), str(pair[1])
        fg = colours.get(fg_name) or colours.get(f"colors.{fg_name}")
        bg = colours.get(bg_name) or colours.get(f"colors.{bg_name}")
        if not fg or not bg:
            fails.append(f"pair {fg_name}/{bg_name} names a missing colour token")
            continue
        if not (HEX.match(str(fg)) and HEX.match(str(bg))):
            fails.append(f"pair {fg_name}/{bg_name} is not a hex colour")
            continue
        ratio = contrast(str(fg), str(bg))
        need = 4.5
        if ratio + 1e-9 < need:
            fails.append(f"pair {fg_name}/{bg_name} is {ratio:.2f}:1, under {need}:1")

    if "do not" not in prose_l and "don't" not in prose_l and "never" not in prose_l:
        notes.append("no explicit don't or never; a specific atmosphere usually carries its own limits")
    return fails, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("design")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    fails, notes = check(args.design)
    if args.json:
        print(json.dumps({"ok": not fails, "fails": fails, "notes": notes}, indent=2))
    else:
        for note in notes:
            print(f"NOTE  {note}")
        for fail in fails:
            print(f"FAIL  {fail}")
        print("PASS" if not fails else f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
