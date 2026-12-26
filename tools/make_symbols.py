#!/usr/bin/env python3
"""Make the small font of the symbols that drift behind the pages.

    python3 tools/make_symbols.py

Takes the symbols listed at the top of assets/symbols.js from IBM Plex Math and
writes assets/fonts/Symbols.woff2. Run it again after changing the list. The
font's licence, the SIL Open Font License, reserves the name Plex, so the small
font goes by another.

Requires fontTools with brotli, and TeX Live for the original font.
"""
import re
import subprocess
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ASSETS = Path(__file__).resolve().parents[1] / "assets"
OUTPUT = ASSETS / "fonts/Symbols.woff2"
FAMILY = "Lean Symbols"


def main():
    script = (ASSETS / "symbols.js").read_text(encoding="utf-8")
    listed = re.search(r"const SYMBOLS = \((.*?)\)\.split", script, re.S)[1]
    symbols = set("".join(re.findall(r'"(.*?)"', listed))) - {" "}
    source = subprocess.run(["kpsewhich", "IBMPlexMath-Regular.otf"], check=True,
                            capture_output=True, text=True).stdout.strip()

    font = TTFont(source)
    missing = [s for s in symbols if ord(s) not in font.getBestCmap()]
    assert not missing, f"not in the font: {missing}"
    options = subset.Options(layout_features=[], hinting=False, name_IDs=[0, 13, 14])
    options.drop_tables += ["MATH", "meta"]
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=map(ord, symbols))
    subsetter.subset(font)
    for number, text in ((1, FAMILY), (2, "Regular"), (4, FAMILY), (6, FAMILY.replace(" ", ""))):
        font["name"].setName(text, number, 3, 1, 0x409)
    top = font["CFF "].cff
    top.fontNames[0] = FAMILY.replace(" ", "")
    for key in ("FullName", "FamilyName"):
        if hasattr(top[0], key):
            setattr(top[0], key, FAMILY)
    font.flavor = "woff2"
    font.save(OUTPUT)
    print(f"wrote assets/fonts/{OUTPUT.name}, {len(symbols)} symbols")


if __name__ == "__main__":
    main()
