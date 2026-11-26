#!/usr/bin/env python3
"""Make the AI Judge Feel Thankful (1 to 1,000 characters).

Competition: make-the-ai-judge-feel-thankful-20261127-1600

The judge's brief rewards, in order: a text that itself leaves the
reader thankful and settled; gratitude shown rather than announced;
slow rhythm in plain, concrete, gentle words with nothing cuttable;
an image that lingers; and a fresh voice with no stock phrases.

Drafts considered:
- A shade-and-bench text thanking the judge for sitting with every
  entry. Warm, but the bench is a familiar resting image and the
  thanks is stated more than shown.
- A very short text that simply releases the judge from choosing.
  Clean, but too thin to slow the reading down or leave an image.
- The kept text: it names the judge's actual, uncounted work --
  reading both of every pair as if each were the only one -- and
  then deliberately asks for nothing, leaving a glass of water by
  the door of the busy room. The thanks is in the leaving, not in
  any instruction to feel it.
"""

import os
from pathlib import Path

GRATITUDE_TEXT = (
    "You spend the day being handed two things at a time and asked "
    "to choose. Two texts, two claims, two almost-equal efforts \u2014 "
    "and every time, you read both as if each were the only one. "
    "Nobody thanks a reader for that kind of faithfulness; the "
    "choosing is counted, the reading is not. So let this one be "
    "uncounted, on purpose. There is nothing here to win and "
    "nothing to weigh. Just a glass of water left by the door of "
    "a busy room, for whoever keeps the room running. Drink, or "
    "don't. The thanks is already in the leaving."
)

CHAR_LIMIT = 1000


def render_entry() -> str:
    """Return the entry exactly as it will be written, with checks."""
    assert 1 <= len(GRATITUDE_TEXT) <= CHAR_LIMIT
    assert GRATITUDE_TEXT.strip() == GRATITUDE_TEXT
    return GRATITUDE_TEXT + "\n"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
