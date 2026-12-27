"""Resolutions Start January 2 — a one-sentence out-of-office reply.

The angle: every New Year resolution is announced on January 1 and
quietly postponed to January 2, so the inbox itself gets to make the
same promise everyone else makes. The joke is not that the sender is
lazy; it is that the inbox has joined the universal human tradition
of starting fresh tomorrow instead of today.

Why this works as a genuine auto-reply and not just a one-liner:
- It states the absence plainly first ("I am out for New Year's Day"),
  so a sender immediately knows no reply is coming today.
- It gives a concrete return signal (January 2) instead of a vague
  "back soon", which is what a real OOO message owes the reader.
- The resolution framing is specific to New Year's Day; the same
  sentence would make no sense in July, which keeps it fresh.
- "like everyone else" is the turn: it invites the reader to
  recognize their own postponed resolutions, so the laugh is shared
  rather than at anyone's expense.
- One sentence, no filler, no corporate boilerplate about limited
  access to email; the whole message can be read at a glance.

Drafting notes: earlier angles (hangover jokes, champagne, "new year
new me" inbox-zero boasts) were dropped as crowded. The resolutions
angle survived because it ties the absence, the date, and the humor
into a single mechanism: the inbox is not broken, it is just starting
its resolutions on the same schedule as the rest of us.

This script writes exactly that sentence to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = (
    "I am out for New Year's Day, so this inbox will start its "
    "resolutions on January 2 like everyone else."
)


def write_entry(output_dir):
    """Write the single-sentence OOO reply as entry.txt in output_dir.

    The grader reads exactly this file, so the sentence goes out
    verbatim with one trailing newline and nothing else — no title,
    no signature, no second line that could break the one-sentence
    rule the bounty is judged on.
    """
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    return entry_path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
