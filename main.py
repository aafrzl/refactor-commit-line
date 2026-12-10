"""The 3 A.M. Refactor Commit Message, in One Line: writes one commit message to /output/entry.txt."""

import os
import sys

COMMIT_MESSAGE = (
    "refactor: replaced all 214 calls to now() with a constant 03:00, which is faster, "
    "fully deterministic, and has been correct every single time I've checked"
)

MAX_CHARS = 160


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not 1 <= len(COMMIT_MESSAGE) <= MAX_CHARS or not COMMIT_MESSAGE.strip():
        print(f"line must be 1 to {MAX_CHARS} characters, got {len(COMMIT_MESSAGE)}", file=sys.stderr)
        return 1
    if "\n" in COMMIT_MESSAGE or "\r" in COMMIT_MESSAGE:
        print("a commit subject is one line: remove the line break", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(COMMIT_MESSAGE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
