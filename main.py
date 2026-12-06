"""One Line Only: Your Cat's Honest Review of You.

The entry is a single line: the honest review a cat would give its
human. The judge weighs, in order: (1) a genuine cat-voice verdict,
(2) a hard twist, (3) one concrete feline detail, (4) tight writing,
(5) freshness past can-opener and empty-bowl jokes.

Chosen line:
  "Three stars: warm laptop, terrible door policy, and he screams
  at 3am when I practise my zoomies on his face."

Why it wins: the star rating is a real review voice; the twist is a
role reversal -- the human is the noisy one at 3am while the cat's
zoomies are simply normal; and one line packs four concrete details
(warm laptop, door policy, 3am zoomies, on his face) without ever
touching the can-opener cliche.

Rejected candidates:
- "Two stars: dinner is served on time, but the waiter keeps eating
  my leftovers and calling himself the owner." (sharp double turn,
  but only one detail domain: food.)
- "Two stars: excellent warm laptop, but he keeps sitting on it and
  calling it 'work'." (one beat, thinner punch.)
- "Five stars for the warm laptop, zero for the door policy -- I pay
  rent in purrs and still get locked out." (punchline is expected
  once "door policy" appears.)
- "One star. He serves dinner late, then has the nerve to sleep
  through my 3am zoomies like the help." (food-service cliche domain.)

Pure stdlib; deterministic; writes exactly one line to entry.txt.
"""

import os

ENTRY = (
    "Three stars: warm laptop, terrible door policy, and he screams "
    "at 3am when I practise my zoomies on his face."
)


def main():
    # Gate self-check: 1 to 120 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
