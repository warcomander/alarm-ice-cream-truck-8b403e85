#!/usr/bin/env python3
"""Alarm clock excuse note — one funny line, in the clock's own voice.

The clock did its job at 6:00 and rang. Inside the owner's dream that
ring became the jingle of an ice-cream truck, and the owner queued
politely for nine minutes — exactly one snooze cycle — waiting his
turn like a patient kid. Waking him then would have meant ruining the
one queue he has ever stood in happily. So the clock owns the blame:
it let the dream finish, and the lateness is its confession, not his.
The tenderness is the twist; the queue is the receipt. Nine minutes
is one snooze cycle, which is why the number matters: he did not just
oversleep, he waited his turn.
"""

import os

ENTRY = (
    "I rang at 6:00. In his dream I was an ice-cream truck, and he "
    "queued politely for nine minutes. I could not ruin that for him."
)


def check_entry(line: str) -> str:
    """Gate the line before it ships: one line, 1-200 chars, no wrapper.

    The brief wants exactly one excuse note in the alarm clock's own
    voice. This check refuses multi-line text, overlong lines, and a
    quote wrapped around the whole sentence, so a future edit cannot
    silently break the format while chasing a sharper punchline. The
    6:00 ring, the ice-cream truck, and the nine-minute polite queue
    stay in that order: the confession only lands as the last beat.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    return line


def main() -> None:
    line = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
