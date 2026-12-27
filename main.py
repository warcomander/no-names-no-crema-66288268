"""No names. No crema. Draft entry program."""

import os

EXCUSE = (
    "My beans saw you at 3 a.m. Sunday and entered witness "
    "protection. Monday they drip one at a time. No names. No crema."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
