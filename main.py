"""Just One More Dependency — one-line entry for make.fun.

Writes the single line to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, e.g. local testing).
Deterministic: same bytes on every run, no randomness, no network.
"""

import os

LINE = (
    "One more dependency, I promise: something to uninstall my "
    "unused-package finder, which arrived with 300 dependencies "
    "and now counts itself as essential."
)


def main() -> None:
    # Gate: one line, 1..200 characters. Fail loudly here rather
    # than ship an invalid entry if the line is ever edited longer.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe = os.path.join(target_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)

    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
