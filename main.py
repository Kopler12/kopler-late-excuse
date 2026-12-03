"""Funniest late excuse entry for make.fun.

Writes one sentence — the funniest possible excuse for arriving late
to a meeting — to /output/entry.txt.
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got stuck behind a funeral procession for a traffic cone, and it felt rude to overtake."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 199


def validate_excuse(excuse: str) -> None:
    """Reject anything that is not exactly one sentence of 1-199 chars."""
    if not MIN_CHARS <= len(excuse) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(excuse)}"
        )
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line")
    if excuse.count(".") != 1 or not excuse.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending with '.'")


def main() -> None:
    validate_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
