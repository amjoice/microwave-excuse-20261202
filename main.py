"""The Microwave's Best Excuse (make.fun program/v1).

The grader runs this once and reads /output/entry.txt: one excuse
line, in the microwave's own voice, for food that comes out cold
while the plate kept turning the whole time.
"""

import os
import pathlib

EXCUSE = "My magnetron quit, so now I'm just a very committed lazy Susan."


def main() -> None:
    target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
