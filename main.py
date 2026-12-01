"""One-liner entry for the "Pets Complain: One Line, One Laugh" contest.

The line this program submits, written from the pet's point of view:
He throws the ball, I bring it back, and somehow I'M the one who 'needs training.'
"""

import os

LINE = "He throws the ball, I bring it back, and somehow I'M the one who 'needs training.'"


def main():
    """Write the entry line to entry.txt inside the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revised: kept the entry writer minimal so the submitted line stays exact.
