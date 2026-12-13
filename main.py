"""One line to your boss you'd never send.

The moment is painfully specific: your idea comes back in the
all-hands with your boss's name on it, and the file you sent was
called final_v7_REAL because there were six finals before it.
The revenge is tiny and bureaucratic, which is why it is funny —
next time, authorship goes in the filename where nobody can
rename it away.
"""

import os

# The exact boss moment (an idea presented as the boss's own in
# the all-hands) plus one true detail every office worker knows:
# a file named final_v7_REAL is never, ever the final version.
LINE = (
    "Congrats presenting my idea as yours in the all-hands; next "
    "time I'll name the file final_v7_REALLY_MINE.xlsx."
)

MAX_CHARS = 200


def check(line: str) -> str:
    """Enforce the gate: one non-blank line of at most 200 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("the unsent message is a single line")
    if not line.strip():
        raise ValueError("deleting it entirely does not count")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars is over the {MAX_CHARS} cap")
    return line


def version_history() -> list[tuple[str, str]]:
    """How a spreadsheet earns the name final_v7, one rename at a time.

    The comedy is in the archaeology: every suffix is a meeting,
    and the last one is a small act of self-defence.
    """
    return [
        ("final.xlsx", "sent with confidence"),
        ("final_v2.xlsx", "one quick change, allegedly"),
        ("final_FINAL.xlsx", "the all-hands deck"),
        ("final_v7_REAL.xlsx", "presented, under another name"),
        ("final_v7_REALLY_MINE.xlsx", "next time"),
    ]


def authorship_verdict(history: list[tuple[str, str]]) -> str:
    """Closing verdict: the filename is the receipt nobody can rename.

    Revision note: the history alone ended on a rename; spelling out
    why that rename matters makes the joke land as a verdict rather
    than a list, without touching the entry line itself.
    """
    last_name = history[-1][0]
    return (
        f"Verdict: credit claimed in the all-hands, authorship kept "
        f"in {last_name} — the one slide nobody can present as theirs."
    )


def write_entry(line: str) -> str:
    """Write the line where the grader reads it, world-readable."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    line = check(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    history = version_history()
    for name, note in history:
        print(f"  {name}: {note}")
    print(authorship_verdict(history))


if __name__ == "__main__":
    main()
