"""Your Alarm Clock Writes Your Excuse Note.

Selected candidate A from SELECTION.md (44/45): the 6:30/6:39/6:48
nine-minute snooze cadence as evidence, reversed by the clock
confessing it is an accomplice, not an alarm. Writes the one line
to /output/entry.txt.
"""

import os

ENTRY = (
    "Dear boss: I rang at 6:30, 6:39 and 6:48. He snoozed every time "
    "— I'm not his alarm clock anymore, I'm his accomplice with a snooze button."
)


def validate(text):
    """Gate mirror: UTF-8 text of 1-200 characters, one line, not blank."""
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip() and "\n" not in text
    text.encode("utf-8")
    return text


ENTRY = validate(ENTRY)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
