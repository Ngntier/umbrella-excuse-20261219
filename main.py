"""Umbrella excuse entrypoint: emits a single-line entry file."""

import os
from pathlib import Path

EXCUSE = (
    "I didn't vanish in the rain \u2014 after you let the wind flip me "
    "inside-out, snap two ribs, and use my handle to hail a cab, "
    "I entered witness protection behind the bus-stop bin."
)


def destination() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit() -> Path:
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    # One line, capped well under the 280-character limit.
    assert "\n" not in EXCUSE and len(EXCUSE) <= 280
    emit()
