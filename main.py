"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt. The output is a fixed string, so every run
produces byte-identical output.
"""

import os

LINE = (
    "My AI coworker signed my leaving card in three different "
    "handwritings, and I haven't resigned yet."
)


def check_line(line: str) -> None:
    """Fail loudly if the line would miss the 1-120 character gate."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate is 1-120")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    check_line(LINE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise OSError("entry.txt does not match the intended bytes")


if __name__ == "__main__":
    main()
