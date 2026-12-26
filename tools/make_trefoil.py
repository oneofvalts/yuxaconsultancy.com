#!/usr/bin/env python3
"""Draw the trefoil knot that opens the home page: one closed tube whose three
arcs are made of a different material for each field.

    python3 tools/make_trefoil.py

- maths: the coordinate mesh of the surface;
- computing: cells of rule 110, space along the arc and time across it;
- art: wood grain running around two knots.

Writes assets/trefoil.svg. The drawing is computed and the hidden lines are
left out, so it needs neither a background nor masks. Each arc is a group
painted in currentColor: style.css gives the arcs their colours in the light
and the dark theme, and drawing() takes fixed ones for the link preview.

The arcs run from one underpass to the next, so all three colours meet at
every crossing. That is a 3-colouring in the sense of Fox, and moving the
string never destroys one. A plain loop takes a single colour, so the knot
cannot be untied into it.
"""

from math import acos, ceil, cos, exp, hypot, isqrt, pi, sin, sqrt, tan
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "assets/trefoil.svg"

# The projection of the knot is (sin t + A sin 2t, cos t - A cos 2t), and its
# height is H sin 3t. TUBE is the radius of the tube and GAP the clearance left
# on both sides of an overpass, all in the units of the projection.
A, H, TUBE, GAP = 2.28, 1.0, 0.61, 0.12
UNIT = 600  # path coordinates per unit; whole numbers keep the file small
MARGIN = 14
LINE, EDGE = 11, 17  # stroke widths, in path coordinates

THIRD = 2 * pi / 3
OVER = pi - acos(1 / (2 * A))  # the parameter of the first overpass
UNDER = THIRD - OVER  # and that of the underpass before it


def centre(t):
    return sin(t) + A * sin(2 * t), cos(t) - A * cos(2 * t)


def surface(t, angle):
    """The point of the tube at an angle from its ridge, seen from above.
    The visible half lies between -pi/2 and pi/2."""
    x, y = centre(t)
    dx, dy = cos(t) + 2 * A * cos(2 * t), -sin(t) + 2 * A * sin(2 * t)
    dz = -3 * H * cos(3 * t)
    flat = hypot(dx, dy)
    slope = dz / sqrt(dx * dx + dy * dy + dz * dz)
    across, along = TUBE * sin(angle), -TUBE * cos(angle) * slope
    return (x + (along * dx - across * dy) / flat,
            y + (along * dy + across * dx) / flat)


def distance(p, chain):
    """From a point to a chain of segments."""
    best = 1e9
    for (x1, y1), (x2, y2) in zip(chain, chain[1:]):
        vx, vy = x2 - x1, y2 - y1
        s = ((p[0] - x1) * vx + (p[1] - y1) * vy) / (vx * vx + vy * vy)
        s = max(0, min(1, s))
        best = min(best, hypot(p[0] - x1 - s * vx, p[1] - y1 - s * vy))
    return best


class Arc:
    """The part of the tube between two underpasses."""

    def __init__(self, number):
        self.begin = UNDER + number * THIRD
        self.end = self.begin + THIRD
        self.bridges = [self.bridge(self.begin), self.bridge(self.end)]

    @staticmethod
    def bridge(under):
        """The centre line of the overpass above the underpass at a parameter."""
        x, y = centre(under)
        over = min((OVER + k * THIRD for k in range(3)),
                   key=lambda t: hypot(centre(t)[0] - x, centre(t)[1] - y))
        return [centre(over + 0.62 * (i / 40 - 1)) for i in range(81)]

    def visible(self, p, t):
        for end, bridge in zip((self.begin, self.end), self.bridges):
            if abs(t - end) < 0.8 and distance(p, bridge) < TUBE + GAP:
                return False
        return True

    def pieces(self, curve, at=None, low=None, high=None, steps=220):
        """The intervals on which a curve is visible. The curve is a function
        of t, or of the angle when it goes across the tube at one t."""
        low = self.begin if low is None else low
        high = self.end if high is None else high
        shown = lambda u: self.visible(curve(u), u if at is None else at)  # noqa: E731
        stops = [low + (high - low) * i / steps for i in range(steps + 1)]
        seen = [shown(u) for u in stops]
        start = low if seen[0] else None
        for (u, v), (before, after) in zip(zip(stops, stops[1:]), zip(seen, seen[1:])):
            if before == after:
                continue
            for _ in range(16):
                middle = (u + v) / 2
                u, v = (middle, v) if shown(middle) == before else (u, middle)
            if after:
                start = u
            else:
                yield start, u
                start = None
        if start is not None:
            yield start, high

    def stations(self, spacing):
        """Parameters equally spaced along the arc."""
        n = 1500
        ts = [self.begin + THIRD * i / n for i in range(n + 1)]
        lengths = [0.0]
        for t1, t2 in zip(ts, ts[1:]):
            (x1, y1), (x2, y2) = centre(t1), centre(t2)
            lengths.append(lengths[-1] + hypot(x2 - x1, y2 - y1))
        count, j, found = round(lengths[-1] / spacing), 0, []
        for i in range(count + 1):
            goal = lengths[-1] * i / count
            while j < n - 1 and lengths[j + 1] < goal:
                j += 1
            part = (goal - lengths[j]) / (lengths[j + 1] - lengths[j])
            found.append(ts[j] + (ts[j + 1] - ts[j]) * part)
        return found


class Pen:
    """Path data in whole numbers, relative to the previous point."""

    def __init__(self):
        self.data, self.at = [], (0, 0)

    def add(self, command, *points):
        rounded = [(round(x * UNIT), round(y * UNIT)) for x, y in points]
        numbers = [n - m for p in rounded for n, m in zip(p, self.at)]
        text = "".join(f"{n}" if n < 0 else f" {n}" for n in numbers).strip()
        self.data.append(command + text)
        self.at = rounded[-1]

    def curve(self, f, low, high, step, closed=False):
        """A curve as cubic Béziers with the tangents of the curve itself."""
        count = max(1, ceil((high - low) / step))
        h = (high - low) / count
        handle = 4 / 3 * tan(h / 4)  # exact for ellipses, h/3 in the limit
        slope = lambda u: [(q - p) / 2e-4 for p, q in zip(f(u - 1e-4), f(u + 1e-4))]  # noqa: E731
        p, dp = f(low), slope(low)
        self.add("m", p)
        for i in range(1, count + 1):
            q, dq = f(low + i * h), slope(low + i * h)
            self.add("c", (p[0] + dp[0] * handle, p[1] + dp[1] * handle),
                     (q[0] - dq[0] * handle, q[1] - dq[1] * handle), q)
            p, dp = q, dq
        if closed:
            self.data.append("z")

    def polygon(self, points):
        self.add("m", points[0])
        for p in points[1:]:
            self.add("l", p)
        self.data.append("z")
        self.at = tuple(round(c * UNIT) for c in points[0])

    def __str__(self):
        return "".join(self.data)


def stroke(path, width):
    return f'<path d="{path}" stroke-width="{width}"/>'


def outline(arc):
    path = Pen()
    for side in (-pi / 2, pi / 2):
        edge = lambda t, side=side: surface(t, side)  # noqa: E731
        for piece in arc.pieces(edge):
            path.curve(edge, *piece, step=0.3)
    return stroke(path, EDGE)


def mesh(arc, lines=9, spacing=0.106):
    path = Pen()
    for i in range(1, lines):
        along = lambda t, angle=pi * (i / lines - 0.5): surface(t, angle)  # noqa: E731
        for piece in arc.pieces(along):
            path.curve(along, *piece, step=0.3)
    for t in arc.stations(spacing):
        across = lambda angle, t=t: surface(t, angle)  # noqa: E731
        for low, high in arc.pieces(across, at=t, low=-pi / 2, high=pi / 2, steps=50):
            if high - low > 0.05:
                path.curve(across, low, high, step=pi / 2)
    return stroke(path, LINE)


def cells(arc, rows=19, spacing=0.0655, warm_up=6, gap=0.09):
    """Successive generations of rule 110, one row for each."""
    stops = arc.stations(spacing)
    n = len(stops) - 1
    # A start that looks random and never changes: the binary digits of the
    # square root of 2.
    digits = isqrt(2 * 4 ** n)
    row = [digits >> i & 1 for i in range(n)]
    after = lambda r: [110 >> (4 * r[i - 1] + 2 * r[i] + r[(i + 1) % n]) & 1  # noqa: E731
                       for i in range(n)]
    for _ in range(warm_up):
        row = after(row)
    path = Pen()
    for j in range(rows):
        low, high = (pi * ((j + part) / rows - 0.5) for part in (gap, 1 - gap))
        shown = [row[i] and all(arc.visible(surface(stops[i + side], (low + high) / 2), stops[i])
                                for side in (0, 1)) for i in range(n)] + [0]
        i = 0
        while i < n:
            if not shown[i]:
                i += 1
                continue
            end = shown.index(0, i)
            run = stops[i:end:2] + [stops[end]]
            path.polygon([surface(t, low) for t in run]
                         + [surface(t, high) for t in reversed(run)])
            i = end
        row = after(row)
    return f'<path d="{path}" fill="currentColor" stroke="none"/>'


def grain(arc, lines=14):
    """Lines along the arc that drift slowly and part around two eyes."""
    path = Pen()
    eyes = [(arc.begin + 0.60, 0.12), (arc.begin + 1.64, -0.30)]
    for i in range(1, lines + 1):
        base = pi * (i / (lines + 1) - 0.5)

        def fibre(t, i=i, base=base):
            u = t - arc.begin
            angle = base + 0.05 * sin(3.1 * u + 0.5 * i) + 0.04 * sin(7.3 * u + 0.23 * i + 1)
            for eye, height in eyes:
                off = angle - height
                angle += (0.34 * off / (0.10 + abs(off))
                          * exp(-((t - eye) / 0.105) ** 2 - (off / 0.75) ** 2))
            return surface(t, max(-1.54, min(1.54, angle)))

        for piece in arc.pieces(fibre):
            path.curve(fibre, *piece, step=0.105)
    for eye, height in eyes:
        for size in (0.33, 0.7):
            ring = lambda a, e=eye, h=height, s=size: surface(  # noqa: E731
                e + 0.085 * s * cos(a), h + 0.23 * s * sin(a))
            path.curve(ring, 0, 2 * pi, step=pi / 3, closed=True)
    return stroke(path, LINE)


def string():
    """The centre line, unpainted. symbols.js reads it to keep off the knot."""
    path = Pen()
    path.curve(centre, 0, 2 * pi, step=0.21, closed=True)
    return f'<path d="{path}" stroke="none" data-tube="{round(2 * TUBE * UNIT)}"/>'


def drawing(colours=None):
    """The SVG; colours maps an arc's name to a fixed colour."""
    arcs = {"maths": 0, "computing": 1, "art": 2}
    material = {"maths": mesh, "computing": cells, "art": grain}
    groups = []
    for name, number in arcs.items():
        arc = Arc(number)
        paint = f'color="{colours[name]}"' if colours else f'class="{name}"'
        groups.append(f'<g {paint} stroke="currentColor">{material[name](arc)}{outline(arc)}</g>')
    # The extremes of the outline give the frame.
    edge = [centre(2 * pi * i / 3000) for i in range(3000)]
    reach = [(TUBE + EDGE / UNIT / 2) * UNIT + MARGIN] * 2
    left, top = (min(p[k] for p in edge) * UNIT - reach[k] for k in (0, 1))
    right, bottom = (max(p[k] for p in edge) * UNIT + reach[k] for k in (0, 1))
    box = [round(v) for v in (left, top, right - left, bottom - top)]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, box))}" '
            f'width="{box[2] // 10}" height="{box[3] // 10}" fill="none" stroke-linecap="round" '
            f'stroke-linejoin="round">{"" if colours else string()}{"".join(groups)}</svg>\n')


if __name__ == "__main__":
    OUTPUT.write_text(drawing(), encoding="utf-8")
    print(f"wrote assets/{OUTPUT.name}")
