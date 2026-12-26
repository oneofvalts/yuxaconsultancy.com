#!/usr/bin/env python3
"""Generate 1200 x 630 Open Graph social preview images in assets/:

    python3 tools/make_og.py

Writes:
- assets/og.png         (Home, Maths and Computer science pages, with the knot of the home page)
- assets/og-art.jpg     (Sanat / Art pages, pairing the kuksas photo with a dark panel)
- assets/og-kasik.png   (Konya Spoon Studio pages, pairing the CAD blueprint with app icon)

Requires rsvg-convert and ImageMagick (`magick`). Uses installed Go and
Source Serif 4 fonts when rendering SVGs via librsvg.

The first two use the ef-elea-dark colours of style.css.
"""
import base64
import subprocess
import tempfile
from pathlib import Path

from make_trefoil import drawing as trefoil

PAPER, INK, MUTED = "#222524", "#eaf2ef", "#969faf"
FIELDS = {"maths": "#50cf89", "computing": "#78afff", "art": "#cfb27f"}

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def data_uri(data: bytes, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(data).decode("ascii")


def b64(path: Path, mime: str) -> str:
    return data_uri(path.read_bytes(), mime)


def render_svg(svg_text: str, out_path: Path, *, jpg: bool = False, colours: int = 0) -> None:
    """Render to PNG or JPEG. A line drawing needs few colours, which keeps the file
    small enough for messaging apps to show it."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        svg_file = tmp_dir / "og.svg"
        png_file = tmp_dir / "og.png"
        svg_file.write_text(svg_text, encoding="utf-8")
        subprocess.run(
            ["rsvg-convert", "-w", "1200", "-h", "630", str(svg_file), "-o", str(png_file)],
            check=True,
        )
        if jpg:
            subprocess.run(
                ["magick", str(png_file), "-strip", "-sampling-factor", "4:2:0",
                 "-quality", "86", str(out_path)],
                check=True,
            )
        else:
            palette = ["+dither", "-colors", str(colours)] if colours else []
            subprocess.run(
                ["magick", str(png_file), "-strip", *palette, str(out_path)],
                check=True,
            )
    print(f"wrote {out_path.relative_to(ROOT)}")


def og_main() -> str:
    knot_uri = data_uri(trefoil(FIELDS).encode("utf-8"), "image/svg+xml")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <rect width="1200" height="630" fill="{PAPER}"/>
  <image href="{knot_uri}" x="572" y="29" width="606" height="572"/>
  <g font-family="Go, sans-serif">
    <text x="64" y="128" fill="{FIELDS['maths']}" font-size="60" font-weight="500" letter-spacing="8">YUXA</text>
    <g fill="{INK}" font-family="'Source Serif 4', Georgia, serif" font-size="60" font-weight="600" letter-spacing="-2">
      <text x="62" y="252"><tspan fill="{FIELDS['maths']}">Matematik</tspan>,</text>
      <text x="62" y="318" fill="{FIELDS['computing']}">bilgisayar bilimleri</text>
      <text x="62" y="384">ve <tspan fill="{FIELDS['art']}">sanat</tspan></text>
    </g>
    <g fill="{MUTED}" font-size="22">
      <text x="64" y="448">Mathematics, computer science and art</text>
      <text x="64" y="482">Mathématiques, informatique et art</text>
    </g>
    <text x="64" y="566" fill="{INK}" font-size="24">yuxaconsultancy.com</text>
  </g>
</svg>
"""


def og_art() -> str:
    photo_uri = b64(ASSETS / "woodwork" / "three-kuksas-1000.jpg", "image/jpeg")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <clipPath id="left"><rect x="0" y="0" width="660" height="630"/></clipPath>
    <linearGradient id="fade" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{PAPER}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{PAPER}" stop-opacity="1"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="630" fill="{PAPER}"/>
  <g clip-path="url(#left)">
    <image href="{photo_uri}" x="-40" y="0" width="760" height="630" preserveAspectRatio="xMidYMid slice"/>
    <rect x="520" y="0" width="140" height="630" fill="url(#fade)"/>
  </g>
  <text x="708" y="128" fill="{FIELDS['maths']}" font-family="Go, sans-serif" font-size="60" font-weight="500" letter-spacing="8">YUXA</text>
  <text x="706" y="286" fill="{FIELDS['art']}" font-family="'Source Serif 4', Georgia, serif" font-size="92" font-weight="600" letter-spacing="-3">Sanat</text>
  <text x="708" y="340" fill="{MUTED}" font-family="Go, sans-serif" font-size="30">Art</text>
  <text x="708" y="482" fill="{INK}" font-family="Go, sans-serif" font-size="26" font-weight="500">Durmuş Uyu</text>
  <text x="708" y="566" fill="{INK}" font-family="Go, sans-serif" font-size="24">yuxaconsultancy.com/sanat</text>
</svg>
"""


def og_kasik() -> str:
    icon_uri = b64(ASSETS / "kasik-icon.svg", "image/svg+xml")
    cover_uri = b64(ASSETS / "kasik-cover.svg", "image/svg+xml")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <radialGradient id="kbg" cx="25%" cy="25%" r="85%">
      <stop offset="0%" stop-color="#26211b"/>
      <stop offset="55%" stop-color="#151918"/>
      <stop offset="100%" stop-color="#101413"/>
    </radialGradient>
    <clipPath id="kplate"><rect x="624" y="141" width="516" height="344" rx="20"/></clipPath>
  </defs>
  <rect width="1200" height="630" fill="url(#kbg)"/>
  <g clip-path="url(#kplate)">
    <image href="{cover_uri}" x="624" y="141" width="516" height="344" preserveAspectRatio="xMidYMid meet"/>
  </g>
  <rect x="624" y="141" width="516" height="344" rx="20" fill="none" stroke="#e6b45a" stroke-opacity=".38" stroke-width="2"/>
  <image href="{icon_uri}" x="76" y="102" width="84" height="84"/>
  <text x="180" y="142" fill="#e6b45a" font-family="Go, sans-serif" font-size="18" font-weight="700">Android CAD/CAM</text>
  <text x="180" y="176" fill="#98a6b3" font-family="Go, sans-serif" font-size="22">YUXA Consultancy</text>
  <text x="76" y="272" fill="#edf5f1" font-family="'Source Serif 4', Georgia, serif" font-size="48" font-weight="600">Konya Kaşığı</text>
  <text x="76" y="330" fill="#edf5f1" font-family="'Source Serif 4', Georgia, serif" font-size="48" font-weight="600">Atölyesi</text>
  <text x="76" y="388" fill="#f4ca7c" font-family="Go, sans-serif" font-size="26" font-weight="500">Konya Spoon Studio</text>
  <text x="76" y="446" fill="#98a6b3" font-family="Go, sans-serif" font-size="21">OpenGL ES 3.0 / A4 1:1 PDF / STL / DXF</text>
  <text x="76" y="478" fill="#50cf89" font-family="Go, sans-serif" font-size="21">%100 Çevrimdışı / 100% Offline</text>
  <text x="76" y="544" fill="#6fcfd2" font-family="Go, sans-serif" font-size="21" font-weight="700">yuxaconsultancy.com/konya-kasigi</text>
</svg>
"""


def main() -> None:
    render_svg(og_main(), ASSETS / "og.png", colours=128)
    render_svg(og_art(), ASSETS / "og-art.jpg", jpg=True)
    render_svg(og_kasik(), ASSETS / "og-kasik.png")


if __name__ == "__main__":
    main()
