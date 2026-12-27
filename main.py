"""Smoke Detector Restaurant Review entry.

Writes one fixed review line to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

# One line, well under the 180-character cap: detector voice up front,
# a recognisable chair-and-tea-towel kitchen scene, star-rating punchline.
LINE = (
    "I'm a smoke detector, not a kitchen timer \u2014 yet he waited for my "
    "scream, stood on a chair fanning me with a tea towel, then served the "
    "charcoal chicken anyway. Zero stars."
)
assert 1 <= len(LINE) <= 180 and "\n" not in LINE


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # Read-only or unavailable /output: exit quietly with success.
        pass


if __name__ == "__main__":
    main()
