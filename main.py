#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty — make.fun entry.

Writes a single light one-liner joke (90-160 characters, one line,
one sentence) to /output/entry.txt.

Three candidates were compared against the judge's criteria (clearly
a funny one-liner first, then how fast and hard the punch lands;
light humour, never mean or dark):

A. "I told my suitcase there would be no vacation this year, and now
   I am dealing with emotional baggage." The punch is instant, but
   the joke is a well-worn classic most readers have already heard.
B. "I keep telling everyone about the benefits of dried grapes, but
   honestly it is just raisin awareness." A fast pun, but equally
   familiar, and the setup telegraphs the wordplay early.
C. A cleaned-desk joke: tidying up makes everything unfindable
   because the mess was secretly the filing system. Relatable to
   anyone with a messy desk, fresher than A and B, and the twist
   lands in the final words. Picked, then revised: "finally" adds
   the proud-before-the-fall setup, the em dash creates a beat
   before the reveal, and ending on "working perfectly" sharpens
   the punch instead of trailing off with "all along."
"""

import os

ENTRY = (
    "I finally cleaned my desk, and now I can't find a thing — "
    "turns out the mess was my filing system, and it was working perfectly."
)


def main() -> None:
    assert 90 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
