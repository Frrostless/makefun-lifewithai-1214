"""Print one funny line about daily life with AI assistants."""

import os

# Version 2: counted at question one.
LINE = (
    "The assistant has heard me say 'one last question' 214 times. "
    "Last night it answered, 'That's what you said at question one.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
