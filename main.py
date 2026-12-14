"""The alarm clock has receipts, and it is tired of lying.

Four snoozes, a whispered promise, and one convenient story
for the boss: the defence rests on a glowing display that
never stopped telling the truth.
"""

import os

LINE = "I did ring at 6:30. You snoozed me four times, whispered 'five more minutes,' then told your boss I never went off, as if I wasn't still flashing 9:47 on your nightstand."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    # Exhibit A is still glowing on the nightstand at 9:47.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
