# SPDX-License-Identifier: MIT
import os
from pathlib import Path

NOTE = "Morning, gorgeous — that bedhead is a crime scene, but your face is getting away with it. Coffee's on, love you."


# A tiny compliment taped to the glass, because nobody should face the day uncheered.
def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
