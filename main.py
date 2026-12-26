"""One funny line about a broken resolution.
The entry is a single confession, kept under 160 characters.
"""

import os

LINE = "My resolution was to stop snoozing my alarm. I broke it at 5:01 AM, then celebrated by snoozing again."


def main():
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
