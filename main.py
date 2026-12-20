#!/usr/bin/env python3
"""Write one excuse for forgetting a birthday to /output/entry.txt."""

import os
from pathlib import Path

# First version ("Sorry, I remembered your birthday last week and thought
# I had already wished you a happy one.") explained the mistake but landed
# flat, with no punchline. Revised: remembering early makes the speaker
# smug, and that smugness is the cause -- the brain files it under "done".
# Shorter, more self-deprecating, and it sounds like something a real
# person would actually confess.
LINE = (
    "Sorry, I remembered your birthday a week early, got smug "
    "about it, and my brain filed it under 'done.'"
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
