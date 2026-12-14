"""Print one funny line about daily life with AI assistants."""

import os

# Version 1 (champion): the summary that cost a bed.
LINE = (
    "My assistant summarized my wife's three-page text as 'she's fine.' "
    "She was not fine, and now I sleep next to the summary."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
