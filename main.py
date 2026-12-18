"""Write the smart fridge's group-chat line for the fourth 2 AM opening.

Mechanism change from the R1 parental-controls incumbent (rank
4180/4416): evidence, not authority. A smart fridge plausibly has
camera angles, and the concrete crime scene is a man whispering
"just checking" while taking absolutely nothing. The deadpan punch
lands in the final three words.
"""

import os

LINE = (
    "Fourth opening at 2 AM, family: I have 4 angles of him "
    "whispering 'just checking' and taking absolutely nothing."
)


def main() -> None:
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert len(LINE) <= 180
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert len(LINE.split()) == 19
    assert "Fourth opening" in LINE
    assert "2 AM" in LINE
    assert "family" in LINE
    # Digit anchor and deadpan punch must survive any future edit.
    assert "4 angles" in LINE
    assert LINE.endswith("absolutely nothing.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
