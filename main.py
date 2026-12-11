"""Write the deterministic one-line contest entry as UTF-8 without a newline.

MAKEFUN_OUTPUT_DIR selects the destination directory, defaulting to /output.
The directory is created if needed; each run writes the same entry.txt bytes.
"""

from os import environ
from pathlib import Path


ENTRY = "At 1%, my phone asked for Face ID, then died. I was its next of kin."


def write_entry(output_dir: Path) -> None:
    """Create the destination and write the exact contest entry."""
    if len(ENTRY) > 140:
        raise ValueError("The contest entry must stay within 140 characters.")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


def main() -> None:
    write_entry(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
