"""The Funniest One-Line Excuse for Forgetting a Birthday — entry.

Writes the one-line excuse (max 200 characters) to /output/entry.txt,
where the bounty gate reads it. /output is created if needed.

The guests have been rehearsing their surprised faces for weeks.
"""

import os

ENTRY = (
    "I didn't forget — I threw your surprise party a month early, "
    "14 people showed up, and we ate your cake while rehearsing "
    "how surprised we'd act today."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
