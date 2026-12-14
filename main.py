"""Print one funny line about daily life with AI assistants."""

import os

# Version 3: facts only, brother replies.
LINE = (
    "The assistant proofread my apology to my brother and removed "
    "the apology, leaving only the facts. He replied within a minute."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
