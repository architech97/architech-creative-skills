#!/usr/bin/env python3
"""Eased camera keyframes for 3D animation, as JSON plus an SVG plan preview.

    python3 camera_path.py orbit --target 0,0,1 --radius 12 --height 6 --degrees 60 --seconds 6 --out orbit.json --svg orbit.svg
    python3 camera_path.py walk --points "0,-10;0,-2;3,4" --eye 1.6 --speed 1.2 --out walk.json --svg walk.svg
    python3 camera_path.py crane --at 0,0 --from-z 2 --to-z 9 --target 0,6,5 --seconds 6 --out crane.json
    python3 camera_path.py dolly --start 0,-6,1.6 --end 0,-3,1.6 --target 0,0,1.4 --seconds 4 --out dolly.json

Units are metres; Z is up. Output: {"fps", "frames": [{"frame", "position", "target", "lens"}]}.
Easing defaults to "ramp": smooth ease-in over the first 20%, steady cruise, smooth
ease-out over the last 20% (peak speed 1.25x the average). smoothstep, sine and
linear are also available. For walks, --speed is the cruise speed.
Prints the peak speed (m/s) and peak rotation (deg/s) so you can check comfort.
"""
import argparse
import json
import math
import sys


def ease(t, kind, ramp=0.2):
    if kind == "ramp":
        # smooth acceleration over the first and last ramp fraction, steady cruise between
        v = 1.0 / (1.0 - ramp)
        if t < ramp:
            u = t / ramp
            return v * ramp * (u ** 3 - u ** 4 / 2)
        if t > 1 - ramp:
            return 1.0 - ease(1.0 - t, kind, ramp)
        return v * (ramp * 0.5 + (t - ramp))
    if kind == "linear":
        return t
    if kind == "sine":
        return 0.5 - 0.5 * math.cos(math.pi * t)
    return t * t * (3 - 2 * t)


def vec(s, n):
    v = [float(x) for x in s.split(",")]
    if len(v) != n:
        raise SystemExit(f"expected {n} comma-separated numbers, got {s!r}")
    return v


def lerp(a, b, t):
    return [x + (y - x) * t for x, y in zip(a, b)]


def frames_for(seconds, fps):
    return max(2, int(round(seconds * fps)) + 1)


def orbit(a):
    tx, ty, tz = vec(a.target, 3)
    n = frames_for(a.seconds, a.fps)
    out = []
    for i in range(n):
        ang = math.radians(a.start + a.degrees * ease(i / (n - 1), a.ease))
        out.append([tx + a.radius * math.cos(ang), ty + a.radius * math.sin(ang), a.height])
    return [(p, [tx, ty, tz]) for p in out]


def walk(a):
    pts = [vec(p, 2) for p in a.points.split(";")]
    if len(pts) < 2:
        raise SystemExit("walk needs at least two points")
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(seg)
    cruise_share = 0.8 if a.ease == "ramp" else (2 / 3 if a.ease in ("smoothstep", "sine") else 1.0)
    seconds = a.seconds or total / (a.speed * cruise_share)
    n = frames_for(seconds, a.fps)

    def at(d):
        d = min(max(d, 0.0), total)
        for i, L in enumerate(seg):
            if d <= L or i == len(seg) - 1:
                return lerp(pts[i], pts[i + 1], d / L if L else 0)
            d -= L
        return pts[-1]

    res = []
    for i in range(n):
        d = total * ease(i / (n - 1), a.ease)
        p = at(d)
        ahead = at(d + a.look_ahead)
        if math.dist(p, ahead) < 1e-6:
            prev = at(d - 0.5)
            ahead = [p[0] + (p[0] - prev[0]), p[1] + (p[1] - prev[1])]
        res.append(([p[0], p[1], a.eye], [ahead[0], ahead[1], a.eye - 0.05]))
    return res


def crane(a):
    x, y = vec(a.at, 2)
    tgt = vec(a.target, 3)
    n = frames_for(a.seconds, a.fps)
    return [([x, y, a.from_z + (a.to_z - a.from_z) * ease(i / (n - 1), a.ease)], tgt) for i in range(n)]


def dolly(a):
    s, e, tgt = vec(a.start, 3), vec(a.end, 3), vec(a.target, 3)
    n = frames_for(a.seconds, a.fps)
    return [(lerp(s, e, ease(i / (n - 1), a.ease)), tgt) for i in range(n)]


def heading(p, t):
    return math.degrees(math.atan2(t[1] - p[1], t[0] - p[0]))


def comfort(keys, fps):
    vmax = rmax = 0.0
    for (p0, t0), (p1, t1) in zip(keys, keys[1:]):
        vmax = max(vmax, math.dist(p0, p1) * fps)
        dh = (heading(p1, t1) - heading(p0, t0) + 180) % 360 - 180
        rmax = max(rmax, abs(dh) * fps)
    return vmax, rmax


def svg_plan(keys, path, title):
    xs = [k[0][0] for k in keys] + [k[1][0] for k in keys]
    ys = [k[0][1] for k in keys] + [k[1][1] for k in keys]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    span = max(maxx - minx, maxy - miny, 1.0)
    size, pad = 600, 50
    sc = (size - 2 * pad) / span

    def m(x, y):
        return pad + (x - minx) * sc, size - pad - (y - miny) * sc

    pts = " ".join("%.1f,%.1f" % m(k[0][0], k[0][1]) for k in keys)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (size, size, size, size),
             '<rect width="100%" height="100%" fill="#f3eee6"/>',
             '<text x="%d" y="%d" text-anchor="end" font-family="sans-serif" font-size="16" fill="#2a2420">%s</text>' % (size - 20, size - 20, title),
             '<polyline points="%s" fill="none" stroke="#795333" stroke-width="3"/>' % pts]
    step = max(1, len(keys) // 12)
    for k in keys[::step] + [keys[-1]]:
        (px, py), (qx, qy) = m(k[0][0], k[0][1]), m(k[1][0], k[1][1])
        dx, dy = qx - px, qy - py
        L = math.hypot(dx, dy) or 1
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#5b514a" stroke-width="1.5"/>' % (px, py, px + dx / L * 22, py + dy / L * 22))
        parts.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="#2a2420"/>' % (px, py))
    if all(k[1][:2] == keys[0][1][:2] for k in keys):
        tx, ty = m(keys[0][1][0], keys[0][1][1])
        parts.append('<path d="M%.1f %.1fh16M%.1f %.1fv16" stroke="#795333" stroke-width="2"/>' % (tx - 8, ty, tx, ty - 8))
        parts.append('<text x="%.1f" y="%.1f" font-family="sans-serif" font-size="13" fill="#795333">target</text>' % (tx + 10, ty - 10))
    sx, sy = m(keys[0][0][0], keys[0][0][1])
    parts.append('<text x="%.1f" y="%.1f" font-family="sans-serif" font-size="13" fill="#2a2420">start</text>' % (sx + 8, sy - 8))
    bar = 5 if span > 10 else 1
    parts.append('<line x1="20" y1="%d" x2="%.1f" y2="%d" stroke="#2a2420" stroke-width="3"/>' % (size - 20, 20 + bar * sc, size - 20))
    parts.append('<text x="20" y="%d" font-family="sans-serif" font-size="12" fill="#2a2420">%d m</text>' % (size - 28, bar))
    parts.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="move", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--fps", type=int, default=24)
    common.add_argument("--lens", type=float, default=35.0)
    common.add_argument("--ease", choices=["ramp", "smoothstep", "sine", "linear"], default="ramp")
    common.add_argument("--out", required=True)
    common.add_argument("--svg")
    o = sub.add_parser("orbit", parents=[common])
    o.add_argument("--target", required=True)
    o.add_argument("--radius", type=float, required=True)
    o.add_argument("--height", type=float, required=True)
    o.add_argument("--start", type=float, default=-90.0, help="start angle in degrees")
    o.add_argument("--degrees", type=float, default=90.0)
    o.add_argument("--seconds", type=float, default=6.0)
    w = sub.add_parser("walk", parents=[common])
    w.add_argument("--points", required=True, help='plan points "x,y;x,y;..."')
    w.add_argument("--eye", type=float, default=1.6)
    w.add_argument("--speed", type=float, default=1.2)
    w.add_argument("--seconds", type=float, default=0.0, help="override duration")
    w.add_argument("--look-ahead", type=float, default=3.0)
    c = sub.add_parser("crane", parents=[common])
    c.add_argument("--at", required=True)
    c.add_argument("--from-z", type=float, required=True)
    c.add_argument("--to-z", type=float, required=True)
    c.add_argument("--target", required=True)
    c.add_argument("--seconds", type=float, default=6.0)
    d = sub.add_parser("dolly", parents=[common])
    d.add_argument("--start", required=True)
    d.add_argument("--end", required=True)
    d.add_argument("--target", required=True)
    d.add_argument("--seconds", type=float, default=4.0)
    a = ap.parse_args()

    keys = {"orbit": orbit, "walk": walk, "crane": crane, "dolly": dolly}[a.move](a)
    data = {"move": a.move, "fps": a.fps, "units": "m", "up": "z",
            "frames": [{"frame": i + 1, "position": [round(v, 4) for v in p],
                        "target": [round(v, 4) for v in t], "lens": a.lens} for i, (p, t) in enumerate(keys)]}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    vmax, rmax = comfort(keys, a.fps)
    print(f"{a.move}: {len(keys)} frames at {a.fps} fps ({(len(keys) - 1) / a.fps:.1f} s); "
          f"peak speed {vmax:.2f} m/s; peak rotation {rmax:.1f} deg/s")
    if rmax > 20:
        print("warning: rotation above about 20 deg/s may feel fast; lengthen the move", file=sys.stderr)
    if a.svg:
        svg_plan(keys, a.svg, f"{a.move} - plan preview")
        print(f"wrote {a.out} and {a.svg}")
    else:
        print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
