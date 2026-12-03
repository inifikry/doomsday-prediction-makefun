#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Stdlib only, no external dependencies.
"""

import os
import sys

# The prediction: New Year's Eve, when the Times Square ball drops.
# The date IS the joke: the ball drop is the night's whole ritual,
# so when the ball keeps dropping, the planet goes with it.
LINE = (
    "December 31, 2029: the Times Square ball drops, keeps dropping, "
    "and drags the whole planet down with it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
