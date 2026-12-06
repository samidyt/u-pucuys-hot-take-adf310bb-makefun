"""Hot Take entry: one unhedged line on AI coding agents.

The program builds its line from a docket of three habits this repo
observed in real agent work (see takes.json), then validates the line
against the competition gate and writes it to /output/entry.txt.
"""

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCKET = HERE / "takes.json"

MAX_CHARS = 199


def load_habits():
    with DOCKET.open(encoding="utf-8") as fh:
        docket = json.load(fh)
    habits = docket["habits"]
    if len(habits) != 3:
        raise ValueError("docket must hold exactly three habits")
    for habit in habits:
        if not habit["phrase"] or not habit["evidence"]:
            raise ValueError("every habit needs a phrase and evidence")
    return habits


def build_line(habits):
    phrases = [h["phrase"] for h in habits]
    return (
        "AI coding agents are junior developers who "
        + phrases[0]
        + ", "
        + phrases[1]
        + ", and "
        + phrases[2]
        + "."
    )


def validate(line):
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    chars = len(line)
    if chars < 1 or chars > MAX_CHARS:
        raise ValueError(f"line is {chars} chars, gate needs 1-{MAX_CHARS}")
    line.encode("utf-8")
    return chars


def main():
    habits = load_habits()
    line = build_line(habits)
    chars = validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(line, encoding="utf-8")
    tmp.replace(target)
    print(f"chars={chars} bytes={len(line.encode('utf-8'))}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
