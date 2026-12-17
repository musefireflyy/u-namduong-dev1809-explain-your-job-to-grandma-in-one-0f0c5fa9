import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a data analyst: I read thousands of receipts so the "
    "shop knows which biscuits you secretly buy every Friday."
)


def main() -> None:
    # Competition caps: one sentence, at most 25 words, 200 characters.
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
