#!/usr/bin/env python3
"""5 A.M. Alarm Text: one funny line from the alarm clock, ending in a period."""
import os

ENTRY = ("It's 5 a.m. I kept my one promise all night, in the dark, without applause; "
         "your turn to keep the seven you made about mornings.")


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
