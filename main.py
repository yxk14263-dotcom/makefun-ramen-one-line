#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line ramen recipe entry for make.fun.

Writes the single-line recipe (199 characters, within the 200-character
gate) to /output/entry.txt as UTF-8 with no trailing newline, so the
file holds exactly one line. Standard library only, no network.
"""

import os
from pathlib import Path

# ENTRY is split across lines only for readability; the fragments
# concatenate (note trailing spaces) into one 199-character line.
# The frozen-butter finish is deliberate: melting it in last, off a
# rolling boil, emulsifies into the broth for silkiness without a
# greasy surface.
ENTRY = (
    "Simmer 400ml dashi+100ml soy milk+ginger 3min, whisk in "
    "miso/tahini/chili tare (1Tbsp/1/1tsp), add fresh noodles boiled "
    "90s, top 6-min egg, corn, scallion, nori; frozen butter last = "
    "silk, no grease."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
