#!/usr/bin/env python3
"""Write one sentence on agents vs humans shipping apps to entry.txt.

The sentence takes a side (agents, by the end of 2027) and gives one
concrete reason: overnight iteration beats human debate. It is a fixed
literal in this file: no file reads, no network, no randomness.
"""

import os
import sys

SENTENCE = (
    "By the end of 2027 agents will ship better everyday apps than humans, "
    "because they test a hundred variants overnight while humans still "
    "debate the first."
)


def main() -> int:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for path in (
        os.path.join(out, "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ):
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
