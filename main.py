"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to entry.txt (max 180 characters).
Python standard library only.
"""

import os

ENTRY = (
    "My Wi-Fi has full bars and the courage of a dial tone \u2014 "
    "it drops the second I join a call, then reconnects just to watch me fail."
)


def main() -> None:
    # Guard: gate requires UTF-8 text of 1 to 180 characters, not only
    # whitespace, on a single line.
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
