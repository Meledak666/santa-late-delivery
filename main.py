"""Santa's Late Delivery Excuse — one-line entry for make.fun."""

import os

LINE = (
    "Sorry I'm late: at 11:58 Mrs. Alvarez's cat sat on the sleigh keys, "
    "and nine reindeer refused to be the one to move him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
