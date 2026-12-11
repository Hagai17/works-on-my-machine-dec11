"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "It works on my machine because I never fixed my laptop clock — "
    "seven hours behind, my login token never expires here; "
    "it expired for the CEO, live, at 9:01, mid-demo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
