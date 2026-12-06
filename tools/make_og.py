#!/usr/bin/env python3
"""Generate 1200 x 630 Open Graph social preview images in assets/:

    python3 tools/make_og.py

Writes:
- assets/og.png         (Home and Maths pages)
- assets/og-art.jpg     (Sanat / Art pages, pairing the kuksas photo with a luminous dark panel)
- assets/og-kasik.png   (Konya Spoon Studio pages, pairing the CAD blueprint with app icon)

Requires rsvg-convert and ImageMagick (`magick`). Uses installed Go and
Source Serif 4 fonts when rendering SVGs via librsvg.
"""
import base64
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def b64(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def render_svg(svg_text: str, out_path: Path, *, jpg: bool = False) -> None:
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
            subprocess.run(
                ["magick", str(png_file), "-strip", str(out_path)],
                check=True,
            )
    print(f"wrote {out_path.relative_to(ROOT)}")


def og_main() -> str:
    desargues_uri = b64(ASSETS / "desargues.svg", "image/svg+xml")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <radialGradient id="bg" cx="20%" cy="25%" r="85%">
      <stop offset="0%" stop-color="#1e2a25"/>
      <stop offset="55%" stop-color="#151918"/>
      <stop offset="100%" stop-color="#101413"/>
    </radialGradient>
    <radialGradient id="glow1" cx="15%" cy="80%" r="48%">
      <stop offset="0%" stop-color="#50cf89" stop-opacity=".20"/>
      <stop offset="100%" stop-color="#50cf89" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="85%" cy="20%" r="46%">
      <stop offset="0%" stop-color="#6fcfd2" stop-opacity=".18"/>
      <stop offset="100%" stop-color="#6fcfd2" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#50cf89"/>
      <stop offset="55%" stop-color="#6fcfd2"/>
      <stop offset="100%" stop-color="#cfaaff"/>
    </linearGradient>
    <clipPath id="plate"><rect x="630" y="145" width="510" height="340" rx="20"/></clipPath>
  </defs>
  <rect width="1200" height="630" fill="url(#bg)"/>
  <rect width="1200" height="630" fill="url(#glow1)"/>
  <rect width="1200" height="630" fill="url(#glow2)"/>
  <g clip-path="url(#plate)">
    <image href="{desargues_uri}" x="630" y="145" width="510" height="340" preserveAspectRatio="xMidYMid meet"/>
  </g>
  <rect x="630" y="145" width="510" height="340" rx="20" fill="none" stroke="#50cf89" stroke-opacity=".35" stroke-width="2"/>
  <rect x="78" y="108" width="96" height="6" rx="3" fill="url(#bar)"/>
  <text x="78" y="218" fill="#edf5f1" font-family="Go, sans-serif" font-size="84" font-weight="700" letter-spacing="12">YUXA</text>
  <text x="78" y="294" fill="#edf5f1" font-family="Source Serif 4, Georgia, serif" font-size="34" font-weight="600">Matematik, Lean 4,</text>
  <text x="78" y="340" fill="#edf5f1" font-family="Source Serif 4, Georgia, serif" font-size="34" font-weight="600">yapay zekâ ve sanat</text>
  <text x="78" y="408" fill="#98a6b3" font-family="Go, sans-serif" font-size="22">Mathematics, formalization, AI and art</text>
  <text x="78" y="442" fill="#98a6b3" font-family="Go, sans-serif" font-size="22">Mathématiques, formalisation, IA et art</text>
  <text x="78" y="534" fill="#50cf89" font-family="Go Mono, monospace" font-size="24" font-weight="700">yuxaconsultancy.com</text>
</svg>
"""


def og_art() -> str:
    photo_uri = b64(ASSETS / "woodwork" / "three-kuksas-1000.jpg", "image/jpeg")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <clipPath id="left"><rect x="0" y="0" width="660" height="630"/></clipPath>
    <linearGradient id="fade" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#141817" stop-opacity="0"/>
      <stop offset="100%" stop-color="#141817" stop-opacity="1"/>
    </linearGradient>
    <radialGradient id="amber-aura" cx="85%" cy="20%" r="55%">
      <stop offset="0%" stop-color="#e6b45a" stop-opacity=".20"/>
      <stop offset="100%" stop-color="#e6b45a" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="630" fill="#141817"/>
  <g clip-path="url(#left)">
    <image href="{photo_uri}" x="-40" y="0" width="760" height="630" preserveAspectRatio="xMidYMid slice"/>
    <rect x="520" y="0" width="140" height="630" fill="url(#fade)"/>
  </g>
  <rect x="660" y="0" width="540" height="630" fill="url(#amber-aura)"/>
  <rect x="708" y="108" width="84" height="6" rx="3" fill="#e6b45a"/>
  <text x="708" y="212" fill="#edf5f1" font-family="Go, sans-serif" font-size="76" font-weight="700" letter-spacing="10">YUXA</text>
  <text x="708" y="294" fill="#edf5f1" font-family="Source Serif 4, Georgia, serif" font-size="48" font-weight="600">Sanat</text>
  <text x="708" y="346" fill="#98a6b3" font-family="Go, sans-serif" font-size="25">Art / El Oyması Eserler</text>
  <text x="708" y="384" fill="#98a6b3" font-family="Go, sans-serif" font-size="25">Handcrafted Woodwork</text>
  <text x="708" y="464" fill="#edf5f1" font-family="Go, sans-serif" font-size="26" font-weight="500">Durmuş Uyu</text>
  <text x="708" y="538" fill="#e6b45a" font-family="Go Mono, monospace" font-size="23" font-weight="700">yuxaconsultancy.com/sanat</text>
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
  <text x="180" y="142" fill="#e6b45a" font-family="Go Mono, monospace" font-size="18" font-weight="700" letter-spacing="2">ANDROID CAD/CAM</text>
  <text x="180" y="176" fill="#98a6b3" font-family="Go, sans-serif" font-size="22">YUXA Consultancy</text>
  <text x="76" y="272" fill="#edf5f1" font-family="Source Serif 4, Georgia, serif" font-size="48" font-weight="600">Konya Kaşığı</text>
  <text x="76" y="330" fill="#edf5f1" font-family="Source Serif 4, Georgia, serif" font-size="48" font-weight="600">Atölyesi</text>
  <text x="76" y="388" fill="#f4ca7c" font-family="Go, sans-serif" font-size="26" font-weight="500">Konya Spoon Studio</text>
  <text x="76" y="446" fill="#98a6b3" font-family="Go, sans-serif" font-size="21">OpenGL ES 3.0 / A4 1:1 PDF / STL / DXF</text>
  <text x="76" y="478" fill="#50cf89" font-family="Go, sans-serif" font-size="21">%100 Çevrimdışı / 100% Offline</text>
  <text x="76" y="544" fill="#6fcfd2" font-family="Go Mono, monospace" font-size="21" font-weight="700">yuxaconsultancy.com/konya-kasigi</text>
</svg>
"""


def main() -> None:
    render_svg(og_main(), ASSETS / "og.png", jpg=False)
    render_svg(og_art(), ASSETS / "og-art.jpg", jpg=True)
    render_svg(og_kasik(), ASSETS / "og-kasik.png", jpg=False)


if __name__ == "__main__":
    main()
