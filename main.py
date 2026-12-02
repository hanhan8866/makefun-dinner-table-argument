"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# The entry is exactly one line; the judge reads it as written, so the food take has to sting in one sentence.
ENTRY = "Salted butter is a scam, restaurant bread is just a delay tactic, and anyone who orders steak well-done should be seated at the kids' table."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
