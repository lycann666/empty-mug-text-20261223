#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM to /output/entry.txt."""

import os

ENTRY = (
    "3pm. You've lifted me four times hoping the coffee respawned. "
    "I'm still empty. Refill me before you try a fifth."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
