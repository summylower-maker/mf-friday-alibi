"""Friday afternoon alibi entry program.

Reads the one-line alibi from entry.txt next to this file and writes it
to the output path the grader expects. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output; the file name is always
entry.txt. The entry is written exactly as stored, one line plus a
trailing newline.

Output contract, as the competition kit states it: the program writes one
text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), and the
gate checks that file is UTF-8 text of 1 to 160 characters, not only
white space. This entry is 71 characters, so it passes the gate. The
source path is resolved from this file's own location, not from the
current working directory, because the grader runs the program with
cwd `/`.
"""

import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    line = source.read_text(encoding="utf-8")
    if not line.endswith("\n"):
        line += "\n"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
