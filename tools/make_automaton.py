#!/usr/bin/env python3
"""Draw rule 110 for the computer science panel of the home page.

    python3 tools/make_automaton.py

A cell's next state depends on itself and its two neighbours. From a random
start the rule settles, after some hundreds of generations, into a regular
background crossed by moving structures, the gliders. Matthew Cook proved
that their collisions can carry out any computation.

Writes assets/automaton.png, one pixel to a cell and one row to a generation,
for style.css to enlarge without smoothing. The gliders are bright, the live
cells of the background faint and everything else transparent.
"""
import random
import struct
import zlib
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "assets/automaton.png"

# A ring of CELLS cells grown from SEED. The window opens at generation START
# and cell LEFT, where several kinds of glider meet.
CELLS, SEED, START, LEFT = 1100, 109, 900, 708
WIDTH, HEIGHT = 300, 128

# One row of the background, which repeats every 14 cells. A stretch of
# PROBE cells found in it belongs to the background.
BACKGROUND, PROBE = "11111000100110", 11

# Transparent, faint, bright: red, green, blue and opacity.
COLOURS = ((0, 0, 0, 0), (143, 172, 255, 36), (176, 198, 255, 255))


def generations():
    """Rows of the window's generations around the whole ring, as strings."""
    full = (1 << CELLS) - 1
    row = random.Random(SEED).getrandbits(CELLS)
    for generation in range(START + HEIGHT):
        if generation >= START:
            yield bin(row)[2:].zfill(CELLS)
        left = (row >> 1 | (row & 1) << CELLS - 1) & full
        right = (row << 1 | row >> CELLS - 1) & full
        row = (row | right) & ~(left & row & right) & full


def shades(row):
    """0, 1 or 2 for each cell of the window: an index into COLOURS."""
    known = {(BACKGROUND * 2)[i:i + PROBE] for i in range(len(BACKGROUND))}
    ring = row + row[:PROBE]
    quiet = [False] * CELLS
    for i in range(CELLS):
        if ring[i:i + PROBE] in known:
            for j in range(PROBE):
                quiet[(i + j) % CELLS] = True
    cells = [(LEFT + i) % CELLS for i in range(WIDTH)]
    return [int(row[c]) * (1 if quiet[c] else 2) for c in cells]


def png(rows):
    """A palette image with two bits to a pixel."""
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data)))

    lines = b"".join(
        b"\0" + bytes(sum(s << 6 - 2 * k for k, s in enumerate(row[i:i + 4]))
                      for i in range(0, WIDTH, 4))
        for row in rows)
    return b"".join((
        b"\x89PNG\r\n\x1a\n",
        chunk(b"IHDR", struct.pack(">IIBBBBB", WIDTH, HEIGHT, 2, 3, 0, 0, 0)),
        chunk(b"PLTE", bytes(v for c in COLOURS for v in c[:3])),
        chunk(b"tRNS", bytes(c[3] for c in COLOURS)),
        chunk(b"IDAT", zlib.compress(lines, 9)),
        chunk(b"IEND", b""),
    ))


if __name__ == "__main__":
    OUTPUT.write_bytes(png([shades(row) for row in generations()]))
    print(f"wrote assets/{OUTPUT.name}")
