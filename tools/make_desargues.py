#!/usr/bin/env python3
"""Draw Desargues's theorem, which Abdullah Uyu's graduation project
formalized in Lean.

Two triangles in perspective from a point have their three pairs of
corresponding sides meeting on one line, the axis.

    python3 tools/make_desargues.py

Writes two drawings:

- assets/configuration.svg, for the maths panel of the home page. style.css
  gives it its colours.
- assets/desargues.svg (600 x 400, the aspect ratio of the photographs), the
  same theorem on a dark plate, in the ef-elea-dark spectrum of the YouTube
  banner. The WhatsApp pictures use it.

The figures are computed, not traced: the second triangle is the first seen
from the centre, each vertex pushed out along its ray, and the three meeting
points come out collinear because the theorem says so; theorem() checks it.
"""
from math import hypot
from pathlib import Path

WIDTH, HEIGHT = 600, 400

# Luminous ef-elea-dark studio palette (consistent across light & dark page themes).
BG = "#191d1c"
GRID = "#eaf2ef"
MUTED = "#8fa2b2"
GREEN = "#50cf89"
GREEN_WARMER = "#7fca5a"
CYAN = "#6fcfd2"
GOLD = "#e0b02f"
ROSE = "#f59acf"
CORAL = "#ff7a5f"
LAVENDER = "#cfaaff"
INK = "#eaf2ef"

# The centre, the first triangle and how far out along each ray the second
# triangle's vertices lie; chosen so that every point falls well inside.
CENTRE = (58, 196)
TRIANGLE = ((218, 282), (118, 250), (226, 194))
RATIOS = (1.84, 2.52, 1.44)


def meet(p, q, r, s):
    """The intersection of the line pq with the line rs."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p, q, r, s
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def along(p, q, t):
    """The point p + t(q - p)."""
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def nearer(p, v, w):
    """Of v and w, the one nearer to p."""
    return min((v, w), key=lambda u: dist(u, p))


def num(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def line(p, q, cls):
    return (f'<line class="{cls}" x1="{num(p[0])}" y1="{num(p[1])}" '
            f'x2="{num(q[0])}" y2="{num(q[1])}"/>')


def dot(p, cls, r):
    return f'<circle class="{cls}" cx="{num(p[0])}" cy="{num(p[1])}" r="{r}"/>'


SIDES = ((0, 1), (1, 2), (2, 0))


def theorem(centre, first, ratios):
    """The second triangle and the points where corresponding sides meet."""
    second = tuple(along(centre, v, t) for v, t in zip(first, ratios))
    hits = [meet(first[i], first[j], second[i], second[j]) for i, j in SIDES]
    (x1, y1), (x2, y2), (x3, y3) = hits
    area = abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1))
    assert area < 1e-6 * WIDTH * HEIGHT, "the meeting points are not collinear"
    return second, hits


def configuration():
    """The theorem on the maths panel of the home page. Corresponding sides
    share a colour, so each colour can be seen to meet on the axis."""
    centre, first = (106, 464), ((302, 474), (468, 390), (356, 311))
    second, hits = theorem(centre, first, (2.39, 1.69, 1.38))
    points = [centre, *first, *second, *hits]
    margin = 34
    left, top = (min(p[k] for p in points) - margin for k in (0, 1))
    right, bottom = (max(p[k] for p in points) + margin for k in (0, 1))

    shapes = []
    for tri, cls in ((first, "near"), (second, "far")):
        corners = " ".join(f"{num(x)},{num(y)}" for x, y in tri)
        shapes.append(f'<polygon class="{cls}" points="{corners}"/>')
    shapes += [line(centre, v, "ray") for v in second]
    # The axis runs on past the frame, to the edges of the panel.
    shapes.append(line(along(hits[0], hits[1], -9), along(hits[0], hits[1], 9), "axis"))
    for (i, j), hit, field in zip(SIDES, hits, ("maths", "computing", "art")):
        for tri in (first, second):
            start = max((tri[i], tri[j]), key=lambda v: dist(v, hit))
            shapes.append(line(start, hit, field))
    box = " ".join(num(v) for v in (left, top, right - left, bottom - top))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" '
            f'stroke-linecap="round">{"".join(shapes)}</svg>\n')


def figure(centre, triangle, ratios):
    """The SVG of the theorem on its dark plate."""
    first = triangle
    second, hits = theorem(centre, first, ratios)

    # The axis runs through the outermost meeting points, edge to edge.
    ends = max(((p, q) for p in hits for q in hits),
               key=lambda pq: (pq[0][0] - pq[1][0]) ** 2 + (pq[0][1] - pq[1][1]) ** 2)
    if abs(ends[1][1] - ends[0][1]) > abs(ends[1][0] - ends[0][0]):
        edges = ((0, 0), (WIDTH, 0)), ((0, HEIGHT), (WIDTH, HEIGHT))
    else:
        edges = ((0, 0), (0, HEIGHT)), ((WIDTH, 0), (WIDTH, HEIGHT))
    axis = [meet(*ends, *edge) for edge in edges]

    # Subtle ambient coordinate grid.
    grid_lines = []
    for x in range(40, WIDTH, 40):
        grid_lines.append(f'<line class="grid" x1="{x}" y1="0" x2="{x}" y2="{HEIGHT}"/>')
    for y in range(40, HEIGHT, 40):
        grid_lines.append(f'<line class="grid" x1="0" y1="{y}" x2="{WIDTH}" y2="{y}"/>')

    defs = f"""<defs>
<radialGradient id="g-bg" cx="24%" cy="52%" r="76%">
  <stop offset="0%" stop-color="#22322c"/>
  <stop offset="52%" stop-color="#191e1d"/>
  <stop offset="100%" stop-color="#141817"/>
</radialGradient>
<radialGradient id="g-aura-1" cx="76%" cy="22%" r="48%">
  <stop offset="0%" stop-color="{CYAN}" stop-opacity=".18"/>
  <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="g-aura-2" cx="20%" cy="80%" r="44%">
  <stop offset="0%" stop-color="{LAVENDER}" stop-opacity=".14"/>
  <stop offset="100%" stop-color="{LAVENDER}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="g-axis" x1="0%" y1="0%" x2="100%" y2="100%">
  <stop offset="0%" stop-color="{GOLD}"/>
  <stop offset="50%" stop-color="{GREEN_WARMER}"/>
  <stop offset="100%" stop-color="{CYAN}"/>
</linearGradient>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
  <feGaussianBlur stdDeviation="3.2" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>"""

    shapes = [
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#g-bg)"/>',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#g-aura-1)"/>',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#g-aura-2)"/>',
        *grid_lines,
        # Soft halo under the Desargues axis + crisp luminous axis.
        f'<line class="axis-glow" x1="{num(axis[0][0])}" y1="{num(axis[0][1])}" '
        f'x2="{num(axis[1][0])}" y2="{num(axis[1][1])}" filter="url(#glow)"/>',
        line(*axis, "axis"),
    ]

    # Perspective rays from the centre through pairs of corresponding vertices.
    shapes += [line(centre, along(centre, v, 1.15), "ray") for v in second]

    # Corresponding sides extended to meet on the Desargues axis.
    for (i, j), hit in zip(SIDES, hits):
        for tri in (first, second):
            shapes.append(line(nearer(hit, tri[i], tri[j]), hit, "ext"))

    # Two perspective triangles in translucent emerald and cyan.
    pts1 = " ".join(f"{num(x)},{num(y)}" for x, y in first)
    pts2 = " ".join(f"{num(x)},{num(y)}" for x, y in second)
    shapes.append(f'<polygon class="tri1" points="{pts1}"/>')
    shapes.append(f'<polygon class="tri2" points="{pts2}"/>')

    # Vertices of both triangles.
    shapes += [dot(v, "pt1", 4.2) for v in first]
    shapes += [dot(v, "pt2", 4.2) for v in second]

    # Perspective centre with luminous ring.
    shapes.append(dot(centre, "centre-ring", 11))
    shapes.append(dot(centre, "centre", 5.2))

    # Collinear intersection points on the axis with glow halos.
    for hit in hits:
        shapes.append(dot(hit, "hit-ring", 10.5))
        shapes.append(dot(hit, "hit", 5.2))

    style = (
        "line,polygon{fill:none;stroke-linecap:round;stroke-linejoin:round}"
        f".grid{{stroke:{GRID};stroke-width:.7;opacity:.05}}"
        f".ray{{stroke:{MUTED};stroke-width:1.25;opacity:.48}}"
        f".ext{{stroke:{LAVENDER};stroke-width:1.35;stroke-dasharray:4 5;opacity:.65}}"
        f".tri1{{fill:{GREEN};fill-opacity:.14;stroke:{GREEN};stroke-width:2.3}}"
        f".tri2{{fill:{CYAN};fill-opacity:.14;stroke:{CYAN};stroke-width:2.3}}"
        f".axis-glow{{stroke:url(#g-axis);stroke-width:5.5;opacity:.45}}"
        f".axis{{stroke:url(#g-axis);stroke-width:2.6}}"
        f".pt1{{fill:{INK};stroke:{GREEN};stroke-width:1.6}}"
        f".pt2{{fill:{INK};stroke:{CYAN};stroke-width:1.6}}"
        f".centre-ring{{fill:{CORAL};fill-opacity:.16;stroke:{CORAL};stroke-width:1.2;opacity:.85}}"
        f".centre{{fill:{CORAL}}}"
        f".hit-ring{{fill:{GOLD};fill-opacity:.18;stroke:{GOLD};stroke-width:1.2;opacity:.85}}"
        f".hit{{fill:{GOLD}}}"
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
            f'width="{WIDTH}" height="{HEIGHT}">{defs}<style>{style}</style>'
            + "".join(shapes) + "</svg>\n")


def main() -> None:
    assets = Path(__file__).resolve().parent.parent / "assets"
    for name, drawing in (("configuration", configuration()),
                          ("desargues", figure(CENTRE, TRIANGLE, RATIOS))):
        (assets / f"{name}.svg").write_text(drawing)
        print(f"wrote assets/{name}.svg")


if __name__ == "__main__":
    main()
