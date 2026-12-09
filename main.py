"""One sentence of debugging guidance for developers and AI coding agents.

The trap is the flaky test: it passes nine times, fails once, and the
instinct is to rerun it until it passes again and move on. This rule
names the trap for what it usually is — a race condition wearing a
disguise — and hands over a concrete move that works the same day:
stop rerunning, and log the state at the moment of failure instead.
One sentence, one trap, one move, written out to the entry file when
this script runs.
"""
import os

TEXT = "If a test fails once in ten runs, stop rerunning it and log the state at failure; flaky tests are race conditions wearing a disguise."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
