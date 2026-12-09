"""Write the fixed late-arrival excuse to the competition artifact."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
if not OUTPUT_DIR.is_absolute():
    OUTPUT_DIR = SOURCE_PATH.parent / OUTPUT_DIR
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"


def main() -> None:
    entry = SOURCE_PATH.read_bytes().decode("utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 140:
        raise ValueError("The excuse must contain 1 to 140 characters.")
    if entry.splitlines() != [entry]:
        raise ValueError("The excuse must occupy exactly one line.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
