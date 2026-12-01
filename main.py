"""Write the one-line tech roast to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "My password manager forgot my password and asked me to remind it."

MAX_CHARS = 160


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Single line, no extra blank lines: the file holds exactly the entry
    # plus its terminating newline.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read().count("\n") == 1


if __name__ == "__main__":
    main()
