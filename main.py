"""Empty Mug, 3 PM: One Text, 160 Characters.

Brainstormed angles: a jealous water bottle, a hostage note for the
owner's productivity, rent charged for the coffee-ring stain, and a
desk plant passing judgement. The generic versions all complain
about being empty. The sharper, mug-specific image is physical: the
owner is so tired at 3 PM that they yawn straight into the hollow
mug, which turns the empty mug itself into the joke. One clean
beat, the refill plea in the middle, and the last words carry the
laugh, as the judge's brief asks.
"""

import os

# Review pass: "please" makes it begging rather than ordering, and
# the lowercase texting voice stays; 114 characters, well under cap.
TEXT = (
    "it's 3pm, i'm empty, and you just yawned straight into me. "
    "please refill me before i qualify as a wind instrument."
)


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160
    assert TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
