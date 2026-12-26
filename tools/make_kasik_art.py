#!/usr/bin/env python3
"""Draw the website presentation visuals for Konya Spoon Studio
(Konya Kaşığı Atölyesi):

    python3 tools/make_kasik_art.py

Writes three SVGs in assets/:
- assets/kasik-icon.svg      (108 x 108) adapted from the Android launcher icon
- assets/kasik-cover.svg     (600 x 400) stylized schematic CAD drafting plate
                              (plan view + side profile with tangent guides)
- assets/spoon-blueprint.svg (600 x 600) monochrome line-art hero ornament

Purely schematic presentation artwork with no proprietary solver implementation.
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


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
    """600 x 400 luminous parametric CAD studio plate of a Konya wooden spoon."""
    W, H = 600, 400
    grid = []
    for x in range(30, W, 30):
        cls = "grid-major" if x % 120 == 0 else "grid-minor"
        grid.append(f'<line class="{cls}" x1="{x}" y1="0" x2="{x}" y2="{H}"/>')
    for y in range(25, H, 25):
        cls = "grid-major" if y % 100 == 0 else "grid-minor"
        grid.append(f'<line class="{cls}" x1="0" y1="{y}" x2="{W}" y2="{y}"/>')

    # Vertical alignment station markers linking Plan View (top) and Side View (bottom).
    stations = [
        (76, "a"), (248, "h"), (316, "d1"), (434, "f1"), (528, "e")
    ]
    station_lines = "".join(
        f'<line class="station" x1="{x}" y1="42" x2="{x}" y2="352"/>'
        f'<text class="label" x="{x}" y="34" text-anchor="middle">{lbl}</text>'
        for x, lbl in stations
    )

    # Plan view (top, centred at y = 132), stylized traditional Konya wooden spoon.
    plan_outer = (
        "M76,132 "
        "C102,108 174,102 232,116 "
        "L256,123 L316,123 "
        "C330,74 394,58 456,74 "
        "C494,84 516,108 528,132 "
        "C516,156 494,180 456,190 "
        "C394,206 330,190 316,141 "
        "L256,141 L232,148 "
        "C174,162 102,156 76,132 Z"
    )
    plan_inner = (
        "M334,132 "
        "C344,92 396,76 448,89 "
        "C482,98 502,115 512,132 "
        "C502,149 482,166 448,175 "
        "C396,188 344,172 334,132 Z"
    )
    # Tangent-triangle fullness guides on the upper plan contour.
    plan_guides = (
        '<polyline class="guide-cyan" points="76,132 162,92 232,116"/>'
        '<polyline class="guide-cyan" points="316,123 398,54 528,132"/>'
        '<line class="axis-dash" x1="56" y1="132" x2="548" y2="132"/>'
    )

    # Side elevation view (bottom, datum line at y = 266).
    side_outer = (
        "M76,258 "
        "C138,248 202,256 248,266 "
        "L316,266 "
        "L528,266 "
        "C512,298 468,328 416,326 "
        "C364,324 334,300 316,282 "
        "L248,278 "
        "C196,274 134,268 76,264 Z"
    )
    side_cavity = (
        "M332,266 "
        "C354,296 388,312 426,310 "
        "C466,308 496,288 512,266"
    )
    # Schematic twin-egg construction ellipses under the bowl.
    egg_guides = (
        '<ellipse class="egg-big" cx="426" cy="274" rx="102" ry="52" transform="rotate(-4 426 274)"/>'
        '<ellipse class="egg-small" cx="424" cy="267" rx="86" ry="43" transform="rotate(-4 424 267)"/>'
        '<line class="rim-datum" x1="306" y1="266" x2="546" y2="266"/>'
    )

    # Interactive-style CAD control handles.
    handles = [
        (76, 132, "h-emerald"),
        (162, 92, "h-cyan"),
        (232, 116, "h-gold"),
        (316, 123, "h-gold"),
        (398, 54, "h-cyan"),
        (528, 132, "h-emerald"),
        (76, 258, "h-emerald"),
        (248, 266, "h-gold"),
        (316, 266, "h-rose"),
        (416, 326, "h-cyan"),
        (528, 266, "h-emerald"),
    ]
    handle_svg = "".join(
        f'<circle class="{cls}-halo" cx="{x}" cy="{y}" r="8.5"/>'
        f'<circle class="{cls}" cx="{x}" cy="{y}" r="3.8"/>'
        for x, y, cls in handles
    )

    # Cross-section inset mini-diagram on bottom left.
    inset = (
        '<g transform="translate(58, 304)">'
        '<rect x="0" y="0" width="124" height="58" rx="6" fill="#141817" fill-opacity=".75" '
        'stroke="#6fcfd2" stroke-opacity=".28" stroke-width="1"/>'
        '<path d="M18,22 C28,46 96,46 106,22 C96,35 28,35 18,22 Z" '
        'fill="#e0a85a" fill-opacity=".28" stroke="#e0a85a" stroke-width="1.5"/>'
        '<line x1="12" y1="22" x2="112" y2="22" stroke="#50cf89" stroke-width="1" stroke-dasharray="3 3"/>'
        '<text class="micro" x="62" y="14" text-anchor="middle">D-D</text>'
        '<text class="micro-muted" x="62" y="51" text-anchor="middle">1:1 MM CAD/CAM</text>'
        '</g>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <radialGradient id="k-bg" cx="65%" cy="42%" r="72%">
      <stop offset="0%" stop-color="#2a241d"/>
      <stop offset="55%" stop-color="#1a1e1d"/>
      <stop offset="100%" stop-color="#131716"/>
    </radialGradient>
    <radialGradient id="k-glow-amber" cx="72%" cy="45%" r="42%">
      <stop offset="0%" stop-color="#e0a85a" stop-opacity=".18"/>
      <stop offset="100%" stop-color="#e0a85a" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="k-glow-cyan" cx="24%" cy="76%" r="40%">
      <stop offset="0%" stop-color="#6fcfd2" stop-opacity=".14"/>
      <stop offset="100%" stop-color="#6fcfd2" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="k-wood" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#cfa465" stop-opacity=".26"/>
      <stop offset="55%" stop-color="#e0a85a" stop-opacity=".34"/>
      <stop offset="100%" stop-color="#f2c47c" stop-opacity=".28"/>
    </linearGradient>
    <linearGradient id="k-cavity" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c4e1c" stop-opacity=".55"/>
      <stop offset="100%" stop-color="#c98d3e" stop-opacity=".22"/>
    </linearGradient>
  </defs>
  <style>
    .grid-minor{{stroke:#eaf2ef;stroke-width:.6;opacity:.045}}
    .grid-major{{stroke:#eaf2ef;stroke-width:.9;opacity:.09}}
    .station{{stroke:#8fa2b2;stroke-width:.9;stroke-dasharray:3 5;opacity:.34}}
    .axis-dash{{stroke:#eaf2ef;stroke-width:.9;stroke-dasharray:6 5;opacity:.25}}
    .guide-cyan{{fill:none;stroke:#6fcfd2;stroke-width:1.25;stroke-dasharray:4 4;opacity:.68}}
    .egg-big{{fill:none;stroke:#e0b02f;stroke-width:1.1;stroke-dasharray:4 4;opacity:.45}}
    .egg-small{{fill:none;stroke:#f59acf;stroke-width:1.1;stroke-dasharray:3 4;opacity:.45}}
    .rim-datum{{stroke:#50cf89;stroke-width:1.6;opacity:.85}}
    .spoon-fill{{fill:url(#k-wood);stroke:#f0c37a;stroke-width:2.1;stroke-linejoin:round}}
    .spoon-cavity{{fill:url(#k-cavity);stroke:#d89c4c;stroke-width:1.4;stroke-linejoin:round}}
    .side-cavity{{fill:none;stroke:#f59acf;stroke-width:1.5;stroke-dasharray:4 3;opacity:.85}}
    .spine{{fill:none;stroke:#f6dab0;stroke-width:1.1;opacity:.65}}
    .h-emerald{{fill:#50cf89;stroke:#141817;stroke-width:1.2}}
    .h-emerald-halo{{fill:#50cf89;fill-opacity:.18}}
    .h-cyan{{fill:#6fcfd2;stroke:#141817;stroke-width:1.2}}
    .h-cyan-halo{{fill:#6fcfd2;fill-opacity:.18}}
    .h-gold{{fill:#e0b02f;stroke:#141817;stroke-width:1.2}}
    .h-gold-halo{{fill:#e0b02f;fill-opacity:.18}}
    .h-rose{{fill:#f59acf;stroke:#141817;stroke-width:1.2}}
    .h-rose-halo{{fill:#f59acf;fill-opacity:.2}}
    .label{{fill:#9fb2be;font:500 11px ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.06em}}
    .micro{{fill:#6fcfd2;font:600 9.5px ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.1em}}
    .micro-muted{{fill:#9fb2be;font:400 8.5px ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.08em}}
  </style>
  <rect width="{W}" height="{H}" fill="url(#k-bg)"/>
  <rect width="{W}" height="{H}" fill="url(#k-glow-amber)"/>
  <rect width="{W}" height="{H}" fill="url(#k-glow-cyan)"/>
  {"".join(grid)}
  {station_lines}
  {plan_guides}
  <path class="spoon-fill" d="{plan_outer}"/>
  <path class="spoon-cavity" d="{plan_inner}"/>
  <line class="spine" x1="88" y1="132" x2="314" y2="132"/>
  {egg_guides}
  <path class="spoon-fill" d="{side_outer}"/>
  <path class="side-cavity" d="{side_cavity}"/>
  {handle_svg}
  {inset}
  <text class="micro" x="556" y="378" text-anchor="end">2D / 3D CAD</text>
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
