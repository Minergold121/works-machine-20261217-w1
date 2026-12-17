"""A confession in place of documentation.

The README was honest, just incomplete: the program runs where
its secret setup lives, and nowhere else. This entry writes
that admission as a single line for the judge to read.
"""

from pathlib import Path

CONFESSION_PARTS = (
    "It works on my machine because my machine holds the only copy "
    "of the setup: 47 undocumented env vars, hand-edited "
    "node_modules, and a database named final_v2_REAL that I "
    "swore was temporary."
)

CHARACTER_LIMIT = 280
OUTPUT_PATH = Path("/output/entry.txt")


def assemble_confession() -> str:
    """Join the confession into exactly one breath."""
    confession = "".join(CONFESSION_PARTS)
    if confession != confession.strip():
        raise ValueError("the excuse must not hide behind padding")
    if "\n" in confession:
        raise ValueError("one line means one line")
    return confession


def measure_confession(confession: str) -> int:
    """Count characters and refuse anything past the gate."""
    length = len(confession)
    if not 1 <= length <= CHARACTER_LIMIT:
        raise ValueError(f"excuse is {length} characters")
    return length


def audit_the_shadow_setup(confession: str) -> None:
    """Check the three culprits are named before shipping."""
    for culprit in ("env vars", "node_modules", "final_v2_REAL"):
        if culprit not in confession:
            raise ValueError(f"the excuse forgot {culprit}")


def publish_confession() -> None:
    """Write the excuse where the scorer expects to find it."""
    confession = assemble_confession()
    measure_confession(confession)
    audit_the_shadow_setup(confession)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(confession, encoding="utf-8")


if __name__ == "__main__":
    publish_confession()
