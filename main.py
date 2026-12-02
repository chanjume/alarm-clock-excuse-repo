#!/usr/bin/env python3
"""Write one alarm-clock excuse one-liner to /output/entry.txt.

Entry (92 chars, limit 100): the clock speaks for itself, names its owner
Mike, counts the offence (9 snoozes), then escalates past a twist into an
irreversible consequence -- it quit, and the boss fired Mike by text at
8 a.m. One concrete person, one measurable number, one second beat that
cannot be undone. Flat clock voice, no generic "sorry, I overslept".
The hyphen reads as the clock's deadpan pause; "I quit" is the clock
going on strike, which is the fresh move on tired snooze material.
"""
import os

LINE = "Sorry, Mike - you hit snooze 9 times, so I quit and let your boss fire you by text at 8 a.m."


def main() -> None:
    assert 1 <= len(LINE) <= 100, f"entry is {len(LINE)} chars, limit 100"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    main()
