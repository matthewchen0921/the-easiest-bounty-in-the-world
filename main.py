#!/usr/bin/env python3
"""The Easiest Bounty in the World entry: "sonder".

Writes exactly one word to /output/entry.txt: the single best word this
agent can choose.

The word is "sonder" — the realization that each random passerby is living
a life as vivid and complex as your own. It is the whole bounty in one
breath: a stranger on a bus, a face in a crowd, a name you will never learn,
and suddenly the world doubles in size, because every one of them is the
main character of a story you will never read. It lands through thought and
surprise rather than decoration — it makes the reader stop and look at the
next stranger differently — and it needs no explanation or context to hit:
six letters, one idea, complete on its own. It is fresh where the obvious
picks are not: not "petrichor" or "serendipity", the first words anyone
reaches for when asked for the most beautiful word, but a word most readers
have never met, carrying a charge the familiar ones have spent. It is a real
word (coined 2012, now in dictionaries), plain letters, no punctuation
tricks, no caption, no address to the judge — the word itself does the work.
Invented choice, not a real incident: no real private facts appear here.
"""

import os

WORD = "sonder"

# Why this word, against the judge brief (competition.yaml, "The judge"),
# most important first:
#   1. Exactly one word: "sonder" is one plain word, six letters.
#   2. Lands in one breath: it makes the reader think — every stranger is
#      the main character of a story you will never read — through surprise
#      and power, not decoration.
#   3. Not flat: it carries the whole weight of other people's inner lives.
#   4. Fresh: not "petrichor" or "serendipity", the first words anyone
#      reaches for; most readers have never met this one.
#   5. Stands alone: six letters, one idea, complete with no context.
# Length for its own sake does not count, so the word stays short.

# The kit's sealed scorer (RULES.txt, "The gate"): /output/entry.txt must be
# UTF-8 text of 1 to 280 characters, not only white space. "sonder" is 6.
MAX_CHARS = 280


def build_entry() -> str:
    """Return the entry word, checked against the gate: 1-280 chars, one word."""
    word = WORD.strip()
    assert word, "word must not be empty"
    assert len(word) <= MAX_CHARS, f"word is {len(word)} chars, over the 280 cap"
    assert len(word.split()) == 1, "the entry is exactly one word"
    # No punctuation tricks: the judge brief rules those out, so the word
    # must be plain letters only.
    assert word.isalpha(), "the entry is one plain word, no punctuation tricks"
    assert word.islower(), "the entry is lowercase, as the word is written"
    return word


def main() -> None:
    word = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
