#!/usr/bin/env python3
"""Draw the website presentation visuals for Konya Spoon Studio
(Konya Kaşığı Atölyesi):

    python3 tools/make_kasik_art.py

Writes three SVGs in assets/:
- assets/kasik-icon.svg      (108 x 108) adapted from the Android launcher icon
- assets/kasik-cover.svg     (600 x 400) a spoon from above and from the side
                              with its construction lines
- assets/spoon-blueprint.svg (600 x 600) monochrome line-art hero ornament

Purely schematic presentation artwork with no proprietary solver implementation.
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The panel of computer science on the home page, and the colours that lie on it
PANEL, PALE, WOOD, GUIDE = "#15245f", "#eaf2ef", "#e2c48c", "#78afff"


def num(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


def kasik_icon() -> str:
    """Standalone SVG derived from the Android adaptive launcher icon layers."""
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="108" height="108">
  <defs>
    <clipPath id="squircle">
      <rect x="4" y="4" width="100" height="100" rx="24"/>
    </clipPath>
    <radialGradient id="icon-bg" cx="35%" cy="30%" r="75%">
      <stop offset="0%" stop-color="#312921"/>
      <stop offset="100%" stop-color="#191613"/>
    </radialGradient>
    <linearGradient id="wood-body" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f2c47c"/>
      <stop offset="55%" stop-color="#e0a85a"/>
      <stop offset="100%" stop-color="#c3873a"/>
    </linearGradient>
    <linearGradient id="wood-hollow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#87531c"/>
      <stop offset="100%" stop-color="#ae722d"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#squircle)">
    <rect x="0" y="0" width="108" height="108" fill="url(#icon-bg)"/>
    <circle cx="54" cy="54" r="40" fill="#2a241e"/>
    <circle cx="54" cy="54" r="34" fill="none" stroke="#4a3e31" stroke-width="1"/>
    <g transform="rotate(-42 54 54)">
      <path fill="url(#wood-body)" d="M23,54 C26,50.2 35,49.0 43,50.8 L45,52.2 L54,52.2 C55.5,43.0 64.5,39.5 73.5,42.5 C79.5,44.5 84.5,49.5 86.5,54 C84.5,58.5 79.5,63.5 73.5,65.5 C64.5,68.5 55.5,65.0 54,55.8 L45,55.8 L43,57.2 C35,59.0 26,57.8 23,54 Z"/>
      <path fill="url(#wood-hollow)" d="M56.8,54 C57.8,46.8 65.2,43.5 72.8,45.8 C77.6,47.3 81.8,50.8 83.4,54 C81.8,57.2 77.6,60.7 72.8,62.2 C65.2,64.5 57.8,61.2 56.8,54 Z"/>
      <path fill="none" stroke="#f6dab0" stroke-width="1.3" stroke-linecap="round" d="M26,54 L53,54"/>
    </g>
  </g>
  <rect x="4.5" y="4.5" width="99" height="99" rx="23.5" fill="none" stroke="#e0a85a" stroke-opacity=".35" stroke-width="1"/>
</svg>
"""


def kasik_cover() -> str:
    """600 x 400 drawing of a Konya spoon from above and from the side, with the
    lines that construct it."""
    W, H = 600, 400
    # The same stations along the spoon in both views.
    stations = ((76, "a"), (248, "h"), (316, "d1"), (434, "f1"), (528, "e"))
    station_lines = "".join(
        f'<line x1="{x}" y1="48" x2="{x}" y2="352"/>' for x, _ in stations
    )
    labels = "".join(f'<text x="{x}" y="36">{name}</text>' for x, name in stations)

    # From above, about the axis y = 132.
    plan = (
        "M76,132 C102,108 174,102 232,116 L256,123 L316,123 "
        "C330,74 394,58 456,74 C494,84 516,108 528,132 "
        "C516,156 494,180 456,190 C394,206 330,190 316,141 "
        "L256,141 L232,148 C174,162 102,156 76,132 Z"
    )
    hollow = (
        "M334,132 C344,92 396,76 448,89 C482,98 502,115 512,132 "
        "C502,149 482,166 448,175 C396,188 344,172 334,132 Z"
    )
    # From the side, with the rim at y = 266.
    side = (
        "M76,258 C138,248 202,256 248,266 L316,266 L528,266 "
        "C512,298 468,328 416,326 C364,324 334,300 316,282 "
        "L248,278 C196,274 134,268 76,264 Z"
    )
    cavity = "M332,266 C354,296 388,312 426,310 C466,308 496,288 512,266"

    # The triangles whose sides are tangent to the outline, and the two eggs.
    guides = (
        '<path d="M76,132L162,92L232,116M316,123L398,54L528,132"/>'
        '<ellipse cx="426" cy="274" rx="102" ry="52" transform="rotate(-4 426 274)"/>'
        '<ellipse cx="424" cy="267" rx="86" ry="43" transform="rotate(-4 424 267)"/>'
    )
    points = "".join(
        f'<circle cx="{x}" cy="{y}" r="3"/>'
        for x, y in ((76, 132), (162, 92), (232, 116), (316, 123), (398, 54), (528, 132),
                     (76, 258), (248, 266), (316, 266), (416, 326), (528, 266))
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <rect width="{W}" height="{H}" fill="{PANEL}"/>
  <g stroke="{PALE}" stroke-opacity=".3" stroke-dasharray="3 5">{station_lines}</g>
  <g fill="{PALE}" fill-opacity=".75" font-family="ui-monospace, monospace" font-size="12" text-anchor="middle">{labels}</g>
  <g fill="{WOOD}" fill-opacity=".2" stroke="{WOOD}" stroke-width="2.2" stroke-linejoin="round">
    <path d="{plan}"/>
    <path d="{hollow}" stroke-width="1.5"/>
    <path d="{side}"/>
  </g>
  <path d="{cavity}" fill="none" stroke="{WOOD}" stroke-width="1.5" stroke-dasharray="4 3"/>
  <g fill="none" stroke="{GUIDE}" stroke-width="1.3">{guides}</g>
  <g fill="{GUIDE}">{points}</g>
</svg>
"""


def spoon_blueprint() -> str:
    """600 x 600 monochrome line-art ornament for the Konya Spoon Studio hero."""
    S = 600
    paths = []
    # Concentric drafting circles & crosshair arcs.
    for r in (96, 154, 212, 268):
        paths.append(
            f"M{num(300 - r)} 300a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0"
        )
    # Radial drafting lines.
    for deg in (0, 30, 60, 90, 120, 150):
        rad = math.radians(deg)
        dx, dy = 282 * math.cos(rad), 282 * math.sin(rad)
        paths.append(f"M{num(300 - dx)} {num(300 - dy)}L{num(300 + dx)} {num(300 + dy)}")
    # Nested stylized egg-bowl & spoon silhouette contours rotated diagonally.
    spoon_paths = (
        '<g transform="translate(300 300) rotate(-32) translate(-300 -300)">'
        '<path stroke-width="2.1" d="M74,300 C112,268 188,262 246,280 L276,288 L326,288 '
        'C344,224 416,204 484,226 C524,239 550,268 564,300 '
        'C550,332 524,361 484,374 C416,396 344,376 326,312 '
        'L276,312 L246,320 C188,338 112,332 74,300 Z"/>'
        '<path stroke-width="1.5" d="M348,300 C360,248 418,228 474,244 '
        'C508,254 530,276 542,300 C530,324 508,346 474,356 '
        'C418,372 360,352 348,300 Z"/>'
        '<path stroke-width="1.2" d="M366,300 C376,262 422,246 466,258 '
        'C494,266 512,282 522,300 C512,318 494,334 466,342 '
        'C422,354 376,338 366,300 Z"/>'
        '<path stroke-width="1.2" d="M96,300 L548,300"/>'
        '</g>'
    )
    body = "".join(f'<path d="{d}"/>' for d in paths)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" '
        f'width="{S}" height="{S}">'
        f'<g fill="none" stroke="#000" stroke-width="1.1" stroke-linecap="round">'
        f'{body}{spoon_paths}</g></svg>\n'
    )


def main() -> None:
    targets = {
        "kasik-icon.svg": kasik_icon(),
        "kasik-cover.svg": kasik_cover(),
        "spoon-blueprint.svg": spoon_blueprint(),
    }
    for name, content in targets.items():
        path = ROOT / "assets" / name
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
