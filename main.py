#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to entry.txt in the output directory."""

import os

ENTRY = (
    "★★★★☆ The human leaves at 8, comes home smelling of other dogs, "
    "and still wants applause for opening a can. One star lost to the "
    "vacuum. I stay for the warm laundry pile."
)


def main() -> None:
    # Gate: one line, 1-199 characters. The entry is 170 characters.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
