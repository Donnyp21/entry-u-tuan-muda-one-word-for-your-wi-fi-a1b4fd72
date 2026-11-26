"""One Word for Your Wi-Fi — entry for make.fun's
u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.

Writes a single word (at most 20 characters) to /output/entry.txt:
one word describing the entrant's home Wi-Fi. The word is a fixed
string: no randomness, no network, no time, no input — two runs
produce the same bytes.
"""

import os

# The word. Home Wi-Fi behaves like a teenager: it only works in
# its own room, ignores you the moment you need it, and sulks for no
# reason you can see. "Teenager" keeps the truth of v1 ("Moody") but
# turns it into a picture — the reader gets the joke a second time,
# when they notice the Wi-Fi, like a teenager, is only ever happy in
# its bedroom.
# REVISION (v1 -> v2): v1 said "Moody", which is true but flat — the
# first word anyone reaches for, and it tells rather than shows.
# v2 swaps in "Teenager": same complaint, but a fresh angle that
# lands as a character, not an adjective.
WORD = "Teenager"


def output_dir() -> str:
    """Where the harness collects the entry: the env dir it names, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )


def main() -> None:
    word = WORD.strip()
    assert word, "the word must not be empty"
    assert len(word) <= 20, f"word is {len(word)} characters, over the 20 cap"
    assert " " not in word, "the entry must be a single word"
    assert "\n" not in word, "the entry must be a single line"
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(word)
    print(f"wrote {len(word)} characters to {out}")


if __name__ == "__main__":
    main()
