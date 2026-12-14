"""Write the oversleeping excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I set three alarms; they formed a union overnight "
    "and voted unanimously that I needed rest."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 120 or not EXCUSE.strip():
        raise ValueError("excuse must be 1-120 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
