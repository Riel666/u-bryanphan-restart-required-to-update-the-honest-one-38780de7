#!/usr/bin/env python3
"""Write one entry for "Restart Required to Update: The Honest One-Line Popup" to /output/entry.txt.

The entry is "Forty Tabs, One Icon": plain UTF-8 text under the 199-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Restart required to install updates. Yes, now — with 40 unsaved tabs, a half-written resignation letter, and your flight checkout at 'pay'. I need 47 minutes to change one icon."


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
