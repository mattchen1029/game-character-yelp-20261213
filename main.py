"""Your Game Character's One-Line Yelp Review entry.

Writes one Yelp-style review line, from a game character about the
player controlling them, to /output/entry.txt.
"""

import os

REVIEW = (
    "★☆☆☆☆ — his knight, reluctantly respawned: he hoards 99 potions "
    "'for later,' skips my death cutscene, then walks me off the same "
    "cliff. Later is now, sire, and it's straight down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
