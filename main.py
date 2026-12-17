"""The excuse, confessed plainly.

Every setup has a shadow setup: the variables nobody wrote down,
the dependencies edited by hand, the database whose name admits
it was never meant to survive. This program writes that confession
to /output/entry.txt as one line, inside 280 characters.
"""

import os

EXCUSE = 'It works on my machine because my machine holds the only copy of the setup: 47 undocumented env vars, hand-edited node_modules, and a database named final_v2_REAL that I swore was temporary.'


def confess_the_setup() -> None:
    assert EXCUSE == EXCUSE.strip()
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as note:
        note.write(EXCUSE)


if __name__ == "__main__":
    confess_the_setup()
