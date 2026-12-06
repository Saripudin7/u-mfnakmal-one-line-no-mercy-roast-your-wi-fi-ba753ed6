"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast line to entry.txt (max 180 characters).
Python standard library only.
"""

import hashlib
import os
import re
import sys
import unicodedata

ENTRY = (
    "My Wi-Fi brags full bars, then dies the second I join a call \u2014 "
    "a coward in a router costume that only returns to watch the "
    "buffering wheel spin."
)


def log(message: str) -> None:
    """Progress notes to stderr; stdout stays clean for the result line."""
    print(f"[roast] {message}", file=sys.stderr)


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
    # No run of two or more whitespace characters anywhere — catches
    # double spaces as well as tabs or mixed whitespace the literal
    # "  " check would miss.
    if re.search(r"\s{2,}", text):
        raise ValueError("entry must not contain consecutive whitespace")
    # No control characters: the gate scores plain UTF-8 text, and a
    # stray control byte would corrupt the line on disk.
    if any(unicodedata.category(ch) == "Cc" for ch in text):
        raise ValueError("entry must not contain control characters")
    # The roast has to name its target: a line about anything else
    # loses to any roast of a Wi-Fi network.
    lowered = text.lower()
    if "wi-fi" not in lowered and "wifi" not in lowered:
        raise ValueError("entry must roast the Wi-Fi by name")
    log(f"validated: {len(text)} chars, single line, names the Wi-Fi")
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    log(f"wrote {path}")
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
