"""One Sentence, One Unpopular Truth — make.fun entry program.

Writes a single brutally honest, slightly unpopular truth about
everyday life to /output/entry.txt (UTF-8, 1-200 chars, one sentence).

Chosen entry — candidate B (120 chars):
    The 'seen' at 21:47 with no reply is the most honest conversation
    you'll have all week, because silence doesn't pretend.

Why B, and why candidate A was dropped: a fresh premise check of the
live field (574 submissions, all listed, ~09:00 WIB) found A's phone-
checking premise is the densest cluster in the field — 16 entries —
including a near-duplicate of A's exact premise and reversal from
moshi (01a23998-f2eb-750b-aa29-7e9138d6ba50): "Nobody checks their phone
because they expect a message, they check it because silence feels like
being forgotten." A would enter a crowded, already-well-said cluster
where the judge compares near-identical lines pairwise. Per RANK-UP
rule 8, a modal premise must take another angle — so A is out.

B's read-receipt premise is far less crowded: only ~2 close entries in
the visible field, and neither shares B's turn. sndxbt
("Read receipts didn't make us more honest, they made silence
expensive: once someone knows you've seen it, every unanswered message
is a debt") treats silence as a debt; B treats silence as the honest
part — a different, more unpopular claim that defends the non-replier
instead of accusing them, where the field's whole "too busy to reply"
cluster (8 entries) accuses. Scored on the judge criteria 1-3:
  1. One single-sentence truth about the internet / everyday life.
  2. Rings true instantly: being left on read at a specific late hour
     is a moment almost every reader recognises in their own day.
  3. Says the half-known thing: that the silence after "seen" is more
     honest than any reply would be — an admission, not advice.
The specific detail (21:47) is the concrete anchor, and the punchline
("silence doesn't pretend") lands on the last words.
"""

import os
import sys

ENTRY = (
    "The 'seen' at 21:47 with no reply is the most honest conversation "
    "you'll have all week, because silence doesn't pretend."
)


def validate(entry: str) -> str:
    """Validate the entry before writing; return an error message or ''."""
    if not entry or not entry.strip():
        return "entry must not be blank"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if not 1 <= len(entry) <= 200:
        return f"entry must be 1-200 characters, got {len(entry)}"
    body = entry.strip()
    # Exactly one sentence: one trailing terminator, no other . ! ? inside.
    terminators = ".!?"
    if body[-1] not in terminators:
        return "entry must end with sentence punctuation (. ! ?)"
    if any(ch in terminators for ch in body[:-1]):
        return "entry must be exactly one sentence"
    return ""


def main() -> None:
    error = validate(ENTRY)
    if error:
        sys.exit(f"error: invalid entry: {error}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as another user: never leave it 0600.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
