"""Write the fridge's one-line complaint to /output/entry.txt.

The complaint is fixed text: the grader runs the program twice and both
runs must produce identical bytes, so nothing here is random or timed.
"""

from pathlib import Path

COMPLAINT = (
    "You label leftovers like evidence, then eat the oldest one in my "
    "light whispering 'probably fine' — I chill food, not consciences."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def check(line: str) -> str:
    """Return the line if it satisfies the one-line gate, else raise."""
    if not line.strip():
        raise ValueError("complaint must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("complaint must be exactly one line")
    if len(line) + 1 > MAX_CHARS:  # the trailing newline counts too
        raise ValueError(f"complaint is {len(line)} chars, over the limit")
    return line


def main() -> None:
    line = check(COMPLAINT)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
