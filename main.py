"""Write the stored Kitchen Perfumery entry text to the output directory."""

import os
import shutil
from pathlib import Path


def validated_entry_bytes(source: Path) -> bytes:
    data = source.read_bytes()
    text = data.decode("utf-8")  # raises if the stored entry is not UTF-8
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry.txt must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry.txt must not be only white space")
    return data


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    expected = validated_entry_bytes(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    shutil.copyfile(source, destination)
    if destination.read_bytes() != expected:
        raise OSError("written entry.txt is not byte-identical to the stored entry")


if __name__ == "__main__":
    main()
