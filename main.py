"""The Funniest One-Line Out-of-Office Auto-Reply.

The joke: instead of the usual "I'm on vacation, contact someone
competent," urgent matters are delegated to Kevin, a fern. Naming the
plant makes it feel like a real colleague with a desk and a calendar
invite history, which sets up the self-deprecating punchline at the very
end: Kevin has sat through every meeting this year and contributed
exactly as much as the sender did. The laugh lands on the last few
words, and it works because everyone has sat silently through meetings
that could have been a houseplant.

Revision note: earlier drafts used generic vacation/beach angles and a
"contact someone who cares" ending; both felt like stock out-of-office
jokes. The final version keeps one specific image (Kevin the fern),
one relatable truth (useless meetings), and saves the punchline for
the end of the line.

Second pass: tightened the timing. "Sat through" (rather than
"attended") paints Kevin silently enduring the meetings, which mirrors
the sender, and "contributed exactly as much as I did" was chosen over
"understood exactly as much as I did" because it roasts the sender's
actual output, not just their comprehension — a sharper, more
self-deprecating final beat. The semicolon/colon structure also keeps
the setup brisk so the last clause arrives without a pause.
"""

import os

LINE = (
    "I'm out until Monday; for urgent matters, contact Kevin, my fern: "
    "he's sat through every meeting this year and contributed exactly "
    "as much as I did."
)

assert "\n" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
