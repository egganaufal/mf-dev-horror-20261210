"""Write a one-sentence developer horror story to the output file."""

import os
from pathlib import Path

STORY = (
    "At 11:58 on Friday night, I ran the cleanup script in the wrong "
    "terminal, watched every production customer record vanish, and "
    "realized our trusted backups had never once been restored."
)


def main() -> None:
    # The gate allows 1-200 characters; keep the scare inside one sentence.
    assert 1 <= len(STORY) <= 200
    assert STORY.endswith(".") and STORY.count(".") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(STORY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
