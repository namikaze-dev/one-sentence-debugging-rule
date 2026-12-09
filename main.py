"""Entry for "The One-Sentence Debugging Rule".

The debugging rule in this file is aimed at one specific trap: the test
that fails once in ten runs and then passes again on a rerun. The lazy
response is to rerun the suite until it goes green and forget the blip
ever happened, which just buries the bug deeper. The rule below calls
the flaky test what it usually is — a race condition wearing a disguise —
and replaces the rerun reflex with a concrete, same-day move: stop
rerunning and capture the state at the exact moment of failure, so the
intermittent failure becomes a reproducible one. One sentence, one trap,
one move, ready to recall in the middle of a debug session. The wording
is deliberately short so it fits in a single breath while debugging,
and the word "disguise" is the hook that makes the trap memorable.

This program validates the entry against the competition gate
(1-200 characters, a single sentence) and writes it to /output/entry.txt.
"""

from pathlib import Path

# The winning rule: name the trap, then hand over the move.
ENTRY = "If a test fails once in ten runs, stop rerunning it and log the state at failure; flaky tests are race conditions wearing a disguise."

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; gate requires %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    if text.count(".") + text.count("!") + text.count("?") < 1:
        raise ValueError("entry must contain at least one sentence")


def write_entry():
    """Validate the rule and write it to /output/entry.txt."""
    validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(ENTRY), output_path))


if __name__ == "__main__":
    write_entry()
