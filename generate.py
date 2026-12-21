#!/usr/bin/env python3
"""Generate SVG figures of Chip's pinwheel double-trefoil.

Pure Python 3, no dependencies. Writes images/canonical.svg and
images/two-handednesses.svg next to this script.

Geometry (inner tip distance = 1, centre O at the origin, y up):
  outer tips at distance sqrt(3), directions 90, -30, -150 degrees;
  inner tips at distance 1, directions 60, -60, 180 degrees
  (inner trefoil rotated 30 degrees clockwise from the outer).
All nine arcs have radius 1.
"""
import math
import os

OUTER_ANGLES = [90, -30, -150]          # E', D, A
INNER_ANGLES = [60, -60, 180]           # E, B, C  (paired: D-E, A-B, E'-C)
PAIRS = [(2, 1), (1, 0), (0, 2)]        # (outer index, inner index): A-B, D-E, E'-C


def pt(dist, deg):
    r = math.radians(deg)
    return (dist * math.cos(r), dist * math.sin(r))


def circle_center(p, q, r):
    """Centre of the circle through three points."""
    d = 2 * (p[0] * (q[1] - r[1]) + q[0] * (r[1] - p[1]) + r[0] * (p[1] - q[1]))
    ux = ((p[0]**2 + p[1]**2) * (q[1] - r[1]) + (q[0]**2 + q[1]**2) * (r[1] - p[1])
          + (r[0]**2 + r[1]**2) * (p[1] - q[1])) / d
    uy = ((p[0]**2 + p[1]**2) * (r[0] - q[0]) + (q[0]**2 + q[1]**2) * (p[0] - r[0])
          + (r[0]**2 + r[1]**2) * (q[0] - p[0])) / d
    return (ux, uy)


def arc_points(p, via, q, n=64):
    """Sample the circular arc from p to q passing through via."""
    c = circle_center(p, via, q)
    a0 = math.atan2(p[1] - c[1], p[0] - c[0])
    av = math.atan2(via[1] - c[1], via[0] - c[0])
    a1 = math.atan2(q[1] - c[1], q[0] - c[0])
    # choose direction (ccw positive) that passes through av
    def norm(a):
        return a % (2 * math.pi)
    if norm(av - a0) < norm(a1 - a0):
        sweep = norm(a1 - a0)
    else:
        sweep = -norm(a0 - a1)
    rad = math.hypot(p[0] - c[0], p[1] - c[1])
    return [(c[0] + rad * math.cos(a0 + sweep * i / n),
             c[1] + rad * math.sin(a0 + sweep * i / n)) for i in range(n + 1)]


def outer_arc_points(tip, shared_center):
    """Arc from O to an outer tip, radius 1, bulging opposite the shared arc."""
    # two unit circles through O and tip; pick the centre != shared_center
    mid = (tip[0] / 2, tip[1] / 2)
    d = math.hypot(*tip)
    h = math.sqrt(max(0.0, 1 - (d / 2) ** 2))
    perp = (-tip[1] / d, tip[0] / d)
    cands = [(mid[0] + h * perp[0], mid[1] + h * perp[1]),
             (mid[0] - h * perp[0], mid[1] - h * perp[1])]
    center = max(cands, key=lambda c: math.hypot(c[0] - shared_center[0],
                                                 c[1] - shared_center[1]))
    # via point: far side of the chord from the centre
    via = (mid[0] + (mid[0] - center[0]), mid[1] + (mid[1] - center[1]))
    # scale via onto the circle
    v = (via[0] - center[0], via[1] - center[1])
    vl = math.hypot(*v)
    via = (center[0] + v[0] / vl, center[1] + v[1] / vl)
    return arc_points((0.0, 0.0), via, tip)


def figure_paths(mirror=False):
    """Return list of (colour, points) for the nine arcs."""
    outer = [pt(math.sqrt(3), a) for a in OUTER_ANGLES]
    inner = [pt(1.0, a) for a in INNER_ANGLES]
    o = (0.0, 0.0)
    paths = []
    shared_centers = {}
    for oi, ii in PAIRS:  # shared arcs, drawn blue
        shared_centers[oi] = circle_center(outer[oi], o, inner[ii])
        paths.append(("#2456c8", arc_points(outer[oi], o, inner[ii])))
    for oi in range(3):   # outer arcs, blue
        paths.append(("#2456c8", outer_arc_points(outer[oi], shared_centers[oi])))
    for i in range(3):    # inner arcs, red
        paths.append(("#c82a2a", arc_points(inner[i], o, inner[(i + 1) % 3])))
    if mirror:
        paths = [(col, [(-x, y) for x, y in pts]) for col, pts in paths]
    return paths


def to_svg(panels, size=640):
    """panels: list of path-lists, drawn side by side. y is flipped for SVG."""
    scale = size / 4.4
    width = size * len(panels)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{size}" '
           f'viewBox="0 0 {width} {size}">',
           '<rect width="100%" height="100%" fill="white"/>']
    for k, paths in enumerate(panels):
        cx, cy = size * k + size / 2, size / 2
        for col, pts in paths:
            d = "M " + " L ".join(f"{cx + scale * x:.2f} {cy - scale * y:.2f}"
                                  for x, y in pts)
            out.append(f'<path d="{d}" fill="none" stroke="{col}" '
                       f'stroke-width="3" stroke-linecap="round"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#c82a2a"/>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    img = os.path.join(here, "images")
    os.makedirs(img, exist_ok=True)
    with open(os.path.join(img, "canonical.svg"), "w") as f:
        f.write(to_svg([figure_paths()]))
    with open(os.path.join(img, "two-handednesses.svg"), "w") as f:
        f.write(to_svg([figure_paths(), figure_paths(mirror=True)]))
    print("wrote images/canonical.svg and images/two-handednesses.svg")


if __name__ == "__main__":
    main()
