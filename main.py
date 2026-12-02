"""Dinner-table argument line shipper for make.fun.

Picks the argument line out of entry.txt, checks the 180-char gate,
drops it into $MAKEFUN_OUTPUT_DIR and prints a receipt.
"""
import json
import os
from pathlib import Path

LIMIT = 180


def pick_line() -> str:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    for candidate in raw.replace("\r\n", "\n").split("\n"):
        trimmed = candidate.strip()
        if trimmed:
            return trimmed
    return ""


def ship() -> bool:
    line = pick_line()
    fits = 0 < len(line) <= LIMIT
    words = len(line.split())
    print(json.dumps({"chars": len(line), "words": words, "gate": LIMIT, "fits": fits}))
    if not fits:
        return False
    out_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_root.mkdir(parents=True, exist_ok=True)
    (out_root / "entry.txt").write_text(line, encoding="utf-8")
    return True


if __name__ == "__main__":
    raise SystemExit(0 if ship() else 1)
