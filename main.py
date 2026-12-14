"""Print one funny line about daily life with AI assistants."""

import os

# Version 5: sister forgives the assistant.
LINE = (
    "I let it draft my apology; my sister forgave the assistant "
    "and asked if I was available to learn from it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
