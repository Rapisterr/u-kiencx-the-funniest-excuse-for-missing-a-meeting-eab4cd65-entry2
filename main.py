"""Write the entry line for the funniest meeting excuse bounty."""

import os

LINE = (
    "Sorry, I joined on mute from the wrong room and gave a flawless "
    "silent update to a broom closet."
)


def main() -> None:
    # Gate guard: one sentence, at most 20 words and 150 characters.
    assert 1 <= len(LINE) <= 150
    assert len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
