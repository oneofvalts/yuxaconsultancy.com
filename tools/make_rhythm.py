#!/usr/bin/env python3
"""Draw the home page illustration and playback waveform from the published sample.

Run with Python 3 and ffmpeg when the recording changes. The regular site
build uses the finished SVGs and needs neither ffmpeg nor an audio decoder.
"""
import array
import subprocess
import sys
from math import cos, exp, sin, sqrt, tau
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
RINGS = 216
PALETTE = ("eea465", "f9ce96", "f38250", "8ed8c7", "32b1a2", "e2d19b")


def read_sample():
    raw = subprocess.check_output([
        "ffmpeg", "-loglevel", "error", "-i", ASSETS / "ritim-kasik/tik-ti-ki.mp3",
        "-ac", "1", "-ar", "12000", "-f", "s16le", "-",
    ])
    samples = array.array("h", raw)
    if sys.byteorder != "little":
        samples.byteswap()
    return samples


def levels(samples, count):
    rms = []
    for i in range(count):
        window = samples[i * len(samples) // count : (i + 1) * len(samples) // count]
        rms.append(sqrt(sum(x * x for x in window) / len(window)))
    peak = max(rms)
    return [x / peak for x in rms]


def colour(phase):
    position = phase * len(PALETTE) + 1.1
    index = int(position)
    a, b = (bytes.fromhex(PALETTE[i % len(PALETTE)]) for i in (index, index + 1))
    return bytes(round(x + (y - x) * (position - index)) for x, y in zip(a, b)).hex()


def drawing(samples):
    # Follow a figure eight, turning the cross-section by half a turn.
    # Smooth the envelope across neighbouring rings, including the join.
    energy = levels(samples, RINGS)
    weights = {k: exp(-0.5 * (k / 1.7) ** 2) for k in range(-6, 7)}
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-248 -224 488 434" '
        'fill="none" stroke-width=".82" aria-hidden="true">'
    ]
    for i in range(RINGS):
        amplitude = sum(w * energy[(i + k) % RINGS] for k, w in weights.items()) / sum(weights.values())
        phase = i / RINGS
        t = phase * tau
        x, y = 123 * cos(t), 66 * sin(2 * t)
        # Keep the ellipses in playback order so the player can trace them.
        lines.append(
            f'<ellipse transform="rotate(-18) translate({x:.1f} {y:.1f}) rotate({55 + 180 * phase:.1f})" '
            f'rx="{43 + 34 * amplitude:.1f}" ry="{110 + 85 * amplitude:.1f}" '
            f'stroke="#{colour(phase)}" stroke-opacity="{0.69 + 0.29 * sin(t):.2f}"/>'
        )
    return "\n".join([*lines, "</svg>", ""])


def waveform(samples):
    bars = []
    for i, level in enumerate(levels(samples, 72)):
        height = 1 + round(14 * sqrt(level))
        bars.append(f"M{i * 4 + 2} {16 - height}v{2 * height}")
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 288 32" preserveAspectRatio="none">'
        f'<path stroke="black" stroke-width="2" stroke-linecap="round" d="{"".join(bars)}"/></svg>\n'
    )


if __name__ == "__main__":
    sample = read_sample()
    (ASSETS / "rhythm.svg").write_text(drawing(sample), encoding="utf-8")
    (ASSETS / "waveform.svg").write_text(waveform(sample), encoding="utf-8")
