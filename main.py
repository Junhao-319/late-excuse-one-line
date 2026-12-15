"""Entry for make.fun bounty: The Funniest One-Line Excuse for Being Late.

Writes the entry text to /output/entry.txt (UTF-8, 1-140 characters).
ENTRY_OUT overrides the path for local testing only.
"""

import os

ENTRY = (
    "Sorry I'm late — I left early to beat the rain, went back for my "
    "umbrella, and walked here in bright sunshine."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
