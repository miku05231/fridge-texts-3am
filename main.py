"""The Fridge Texts at 3AM: one text message from a fridge to its owner.

The grader runs this file and reads /output/entry.txt. The house's local
process driver sets MAKEFUN_OUTPUT_DIR instead, so read that first and fall
back to /output when it is unset. Standard library only, no network.
"""

import os

# The one line the fridge sends. Must stay 1 to 160 characters.
LINE = "Your fridge here. It's 3am, 5th visit. Stop looking for the last slice of pizza. You ate it at 1:40. I was there."

# Gate limits from RULES.txt: UTF-8 text of 1 to 160 characters.
MAX_CHARS = 160


def output_path() -> str:
    """Return the path of entry.txt, honouring MAKEFUN_OUTPUT_DIR if set."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = LINE.strip()
    # Fail loudly here rather than hand the gate a file it would refuse.
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} characters; the gate takes 1 to {MAX_CHARS}")
    # Write the line exactly, UTF-8, with no trailing newline.
    with open(output_path(), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
