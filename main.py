"""No names. No crema.

The coffee machine's one-line excuse for being slow on Monday:
the beans saw something at 3 a.m. Sunday and entered witness
protection, so they drip one at a time and give no names.
"""

import os
from pathlib import Path

EXCUSE = (
    "My beans saw you at 3 a.m. Sunday and entered witness "
    "protection. Monday they drip one at a time. No names. No crema."
)


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def witness_protection() -> list[str]:
    # One bean at a time, no names given: the drip order the
    # machine insists on every Monday morning.
    return ["one drip", "no names", "no crema"]


def main() -> None:
    assert witness_protection() == ["one drip", "no names", "no crema"]
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    destination().write_bytes((EXCUSE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
