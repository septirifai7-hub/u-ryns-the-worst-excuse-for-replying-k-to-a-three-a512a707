"""The Worst Excuse for Replying k: one line, one tiny funeral."""

TEXT = (
    "Sorry \u2014 I typed a three-paragraph reply, then my thumb held a tiny "
    "funeral and sent only the 'k' that survived."
)

import os


def main() -> None:
    place = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(place, exist_ok=True)
    filename = os.path.join(place, "entry.txt")
    with open(filename, "w", encoding="utf-8") as writer:
        writer.write(TEXT + "\n")


if __name__ == "__main__":
    main()
