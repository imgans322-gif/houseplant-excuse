#!/usr/bin/env python3
"""Write one sentence: a houseplant's funniest excuse for dying
while its owner was on holiday."""

import os

SENTENCE = (
    "I did not die of thirst; I formally retired after you left me a sticky "
    "note saying 'back soon' and a cactus who spent two weeks bragging about "
    "his water savings."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(f"Wrote {len(SENTENCE)} chars to {out_path}")


if __name__ == "__main__":
    main()
