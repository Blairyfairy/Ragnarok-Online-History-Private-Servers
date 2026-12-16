#!/usr/bin/env python3
"""
Tiny educational script inspector.

This does NOT implement the Ragnarok parser.
It only identifies likely commands, labels and variable-looking tokens so
someone studying an old script can quickly inventory it.
"""

import re
import sys
from pathlib import Path

COMMANDS = {
    "mes", "next", "close", "end", "menu", "getitem", "delitem",
    "warp", "monster", "announce", "set", "if", "else", "callfunc",
    "countitem", "rand"
}

def inspect(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    commands = set()
    labels = []
    variables = set()

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("#"):
            continue

        for cmd in re.findall(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", stripped):
            if cmd in COMMANDS:
                commands.add(cmd)

        m = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*:", stripped)
        if m:
            labels.append(m.group(1))

        for var in re.findall(r"(?<![A-Za-z0-9_])([.$#@][A-Za-z_][A-Za-z0-9_]*)", stripped):
            variables.add(var)

    print(f"File: {path}")
    print(f"Lines: {len(lines)}")
    print("Detected commands:", ", ".join(sorted(commands)) or "(none)")
    print("Labels:", ", ".join(labels) or "(none)")
    print("Variables:", ", ".join(sorted(variables)) or "(none)")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: inspect_script.py <script.txt>")
    inspect(sys.argv[1])
