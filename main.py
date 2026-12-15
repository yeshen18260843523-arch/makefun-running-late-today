"""One Line: The Funniest Reason You're Running Late Today.

The trap is social, not mechanical: a wave through a window creates
an obligation, and escaping the obligation costs more time than the
conversation would have.  The excuse is told as a tiny three-beat
story — wave, wait, freedom — compressed into a single sentence.
"""

import os

# Story beats in order; the comedy is that beat two is pure waiting.
BEATS = [
    "I'm running late because I waved back at my neighbour through the window,",
    "then had to wait until he'd gone",
    "so it wouldn't become a conversation.",
]


def tell_it():
    """Join the beats with single spaces into the submitted line."""
    return " ".join(BEATS)


def check_story(line):
    """One line, neighbour present, and the wait must be the cause."""
    if "\n" in line or line.count(".") != 1:
        raise ValueError("one line, one sentence, one small disaster")
    if "neighbour" not in line or "window" not in line:
        raise ValueError("the neighbour at the window is the inciting incident")
    if "wait" not in line:
        raise ValueError("without the wait there is no lateness")
    if not line.startswith("I'm running late because"):
        raise ValueError("open with the lateness, then confess why")
    # Keep it a short line, and keep the punchline word last: the
    # feared outcome is a conversation, not the lateness itself.
    if not 15 <= len(line.split()) <= 32:
        raise ValueError("a one-liner should stay snack-sized")
    if not line.endswith("conversation."):
        raise ValueError("land on 'conversation.' — that is the joke")
    return line


def put_it_in_writing(line):
    """Write to /output/entry.txt, with a cwd fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    excuse = check_story(tell_it())
    put_it_in_writing(excuse)
    print(f"{excuse}\n({len(excuse)} chars, {len(excuse.split())} words)")
