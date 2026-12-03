"""Funniest late excuse entry for make.fun.

Writes one sentence — the funniest possible excuse for arriving late
to a meeting — to /output/entry.txt.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a funeral procession for a traffic cone, and it felt rude to overtake."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
