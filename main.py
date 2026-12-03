"""The One Percent Excuse — the laptop's last line, written to entry.txt.

The program resolves its output location the way the grader runs it:
ENTRY_OUT (a file path or a directory) first, then MAKEFUN_OUTPUT_DIR,
then /output/entry.txt, with the working directory as a last resort.
The output is exactly one line of text, written deterministically, so
two runs produce byte-identical files.
"""
import os
import sys
from pathlib import Path

ENTRY_LINE = "I spent my last one percent writing this goodbye — you spent yours opening forty-seven tabs."


def resolve_output_path():
    """Pick where entry.txt goes, honouring the grader's env vars."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.is_dir() or not target.suffix:
            return target / "entry.txt"
        return target
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def check_line():
    """Guard the gate before writing: 1-200 chars, one line, non-blank."""
    stripped = ENTRY_LINE.strip()
    if not stripped:
        raise ValueError("entry line is empty")
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")


def write_entry(path):
    """Write the single line with no trailing newline added."""
    check_line()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_LINE, encoding="utf-8")


def main():
    try:
        write_entry(resolve_output_path())
    except OSError:
        write_entry(Path.cwd() / "entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
