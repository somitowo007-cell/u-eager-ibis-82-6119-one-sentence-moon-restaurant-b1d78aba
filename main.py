"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes the one-sentence entry (at most 240 characters) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader.
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

# One sentence, as the reservation (and the bounty) requires.
LINE = (
    "Five stars for the view, one for the soup: the Sea of Tranquility "
    "Bistro serves freeze-dried regret at lunar prices, but the Earthrise "
    "from table nine almost made the 384,400 km commute worth it."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
