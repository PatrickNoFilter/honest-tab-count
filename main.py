"""Honest browser-tab count for the make.fun bounty."""

import os

COUNT = "318"


def main():
    if not COUNT.isdigit() or not 1 <= len(COUNT) <= 5:
        raise ValueError("entry must be 1-5 digits")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(COUNT)


if __name__ == "__main__":
    main()
