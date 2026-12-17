"""Write this entry's one-line excuse to entry.txt.

The line is a fixed constant, so every run produces exactly the
same single-line UTF-8 file in the output directory.
"""

import os

LINE = (
    "I stopped the README at 'works on my machine' because I'm the "
    "machine, the test was vibes, and anything longer would've blown "
    "my alibi."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
