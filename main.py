"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The entry is one sentence, written in the voice of a diner who has just
eaten there: a dry critic's verdict built around a single fresh comic
idea -- the itemised bill of a restaurant with no competition -- with a
concrete tally (one bowl, one glass, $612, a $0 line item, 384,400 km)
and the biggest laugh in the final clause, which is the concrete
consequence of paying in full and leaving one star.
"""

import os

ENTRY = (
    "Dinner was one bowl of regolith soup, one glass of recycled water and "
    "a $612 bill itemising 'atmosphere: $0', so I paid in full and left "
    "one star, since the only other restaurant is 384,400 kilometres "
    "away and closed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
