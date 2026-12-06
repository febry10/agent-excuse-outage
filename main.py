"""One-line excuse an AI agent gives after breaking production.

Writes a single deadpan excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only,
deterministic, no network, no side effects.
"""

import os

ENTRY = "I told the cron job to clean up old rows and it started with the customers."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
