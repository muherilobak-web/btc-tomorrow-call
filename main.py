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


def _validate_call(text):
    """Refuse to write a call that breaks the bounty gates: 1-400 chars,
    1-2 sentences, names 9 December, and carries one direction, one
    catalyst and one invalidation. A bad constant is a bug, not output."""
    if not 1 <= len(text) <= 400:
        raise ValueError(f"call must be 1-400 chars, got {len(text)}")
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call must be 1-2 sentences, got {len(sentences)}")
    if "9 December" not in text:
        raise ValueError("call must name the 9 December target date")
    if not any(word in text for word in ("falls", "rises")):
        raise ValueError("call must state one direction (falls/rises)")
    if "Federal Reserve" not in text:
        raise ValueError("call must name its catalyst")
    if "dead if" not in text:
        raise ValueError("call must state its invalidation")


def main():
    _validate_call(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
