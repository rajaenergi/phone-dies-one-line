"""One-line entry for the make.fun bounty "Phone Dies at 1%: One-Line Joke Contest".

One funny line about the moment a phone dies at 1% battery: the last bar,
the goodbye text typed one letter per second, and a flashlight that is
dying too. Panic that feels lived-in, with a surprising turn at the end.
"""

import os

LINE = "At 1%, I typed my goodbye text one letter per second, like defusing a bomb with a flashlight that was also dying."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the line exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    # The bounty asks for one line: a joke about the phone dying at 1%.
    # The line is the whole entry -- the panic of typing a goodbye text
    # one letter per second, while the only light left is also dying --
    # so the asserts guard the one-line shape, not the wording, which
    # must reach the judge untouched.
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= 200, "line must be at most 200 characters"
    # One print, one line: the entrypoint's whole job is to emit
    # the line, so the judge reads it exactly as submitted.
    print(LINE)
    # And write the same line to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
