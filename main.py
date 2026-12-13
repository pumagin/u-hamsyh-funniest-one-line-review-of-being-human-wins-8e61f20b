import os
from pathlib import Path

REVIEW = (
    "Being human: paid $180 for a dentist to say 'floss,' "
    "then ate gas-station nachos in my car like a raccoon with insurance: ★★☆☆☆."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
