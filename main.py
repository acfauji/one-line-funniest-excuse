"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single one-line sick-day excuse to /output/entry.txt.
The excuse is plain UTF-8 text, 1 to 160 characters, never only white space.
"""

import os

MAX_CHARS = 160

EXCUSE = (
    "Sick leave today: I sneezed into my coffee, drank it anyway out of "
    "respect, and now I'm hearing the color orange."
)


def build_excuse() -> str:
    """Return the one-line excuse, kept inside the competition's text gate."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1 to {MAX_CHARS} characters, got {len(line)}")
    return line


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(build_excuse())


if __name__ == "__main__":
    main()
