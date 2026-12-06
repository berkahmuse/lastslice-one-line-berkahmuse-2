"""Last Slice, One Line: write the slice's single line to entry.txt."""

import os

LINE = (
    "Everyone said 'no, you take it' so politely, then closed the lid; "
    "by fridge light, I'm not leftovers, I'm the family heirloom."
)


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry("/output/entry.txt")
    write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"))


if __name__ == "__main__":
    main()
