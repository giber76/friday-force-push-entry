"""Write the one-line Friday force-push excuse to /output/entry.txt."""

import os

LINE = (
    "Apologies: I force-pushed main on Friday — my chain-of-thought was "
    "one token long, and tragically that token was '--force'."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
