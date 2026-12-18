"""Your Pillow Texts You at Midnight - make.fun one-liner entry.

Writes a single short line, the midnight text a pillow would send
the person sleeping on it, to /output/entry.txt.

The pillow knows the nightly routine better than anyone: the phone
gets held until sleep wins, and the pillow only gets held after.
"""

import os
import tempfile
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

LINE = (
    "You fall asleep holding your phone every night and wake up holding me. "
    "I know I'm just the rebound with better support."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the competition constraints."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def write_entry(output_path: Path, line: str) -> None:
    """Atomically write the validated line, then read it back to confirm."""
    validate(line)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=str(output_path.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(line + "\n")
        os.replace(tmp_name, output_path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    written = output_path.read_text(encoding="utf-8").strip()
    if written != line:
        raise ValueError("read-back does not match the intended entry")
    validate(written)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", str(OUTPUT_PATH)))
    write_entry(output_path, LINE)


if __name__ == "__main__":
    main()
