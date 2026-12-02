"""Where the GPS Finally Gives Up — entry program.

Writes the single line a navigation device says out loud at the moment
it gives up on you to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic:
the same line is written on every run. Only the Python standard library
is used, and the program writes only into the output directory given by
the MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

LINE = (
    "I've recalculated eleven times and you are still driving into a lake, "
    "so from here on, you're on your own. Good luck."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
