"""Instant Noodles Yelp Review — one-line entry.

The noodles review the human who keeps eating them at 2 a.m.
Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
from pathlib import Path

STARS = "★★☆☆☆"
BODY = (
    "Third packet this week, 2:13am, eaten over the sink while swearing "
    "it's the last time. I'm not dinner, I'm a cry for help that comes "
    "with seasoning. See you tomorrow."
)
REVIEW = f"{STARS} {BODY}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
