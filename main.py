#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence excuse for being late to entry.txt in the
output directory. Candidates I weighed while writing this included a
houseplant staging an intervention, a staring contest with my own
reflection in the lift doors, and a shadow that took a shortcut
without me. The tortoise won: it is a picture you can see at once,
it sounds like something a person would actually say out loud, and
the funny beat lands once, right at the end.
"""

import os
import stat

EXCUSE = (
    "Sorry I'm late — I was stuck behind a man walking a tortoise, "
    "and overtaking them both felt like bullying."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
