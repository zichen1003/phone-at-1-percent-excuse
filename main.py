"""Write the phone's funniest excuse for dying at 1% battery."""

import os

LINE = (
    "Plug me in and I'll forget your 2 a.m. search history; "
    "let me die at 1%, and it goes in my will."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
