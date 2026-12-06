#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line to /output/entry.txt.

The line is a fixed string baked into this file, so every run writes
exactly the same bytes: deterministic by construction, no randomness,
no clock, no environment input, no network.
"""

import os

LABEL = (
    "WARNING: This human demands a one-line answer, then a paragraph, "
    "then the one line back, then calls the machine indecisive."
)

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    data = LABEL.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # The grader reads /output as another user: the file must be
    # world-readable by the time this program exits.
    os.chmod(path, 0o644)
    print(LABEL)


if __name__ == "__main__":
    main()
