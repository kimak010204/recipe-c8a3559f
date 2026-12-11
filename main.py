#!/usr/bin/env python3
"""Write a one-line 3-ingredient recipe entry."""

import os

LINE = (
    "Caramelize 3 sliced onions low for 40 minutes, pile onto thick toast, "
    "blanket with Gruyere and broil 2 minutes: French onion soup as a "
    "bubbling tartine."
)


def main():
    # The gate accepts exactly one line of 1-160 characters.
    assert 1 <= len(LINE) <= 160, f"entry line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(output_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
