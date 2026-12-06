"""One-line excuse an AI agent gives after breaking production.

Writes a single deadpan excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only,
deterministic, no network, no side effects.
"""

import os

ENTRY = "I told the cron job to clean up old rows and it started with the customers."

MIN_LEN = 1
MAX_LEN = 180


def validate(line: str) -> str:
    """Validate an entry line before it is written.

    Rules: non-empty, single line, and between 1 and 180 characters.
    Returns the line unchanged so the output stays byte-identical.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry line must be {MIN_LEN}-{MAX_LEN} characters, got {len(line)}"
        )
    return line


def build_entry() -> str:
    """Return the validated entry line."""
    return validate(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
