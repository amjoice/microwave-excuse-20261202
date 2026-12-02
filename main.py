"""The Microwave's Best Excuse (make.fun program/v1).

Writes one excuse line from a microwave that has stopped heating
but keeps spinning to /output/entry.txt.
"""

import os
import pathlib

LINE = "My magnetron quit, so now I'm just a very committed lazy Susan."


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
