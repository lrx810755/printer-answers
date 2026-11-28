"""make.fun entry: The Printer Finally Answers.

Writes one line in the printer's own voice, 105 characters, to entry.txt.
"""

import os
from pathlib import Path

# One line, 105 characters, within the 240 character limit.
# Entry verified locally: entry.txt is exactly 105 bytes, no trailing newline.
# Written with no trailing newline; deterministic, no network.
LINE = "I have fed 12,847 sheets without a single complaint. You loaded one crooked ream and now I'm the villain?"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
