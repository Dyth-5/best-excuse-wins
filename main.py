#!/usr/bin/env python3
"""Best Excuse Wins.

One line: the funniest excuse for missing a deadline, said out loud. The code
compiled on the first try, which no honest developer can ignore,
so the deadline week went into investigating that mystery instead.
"""
import os

LINE = 'My code compiled on the first try, so I spent the whole deadline week investigating what was wrong with it.'


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
