"""Monday Morning Commit Message — make.fun one-liner entry.

Writes exactly one sentence, in the voice of a git commit message,
explaining why production broke on Monday morning.
"""

import os
import sys

COMMIT_LINE = (
    "fix: Friday's deploy passed all weekend because prod had zero users "
    "on Saturdays and Sundays, so Monday's first login was its first real test"
)


def _resolve_target():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def _single_line_payload(raw_text):
    """Guarantee the entry is exactly one line, no stray whitespace."""
    cleaned = " ".join(raw_text.split())
    if not cleaned or "\n" in cleaned:
        raise ValueError("entry must be one non-empty sentence")
    return cleaned


def emit_entry(destination):
    payload = _single_line_payload(COMMIT_LINE)
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as sink:
        sink.write(payload + "\n")
    return payload


def main():
    target = _resolve_target()
    emit_entry(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
