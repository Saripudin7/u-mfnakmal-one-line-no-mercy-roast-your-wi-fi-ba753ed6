"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to entry.txt (max 180 characters).
Python standard library only.
"""

import hashlib
import os

ENTRY = (
    "My Wi-Fi has full bars and the spine of a wet noodle \u2014 "
    "it dies the moment I join a call, then comes back just to watch "
    "the buffering wheel spin."
)


def main() -> None:
    # Guard: gate requires UTF-8 text of 1 to 180 characters, not only
    # whitespace, on a single line.
    text = ENTRY.strip()
    if text != ENTRY:
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back check: what landed on disk must be exactly the validated
    # line, byte for byte.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt content does not match the validated entry")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
