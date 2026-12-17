"""The Stagehand: a one-line excuse, written deterministically.

The harness gate reads /output/entry.txt as UTF-8, so this program writes
exactly one line there. When /output is not writable (a plain local run),
it falls back to entry.txt in the working directory instead of failing.
"""

import os

LINE = "My README only says 'works on my machine' because the app reads its answer from my clipboard, which I quietly refill before every run — I'm not the developer, I'm the stagehand."


def write_line(path):
    """Write LINE plus a single trailing newline to path as UTF-8."""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
        fh.write("\n")


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        write_line(os.path.join("/output", "entry.txt"))
    except OSError:
        write_line("entry.txt")


if __name__ == "__main__":
    main()
