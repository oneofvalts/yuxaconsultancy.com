#!/usr/bin/env python3
"""Render the touch icon and favicon.ico from the hand-drawn SVG.

Run python3 tools/make_favicon.py with rsvg-convert and ImageMagick installed.
"""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def render(size, output, *options):
    subprocess.run(
        ["rsvg-convert", "-w", str(size), "-h", str(size), *options,
         ASSETS / "favicon.svg", "-o", output],
        check=True,
    )


def main():
    # Leave extra room around the serifs for a home screen's rounded mask.
    render(160, ASSETS / "apple-touch-icon.png",
           "--page-width=180", "--page-height=180", "--top=10", "--left=10",
           "--background-color=#143f7d")
    with TemporaryDirectory() as tmp:
        frames = []
        for size in (16, 32, 48):
            frame = Path(tmp) / f"{size}.png"
            render(size, frame)
            frames.append(frame)
        subprocess.run(["magick", *frames, ROOT / "favicon.ico"], check=True)


if __name__ == "__main__":
    main()
