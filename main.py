"""The Spare Cookie Defence - one-line entry.

Writes one line (at most 120 characters) to /output/entry.txt.
Standard library only, deterministic, no arguments, no network.
"""

import os

LINE = "I ate the last Christmas cookie to protect it from Dad, who was already calling it 'the spare'."


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
