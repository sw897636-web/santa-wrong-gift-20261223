"""Santa explains, cheerfully and in a panic, why the gift is wrong.

Writes one short English line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
Pure standard library; no network, no input.
"""

import os
from pathlib import Path

# Santa's own voice: a jolly greeting that derails, the mix-up
# confessed plainly, and the excuse saved for the last few words.
LINE = (
    "Ho ho—hold on! You wanted socks, I brought a live octopus. "
    "Eight feet, sweetie. Technically, I over-delivered on socks."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
