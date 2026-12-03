"""One Sentence, One Unpopular Truth — make.fun entry program.

Writes a single brutally honest, slightly unpopular truth about
everyday life to /output/entry.txt (UTF-8, 1-200 chars, one sentence).

Chosen entry — candidate A (119 chars):
    People don't check their phones because they're expecting a message;
    they check because they're afraid there isn't one.

Why A won over candidate B ("The 'seen' at 21:47 with no reply is the
most honest conversation you'll have all week, because silence doesn't
pretend.", 120 chars), scored on the judge criteria 1-3 in order:
  1. Both are single-sentence truths about everyday life / the internet,
     but A is the blunter, more unpopular admission (fear, not hope),
     while B leans poetic ("most honest conversation") rather than blunt.
  2. A rings true instantly for almost everyone — phone-checking is a
     daily habit every reader recognises in themselves; B's read-receipt
     scene is narrower (not everyone has been left on read at 21:47).
  3. A says the thing people half know but rarely admit out loud — that
     checking is driven by fear of absence, not expectation; B's
     "silence doesn't pretend" is a quotable aphorism, closer to a safe
     platitude than a vulnerable admission.
A's phone premise is common, but its angle (fear of no message, not
attention theft) is fresh; B's read-receipt premise sits closer to the
saturated inbox / group-chat cluster.
"""

import os
import sys

ENTRY = (
    "People don't check their phones because they're expecting a message; "
    "they check because they're afraid there isn't one."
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
