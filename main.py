"""Funniest One-Line Programmer Horoscope entry: writes the one-line horoscope to /output/entry.txt."""

import os

LINE = "Mercury enters your standup this week: the ticket you closed on Monday reopens on Friday with a new label, a new owner — you."


def main():
    assert 1 <= len(LINE) <= 159, "entry must be 1-159 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
