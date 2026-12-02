#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

The whole pitch is one line: the vampire himself is the testimonial.
He used to burst into flames at brunch; one coat of sunscreen later
he tans instead — SPF 100, zero sparkle, and it works at noon, so
brunch is back on the menu. The program writes that line, exactly as
written below, to entry.txt in the output directory and nothing else.

Output directory: MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

LINE = (
    "Count Dracula, verified buyer: I used to burst into flames at brunch. "
    "One coat and I tan \u2014 SPF 100, zero sparkle, works at noon. "
    "Brunch is back on the menu."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the file as another user: make it world-readable.
    # Never chmod the output directory itself — only this file.
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
