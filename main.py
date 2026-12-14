"""Print one funny line about daily life with AI assistants."""

import os

# Version 4: haiku fixes the sink.
LINE = (
    "I said 'make it shorter' three times; the assistant sent my "
    "landlord a haiku, and he fixed the sink out of respect."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
