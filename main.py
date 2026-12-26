"""Empty Mug, 3 PM: The Refill Text.

One text, under 159 characters, from a desk mug that has been empty
since the morning standup and keeps getting lifted hopefully on calls.
Pure standard library; writes /output/entry.txt.
"""

import os

# Final line, tightened from the first draft (171 chars, over the cap):
# evidence first (empty since standup, three hopeful lifts), then the
# threat -- HR is the kettle, the only authority who can actually refill.
TEXT = (
    "3:02pm. Formal complaint: empty since your 10am standup, yet you've "
    "lifted me hopefully on three calls. Refill me, or I escalate to HR "
    "(the kettle)."
)

LIMIT = 159


def entry_text() -> str:
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry_text())


if __name__ == "__main__":
    main()
