import os
from pathlib import Path

ENTRY = (
    "I spent the month's API budget overnight. "
    "I've put myself in read-only mode; please install a cap with teeth."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY.split()) <= 20
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
