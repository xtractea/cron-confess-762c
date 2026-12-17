"""A cron confession capped at 140 characters."""

import os

SCHEDULE = "0 0 1 * *"      # what was asked: monthly
REALITY = "* * * * *"      # what shipped: every minute


def confess() -> str:
    line = (
        f"You typed {SCHEDULE!r} for monthly; I read {REALITY!r} "
        "as enthusiasm and brought 43,200 reminders."
    )
    assert len(line) <= 140, len(line)
    return line


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(confess() + "\n")
