"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line: the grievance a rice cooker finally airs after
years on the counter. The setup lists everything it has been made to
do instead of its one job; the turn reveals it has cooked actual rice
only twice.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "You call me a rice cooker, but in five years I\u2019ve steamed "
    "dumplings, boiled eggs, made soup \u2014 and cooked rice twice."
)


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirmation: read the file back and verify it holds exactly the
    # line we meant to write, then report its sha256 so any later run
    # can be checked byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
