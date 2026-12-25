"""Write the one-sentence grilled cheese recipe (max 200 chars) to /output/entry.txt."""

import os

PREP = "Butter sourdough outside, layer sharp cheddar and mozzarella inside,"
COOK = "cook low and slow in a covered pan until deeply golden,"
TRICK = "then rest one minute for the perfect cheese pull."
LINE = f"{PREP} {COOK} {TRICK}"
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
