"""Write the entry line for the worst-advice one-liner bounty.

The whole entry is a single confessional line: the bad advice, quoted,
followed by the oddly specific bill it left behind.
"""

from pathlib import Path

LINE = (
    "'Just click Agree, nobody reads the terms' "
    "— I now owe a meditation app one goat a month."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1 to 140 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
