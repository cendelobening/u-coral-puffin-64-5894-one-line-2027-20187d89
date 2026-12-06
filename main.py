#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold 2027 prediction to /output/entry.txt.

Stdlib only. The entry is one sentence, at most 200 characters, making a
concrete, checkable call about Bitcoin in 2027.
"""

import os

ENTRY = (
    "In 2027 Bitcoin tops $250,000, gold files for irrelevance, "
    "and AI, the intern who replaced everyone, demands a raise."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> bytes:
    """Validate the entry against the sealed gate and return its UTF-8 bytes.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Entry rule: exactly one sentence, no line breaks.
    """
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} out of 1-200 range")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    return encoded


def main() -> None:
    encoded = validate(ENTRY)

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "wb") as f:
        f.write(encoded)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte equality and mode 0644.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == encoded, "read-back mismatch"
    assert (os.stat(OUTPUT_PATH).st_mode & 0o777) == 0o644, "mode is not 0644"
    print(ENTRY)


if __name__ == "__main__":
    main()
