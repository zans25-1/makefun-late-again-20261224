"""Late Again: one deterministic excuse line (see CANDIDATES.md for the pick)."""

import os

LINE = "Traffic was fine — I sat in the driveway ten minutes rehearsing this excuse so it wouldn't sound rehearsed."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
