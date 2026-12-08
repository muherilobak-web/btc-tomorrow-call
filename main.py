#!/usr/bin/env python3
# BTC Tomorrow call entry: writes one fixed, pre-written Bitcoin price call
# for 9 December 2026 to the harness output file. The call text is frozen
# inside this program; it fetches nothing, reads no clock, and uses no
# randomness, so every run produces byte-identical output.

import os

CALL = (
    "Bitcoin falls toward $45,500 on 9 December as the Federal Reserve's "
    "25-basis-point rate hike tightens financial conditions and unwinds "
    "the short-covering rebound. The call is dead if Bitcoin trades "
    "above $48,750."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
