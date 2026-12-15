"""Umbrella weather: the excuse for being late.

Leaving early was the plan. Going back for the umbrella was the
detour. Bright sunshine for the whole walk was the punchline the
sky delivered free of charge.
"""

import os

LIMIT = 140
LINE = (
    "Sorry I'm late — I left early to beat the rain, went back for my "
    "umbrella, and walked here in bright sunshine."
)


def check(line):
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if len(line) > LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, limit is {LIMIT}")
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    return line


def destination():
    # ENTRY_OUT exists so the line can be proof-read locally;
    # grading always reads the default path.
    return os.environ.get("ENTRY_OUT", "/output/entry.txt")


def main():
    text = check(LINE)
    path = destination()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
