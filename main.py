"""Name the final boss — make.fun entry.

One name (1-60 characters) for the final boss: the one opponent every
player already fears in real life, waiting at the end of the world with
a bill.
"""

import os

ENTRY = "The Landlord at the End of the World"
MAX_CHARS = 60


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
